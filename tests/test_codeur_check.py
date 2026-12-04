import datetime as dt
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, "..", "skill", "codeur-offres", "scripts")
sys.path.insert(0, SCRIPTS)
import codeur_check as cc  # noqa: E402

NOW = dt.datetime(2026, 12, 4, 16, 0)

GOOD = """Intégration Stripe sur une application Laravel existante
 Ouvert · 1 000 € à 10 000 € · 3 offres · 120 vues · 2 interactions
Nous avons une application Laravel en production et souhaitons ajouter les abonnements Stripe (3 formules),
la facturation et le portail client. Livrables : code sur notre GitLab, tests, documentation courte.
Démarrage dès que possible, mise en ligne avant fin janvier. Maquettes Figma fournies.
Budget indicatif : 1 000 € à 10 000 €
Publication : 04 décembre 2026 à 14h30
3 freelances ont répondu à ce projet
3 propositions de devis en moins de 2h
Montant moyen des devis proposés : 2 400 €
Estimation du délai : 12 jours
"""

CROWDED_OLD = """Site comme le lien avec abonnement
 Ouvert · Moins de 500 € · 71 offres · 6117 vues
Je voudrais un site comme dans le lien avec un abonnement.
Budget indicatif : Moins de 500 €
Publication : 01 décembre 2026 à 12h24
62 propositions de devis en moins de 2h
Montant moyen des devis proposés : 750 €
"""

SCAM = """Assistant développeur
Nous vous envoyons un chèque, vous achetez le matériel chez notre fournisseur et reversez le trop-perçu.
Entretien sur Telegram. Budget indicatif : 500 € à 1 000 €
"""

OFF = """Application mobile Flutter de réservation
Projet de 8 semaines, livrables : app iOS et Android. Contactez-moi sur WhatsApp au 06 12 34 56 78
ou jean.dupont@example.com. Budget indicatif : 1 000 € à 10 000 €
"""

UNPAID = """Créer une marketplace
Rémunéré sur les ventes, pourcentage sur les ventes pendant 2 ans. Merci de faire un test gratuit avant sélection.
Budget indicatif : 10 000 € et plus · 12 offres
"""

JOB = """Architecte infrastructure
Intégré(e) à une équipe de 8 personnes, vous interviendrez sur VMware. L'objectif est de recruter un architecte.
Budget indicatif : 200 à 500 €/jour · 16 offres
Publication : 02 décembre 2026 à 20h20
"""


class Meta(unittest.TestCase):
    def test_parse_good(self):
        m = cc.parse_meta(GOOD)
        self.assertEqual(m["budget"], {"low": 1000, "high": 10000, "kind": "fixed"})
        self.assertEqual(m["offers"], 3)
        self.assertEqual(m["avg_quote"], 2400)
        self.assertEqual(m["est_days"], 12)
        self.assertEqual(m["views"], 120)
        self.assertEqual(m["quotes_fast"], {"n": 3, "hours": 2})
        self.assertEqual(m["published"], "2026-12-04T14:30")

    def test_bands(self):
        self.assertEqual(cc.parse_meta(CROWDED_OLD)["budget"]["high"], 500)
        self.assertEqual(cc.parse_meta(JOB)["budget"], {"low": 200, "high": 500, "kind": "day"})
        self.assertEqual(cc.parse_meta(UNPAID)["budget"], {"low": 10000, "high": None, "kind": "fixed"})

    def test_nbsp_numbers(self):
        m = cc.parse_meta("Montant moyen des devis proposés : 37 050 €\n145\xa0offres")
        self.assertEqual(m["avg_quote"], 37050)
        self.assertEqual(m["offers"], 145)


class Triage(unittest.TestCase):
    def test_good_is_go(self):
        r = cc.analyse(GOOD, rate=450, days=6, now=NOW)
        self.assertEqual(r["triage"]["verdict"], "go")
        self.assertEqual(r["missing"], [])
        self.assertEqual(r["flags"], [])

    def test_crowded_old_is_skip(self):
        r = cc.analyse(CROWDED_OLD, price=900, now=NOW)
        self.assertEqual(r["triage"]["verdict"], "skip")
        self.assertTrue(any("71 offres" in w for w in r["triage"]["why"]))
        self.assertTrue(any("comme tel site" in f for f in r["flags"]))

    def test_scam_is_zero(self):
        r = cc.analyse(SCAM, now=NOW)
        self.assertEqual(r["triage"]["score"], 0)
        self.assertTrue(all(w.startswith("arnaque") for w in r["triage"]["why"]))

    def test_off_platform(self):
        f = cc.find_flags(OFF)
        self.assertTrue(any("email" in x for x in f))
        self.assertTrue(any("téléphone" in x for x in f))
        self.assertTrue(any("messagerie" in x for x in f))

    def test_unpaid(self):
        f = cc.find_flags(UNPAID)
        self.assertTrue(any("parts" in x for x in f))
        self.assertTrue(any("test" in x for x in f))
        self.assertNotEqual(cc.analyse(UNPAID, now=NOW)["triage"]["verdict"], "go")

    def test_job_post(self):
        self.assertTrue(any("poste salarié" in x for x in cc.find_flags(JOB)))

    def test_day_rate_over_band(self):
        r = cc.analyse(JOB, rate=700, days=10, now=NOW)
        self.assertTrue(any("TJM" in w for w in r["triage"]["why"]))


class TestDriveFixes(unittest.TestCase):
    """From the 4 Dec 2026 test drive on 5 live projects."""
    SETTER = ("Setter prise de RDV avec des agents immobiliers. Rémunération au rendez-vous et prime liée aux signatures, "
              "les montants sont présentés lors de l'échange. Budget indicatif : 500 € à 1 000 € · 7 offres")

    def test_pay_on_results_not_go(self):
        r = cc.analyse(self.SETTER, now=NOW)
        self.assertTrue(any("parts" in f for f in r["flags"]))
        self.assertNotEqual(r["triage"]["verdict"], "go")

    def test_job_post_not_go_even_with_big_budget(self):
        job = JOB.replace("200 à 500 €/jour", "10 000 € et plus") + "\n10 ans d'expérience requis."
        self.assertNotEqual(cc.analyse(job, now=NOW)["triage"]["verdict"], "go")

    def test_no_positive_no_go(self):
        plain = "Développement d'une API Python. Livrables : code et doc. 3 semaines. Budget indicatif : 1 000 € à 10 000 € · 25 offres"
        self.assertNotEqual(cc.analyse(plain, now=NOW)["triage"]["verdict"], "go")

    def test_skills(self):
        r = cc.analyse(GOOD, now=NOW, skills=["laravel", "stripe"])
        self.assertTrue(any("laravel" in w and "stripe" in w for w in r["triage"]["why"]))
        r = cc.analyse(GOOD, now=NOW, skills=["wordpress"])
        self.assertNotEqual(r["triage"]["verdict"], "go")

    def test_loose_gaps(self):
        self.assertIn("objectif / livrables", cc.find_gaps("Bonjour, des images pour mes pages."))


class Maths(unittest.TestCase):
    def test_commission(self):
        self.assertEqual(cc.price_maths(2700)["codeur_commission"], 108.0)
        self.assertEqual(cc.price_maths(2700)["you_receive_excl_vat"], 2592.0)

    def test_commission_minimum(self):
        self.assertEqual(cc.price_maths(80)["codeur_commission"], 5.0)

    def test_credit_cost(self):
        self.assertEqual(cc.plan_cost("31.90/80"), 0.4)
        self.assertEqual(cc.plan_cost("59,90/200"), 0.3)

    def test_bad_price(self):
        with self.assertRaises(ValueError):
            cc.price_maths(0)


class Cli(unittest.TestCase):
    def test_cli_runs(self):
        p = subprocess.run([sys.executable, os.path.join(SCRIPTS, "codeur_check.py"), "-", "--rate", "450",
                            "--days", "6", "--now", "2026-12-04 16:00"], input=GOOD, capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("VERDICT GO", p.stdout)
        self.assertIn("2592.00", p.stdout)


if __name__ == "__main__":
    unittest.main()
