#!/usr/bin/env python3
"""Offline triage of a Codeur.com project: bid or skip, brief gaps, warnings, price maths.

Usage:
  codeur_check.py projet.txt [--price 1200 | --rate 400 --days 3] [--plan 31.90/80] [--now "2026-12-04 16:00"] [--json]
  cat projet.txt | codeur_check.py -
Paste the project page as text (title, description, the "Budget indicatif", "Publication", "N offres",
"Montant moyen des devis proposés" lines). Stdlib only. Nothing leaves the machine.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import unicodedata

MONTHS = {m: i + 1 for i, m in enumerate(
    "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split())}

# Budget bands as Codeur shows them: (low, high) in € excl. VAT; day-rate bands flagged separately.
BANDS = [
    (r"moins de 200\s?€\s?/\s?jour", (0, 200, "day")),
    (r"200 [àa] 500\s?€\s?/\s?jour", (200, 500, "day")),
    (r"500\s?€\s?/\s?jour et plus|plus de 500\s?€\s?/\s?jour", (500, None, "day")),
    (r"moins de 500\s?€", (0, 500, "fixed")),
    (r"500\s?€ [àa] 1[\s.]?000\s?€", (500, 1000, "fixed")),
    (r"1[\s.]?000\s?€ [àa] 10[\s.]?000\s?€", (1000, 10000, "fixed")),
    (r"10[\s.]?000\s?€ et plus", (10000, None, "fixed")),
]

GAPS = {
    "objectif / livrables": [r"\blivrable", r"\bcahier des charges\b", r"\bfonctionnalit", r"\bobjectif", r"\bp[ée]rim[eè]tre\b",
                             r"\bmaquette", r"\b\d+\s?pages?\b", r"\bpages? (?:d\'accueil|produit|de vente|de contact)\b", r"\b\d+\s?(?:pages|écrans|produits|articles)\b", r"\bspécification"],
    "délai / date": [r"\d+\s?(?:jours?|semaines?|mois)\b", r"\bdeadline\b", r"\b[ée]ch[ée]ance\b", r"\bavant (?:le|fin)\b",
                     r"\bd[eè]s que possible\b", r"\burgent", r"\bd[ée]but\b", r"\bd[ée]marr",
                     r"\b(?:janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[uû]t|septembre|octobre|novembre|d[ée]cembre)\b"],
    "techno / existant": [r"\bwordpress\b", r"\bshopify\b", r"\bprestashop\b", r"\breact\b", r"\bvue\b", r"\bangular\b",
                          r"\bphp\b", r"\blaravel\b", r"\bsymfony\b", r"\bpython\b", r"\bdjango\b", r"\bnode", r"\bflutter\b",
                          r"\bswift\b", r"\bkotlin\b", r"\bjava\b", r"\bc\+\+", r"\bwix\b", r"\bwebflow\b", r"\bbubble\b",
                          r"\bstripe\b", r"\bsite (?:actuel|existant)\b", r"\bh[ée]berg", r"\bapi\b", r"\bios\b", r"\bandroid\b",
                          r"\bfigma\b", r"\bsql\b", r"\bvmware\b", r"\baws\b", r"\bazure\b", r"\blinux\b", r"\bkubernetes\b", r"\bdocker\b", r"\br[ée]seaux?\b", r"\bsolidity\b", r"\bsolana\b", r"\btezos\b", r"\brust\b", r"\bmongo", r"\bfirebase\b", r"\bsupabase\b", r"\bnext\.?js\b"],
    "contenus fournis": [r"\bcontenus?\b", r"\btextes?\b", r"\bphotos? (?:fournies|disponibles)\b", r"\bvisuels?\b", r"\blogo\b", r"\bcharte\b",
                         r"\bfourni", r"\bdonn[ée]es\b"],
}

EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
PHONE = re.compile(r"(?:\+|00)\d[\d\s().-]{7,}\d|\b0\d(?:[\s.-]?\d{2}){4}\b")
OFF_PLATFORM = [r"whats\s?app", r"telegram", r"\bsignal\b", r"skype", r"en dehors de codeur", r"hors (?:de )?codeur",
                r"sans passer par codeur", r"appelez[- ]moi au", r"contactez[- ]moi (?:au|sur|par)", r"[ée]crivez[- ]moi (?:à|sur)"]
SCAM = {
    "paiement par chèque / surplus à reverser": [r"\bch[eè]que\b", r"\btrop[- ]per[çc]u\b", r"\breverser\b"],
    "achat de matériel ou logiciel chez « notre fournisseur »": [r"notre fournisseur", r"acheter (?:le |du )?mat[ée]riel"],
    "frais demandés au freelance": [r"frais d'inscription", r"frais de dossier", r"payer (?:des |les )?frais", r"caution"],
    "paiement en crypto": [r"\busdt\b", r"\bbitcoin\b", r"\bcrypto(?:monnaie)?s? (?:en )?paiement", r"pay[ée] en crypto"],
    "entretien uniquement par messagerie": [r"entretien (?:sur|via|par) (?:telegram|whatsapp|signal)"],
}
UNPAID = {
    "test ou maquette gratuite demandée avant sélection": [r"test (?:gratuit|non r[ée]mun[ée]r)", r"maquette gratuite",
                                                            r"(?:exemple|essai) gratuit", r"avant toute r[ée]mun[ée]ration"],
    "paiement en parts / % des ventes / après succès": [r"\ben parts?\b", r"\bequity\b", r"\bassoci[ée]\b",
                                                        r"pourcentage (?:sur|des) (?:les )?(?:ventes|b[ée]n[ée]fices|ca)",
                                                        r"r[ée]mun[ée]r[ée] (?:sur|aux?) (?:les )?(?:ventes|r[ée]sultats)",
                                                        r"pay[ée] (?:quand|lorsque|apr[eè]s) (?:le|les) ", r"\bb[ée]n[ée]vol",
                                                        r"r[ée]mun[ée]ration (?:au|par) (?:rendez-vous|rdv|r[ée]sultat|lead|vente)",
                                                        r"\bprime (?:li[ée]e|au r[ée]sultat|sur)", r"\bcommission sur\b",
                                                        r"montants? (?:sont |seront )?pr[ée]sent[ée]s? lors"],
    "« comme tel site » sans cahier des charges": [r"\bcomme (?:le site|ce site|dans le lien|sur le lien)\b",
                                                   r"\bun site comme\b", r"\bclone de\b", r"\bsimilaire [àa]\b"],
}

JOB = [r"\b\d+\s?ans d'exp[ée]rience\b", r"\b[ée]quipe de \d+ personnes\b", r"\bsous la responsabilit[ée] d", r"\bcdi\b", r"\bcdd\b", r"\brecruter\b", r"\brecrutement\b", r"\bpostes? (?:est|à pourvoir|comporte)\b",
       r"\bint[ée]gr[ée]\(?e?\)? [àa] une [ée]quipe\b", r"\bsalaire\b"]


def _n(text: str) -> str:
    return unicodedata.normalize("NFC", text).replace(" ", " ").replace("\xa0", " ").lower()


def _int(s: str) -> int:
    return int(re.sub(r"[\s.]", "", s))


def parse_meta(text: str) -> dict:
    t = _n(text)
    m = {}
    budget_line = re.search(r"budget indicatif\s*:\s*([^\n]+)", t)
    zone = budget_line.group(1) if budget_line else t
    for pat, band in BANDS:
        if re.search(pat, zone):
            m["budget"] = {"low": band[0], "high": band[1], "kind": band[2]}
            break
    if x := re.search(r"(\d[\d\s]*)\s+offres?\b", t):
        m["offers"] = _int(x.group(1))
    elif x := re.search(r"(\d[\d\s]*)\s+freelances ont r[ée]pondu", t):
        m["offers"] = _int(x.group(1))
    if x := re.search(r"(\d[\d\s]*)\s+propositions de devis en moins de (\d+)\s?h", t):
        m["quotes_fast"] = {"n": _int(x.group(1)), "hours": int(x.group(2))}
    if x := re.search(r"montant moyen des devis propos[ée]s\s*:\s*(\d[\d\s.]*)\s?€", t):
        m["avg_quote"] = _int(x.group(1))
    if x := re.search(r"estimation du d[ée]lai\s*:\s*(\d+)\s*jours?", t):
        m["est_days"] = int(x.group(1))
    if x := re.search(r"(\d[\d\s]*)\s+vues\b", t):
        m["views"] = _int(x.group(1))
    if x := re.search(r"publication\s*:\s*(\d{1,2})\s+([a-zéû]+)\s+(\d{4})\s+[àa]\s+(\d{1,2})h(\d{2})", t):
        d, mon, y, hh, mm = x.groups()
        if mon in MONTHS:
            m["published"] = dt.datetime(int(y), MONTHS[mon], int(d), int(hh), int(mm)).isoformat(timespec="minutes")
    if "fermé" in t[:2000] and "ouvert" not in t[:2000]:
        m["closed"] = True
    return m


def find_gaps(text: str) -> list[str]:
    t = _n(text)
    return [k for k, pats in GAPS.items() if not any(re.search(p, t) for p in pats)]


def find_flags(text: str) -> list[str]:
    t = _n(text)
    flags = []
    if EMAIL.search(text) and "@codeur" not in t:
        flags.append("hors plateforme : une adresse email est dans le projet")
    if PHONE.search(text):
        flags.append("hors plateforme : un numéro de téléphone est dans le projet")
    if any(re.search(p, t) for p in OFF_PLATFORM):
        flags.append("hors plateforme : demande de passer par une messagerie ou un contact direct")
    for label, pats in SCAM.items():
        if any(re.search(p, t) for p in pats):
            flags.append(f"arnaque probable : {label}")
    if any(re.search(p, t) for p in JOB):
        flags.append("info : ressemble à un poste salarié (recrutement, CDI, intégration à une équipe), pas à une mission")
    for label, pats in UNPAID.items():
        if any(re.search(p, t) for p in pats):
            flags.append(f"risque de travail non payé : {label}")
    return flags


def plan_cost(plan: str) -> float:
    price, credits = plan.split("/")
    return round(float(price.replace(",", ".")) / float(credits), 2)


def price_maths(price: float, commission_pct: float = 4.0, commission_min: float = 5.0) -> dict:
    if price <= 0:
        raise ValueError("price must be > 0")
    com = round(max(price * commission_pct / 100, commission_min), 2)
    return {"price_excl_vat": round(price, 2), "codeur_commission": com, "you_receive_excl_vat": round(price - com, 2)}


def triage(meta: dict, flags: list[str], gaps: list[str], price: float | None, now: dt.datetime | None,
           kind_wanted: str | None = None, rate: float | None = None, skills: list[str] | None = None,
           text_n: str = "") -> dict:
    """Score 0-100 and reasons. Higher = better use of a credit and of your time."""
    score, why = 50, []
    if meta.get("closed"):
        return {"score": 0, "verdict": "skip", "why": ["projet fermé"]}
    if any(f.startswith("arnaque") for f in flags):
        return {"score": 0, "verdict": "skip", "why": [f for f in flags if f.startswith("arnaque")]}
    for f in flags:
        if f.startswith("risque"):
            score -= 20; why.append(f)
        elif f.startswith("info"):
            score -= 30; why.append(f)
        elif f.startswith("hors plateforme"):
            score -= 10; why.append(f + " (répondre sur Codeur uniquement)")
    offers = meta.get("offers")
    if offers is not None:
        if offers >= 40:
            score -= 25; why.append(f"{offers} offres déjà : la vôtre sera noyée sauf angle très précis")
        elif offers >= 20:
            score -= 12; why.append(f"{offers} offres déjà")
        elif offers <= 5:
            score += 15; why.append(f"seulement {offers} offre(s) : vous serez lu")
    age_h = None
    if now and meta.get("published"):
        age_h = (now - dt.datetime.fromisoformat(meta["published"])).total_seconds() / 3600
        if age_h > 72:
            score -= 15; why.append(f"publié il y a {age_h / 24:.0f} jours : le client a souvent déjà choisi")
        elif age_h < 3:
            score += 10; why.append(f"publié il y a {age_h:.1f} h : tôt, c'est un avantage")
    b = meta.get("budget")
    if b and b["kind"] == "fixed" and b["high"] is not None and b["high"] <= 500:
        score -= 10; why.append("budget < 500 € : peu de marge pour cadrer et livrer")
    if b and b["kind"] == "day" and b["high"] is not None and b["high"] <= 200:
        score -= 15; why.append("TJM < 200 €/jour")
    is_job = any(f.startswith("info") for f in flags)
    if b and b["kind"] == "fixed" and b["low"] >= 10000 and not is_job:
        score += 5; why.append("budget ≥ 10 000 €")
    if len(gaps) >= 3:
        score -= 10; why.append("brief très vague (" + ", ".join(gaps) + ")")
    if price and b and b["kind"] == "fixed":
        if b["high"] is not None and price > b["high"] * 1.5:
            score -= 10; why.append(f"votre prix ({price:g} €) dépasse nettement la fourchette du client")
        elif price < b["low"]:
            why.append(f"votre prix ({price:g} €) est sous la fourchette : vérifiez le périmètre")
    if rate and b and b["kind"] == "day":
        if b["high"] is not None and rate > b["high"] * 1.2:
            score -= 10; why.append(f"votre TJM ({rate:g} €) dépasse la fourchette du client ({b['high']} €/jour max)")
    if price and meta.get("avg_quote") and not (b and b["kind"] == "day"):
        r = price / meta["avg_quote"]
        why.append(f"votre prix = {r:.0%} du devis moyen ({meta['avg_quote']} €)")
    if skills is not None:
        hit = [k for k in skills if re.search(r"(?<![a-z0-9])" + re.escape(k) + r"(?![a-z0-9])", text_n)]
        if not hit:
            score -= 25; why.append("aucune de vos compétences (" + ", ".join(skills) + ") n'apparaît dans le projet")
        elif len(hit) >= 2:
            score += 10; why.append("compétences en commun : " + ", ".join(hit))
        else:
            why.append("compétence en commun : " + hit[0])
    if kind_wanted and b and b["kind"] != kind_wanted:
        score -= 10; why.append("format (forfait / TJM) différent de ce que vous cherchez")
    score = max(0, min(100, score))
    verdict = "go" if score >= 60 else "maybe" if score >= 35 else "skip"
    return {"score": score, "verdict": verdict, "why": why, "age_hours": None if age_h is None else round(age_h, 1)}


def analyse(text: str, price: float | None = None, rate: float | None = None, days: float | None = None,
            plan: str = "31.90/80", now: dt.datetime | None = None, commission_pct: float = 4.0,
            skills: list[str] | None = None) -> dict:
    if price is None and rate and days:
        price = rate * days
    meta, flags, gaps = parse_meta(text), find_flags(text), find_gaps(text)
    out = {"meta": meta, "missing": gaps, "flags": flags, "triage": triage(meta, flags, gaps, price, now, rate=rate, skills=skills, text_n=_n(text)),
           "credit_cost_eur": plan_cost(plan)}
    if price:
        out["price"] = price_maths(price, commission_pct)
        if rate and days:
            out["price"].update({"day_rate": rate, "days": days})
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file", help="texte du projet, ou - pour stdin")
    ap.add_argument("--price", type=float, help="votre prix forfaitaire HT")
    ap.add_argument("--rate", type=float, help="votre TJM HT (avec --days)")
    ap.add_argument("--days", type=float, help="jours estimés")
    ap.add_argument("--plan", default="31.90/80", help="abonnement prix/crédits (défaut 31.90/80, formule Pro)")
    ap.add_argument("--commission", type=float, default=4.0, help="commission Codeur %% (défaut 4, minimum 5 € HT)")
    ap.add_argument("--now", help="date/heure actuelle 'YYYY-MM-DD HH:MM' (défaut : maintenant)")
    ap.add_argument("--skills", help="vos compétences, séparées par des virgules (ex. laravel,vue,stripe)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else open(a.file, encoding="utf-8").read()
    now = dt.datetime.fromisoformat(a.now) if a.now else dt.datetime.now()
    skills = [k.strip().lower() for k in a.skills.split(",") if k.strip()] if a.skills else None
    r = analyse(text, a.price, a.rate, a.days, a.plan, now, a.commission, skills)
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return 0
    m, t = r["meta"], r["triage"]
    print(f"VERDICT {t['verdict'].upper()} ({t['score']}/100)")
    for w in t["why"]:
        print(f"  - {w}")
    facts = []
    if b := m.get("budget"):
        hi = f"{b['high']}" if b["high"] is not None else "+"
        facts.append(f"budget {b['low']}-{hi} €" + ("/jour" if b["kind"] == "day" else ""))
    for k, lab in [("offers", "offres"), ("avg_quote", "€ devis moyen"), ("est_days", "j délai estimé"), ("views", "vues")]:
        if k in m:
            facts.append(f"{m[k]} {lab}")
    if t.get("age_hours") is not None:
        facts.append(f"publié il y a {t['age_hours']:g} h")
    if q := m.get("quotes_fast"):
        facts.append(f"{q['n']} devis en moins de {q['hours']} h")
    if facts:
        print("projet : " + ", ".join(facts))
    print("manque au brief : " + (", ".join(r["missing"]) or "rien d'évident"))
    for f in r["flags"]:
        print(f"ALERTE {f}")
    print(f"coût d'une offre : 1 crédit de votre forfait (≈ {r['credit_cost_eur']:.2f} €) et le temps de l'écrire")
    if p := r.get("price"):
        print(f"prix {p['price_excl_vat']:.2f} € HT ; commission Codeur {p['codeur_commission']:.2f} € ; "
              f"vous recevez {p['you_receive_excl_vat']:.2f} € HT si le projet est payé via Codeur")
    return 0


if __name__ == "__main__":
    sys.exit(main())
