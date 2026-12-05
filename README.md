# codeur-offres

A free Agent Skill for freelancers on [Codeur.com](https://www.codeur.com). Paste a project: you get **bid or skip**
(is it worth one of your credits?), then an offer in French ready to paste, the price and delay to enter, and what
you keep after Codeur's 4 % commission. It flags scams, off-platform requests, unpaid "free test" work and job posts
disguised as missions. You send the offer yourself on Codeur. Nothing is sent, scraped or automated.

Unofficial; not affiliated with Codeur.com.

## Why
Popular projects get 40-150 offers, many within 2 hours. Each offer costs a credit (≈ €0.40 on the Pro plan) and,
more to the point, 15 minutes of your time. Bidding on fewer, better projects with a specific first line wins more.

## Install
- **Any agent (Claude Code, Cursor, Codex…):** `npx skills add ArvtekEarn/codeur-offres`
- **Claude Code plugin:** `/plugin install codeur-offres --marketplace ArvtekEarn/arvtek-skills`
- **Claude Code (manual):** copy `skill/codeur-offres/` to `~/.claude/skills/codeur-offres/`.
- **Claude.ai (web, desktop app; Free plan too):** download [`codeur-offres.zip`](https://github.com/ArvtekEarn/codeur-offres/releases/latest/download/codeur-offres.zip), then in Claude: Customize → Skills → **+** → Upload a skill. Code execution must be on (Settings → Capabilities). Paste your filled-in profile into the chat, or into a Project's instructions so it stays.
- Copy `profile.example.md` to `codeur-profile.md` in your working folder and fill it in.

Then: « Voici un projet Codeur, je réponds ? … »

## The checker alone
```
python3 skill/codeur-offres/scripts/codeur_check.py projet.txt --rate 450 --days 6 --skills laravel,stripe
```
```
VERDICT GO (85/100)
  - seulement 3 offre(s) : vous serez lu
  - publié il y a 1.5 h : tôt, c'est un avantage
  - compétences en commun : laravel, stripe
  - votre prix = 112% du devis moyen (2400 €)
projet : budget 1000-10000 €, 3 offres, 2400 € devis moyen, 12 j délai estimé, 120 vues, publié il y a 1.5 h
manque au brief : rien d'évident
coût d'une offre : 1 crédit de votre forfait (≈ 0.40 €) et le temps de l'écrire
prix 2700.00 € HT ; commission Codeur 108.00 € ; vous recevez 2592.00 € HT si le projet est payé via Codeur
```
Stdlib only, offline. Tests: `python3 -m unittest discover tests`.

## License
MIT.
