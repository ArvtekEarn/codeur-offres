# codeur-offres — spec (Lab #28, GO given 4 Dec 2026 ~16:00)

**What:** free Agent Skill for freelancers on Codeur.com (FR; "350k+ freelances" per Codeur). Paste a project page:
bid-or-skip triage, offer text in French, price/delay for the form, net after commission, warnings.
**Sibling of** malt-replies (Lab #27). Malt is inbound (client writes first); Codeur is outbound bidding with paid
credits, so the value here is the *triage* (which projects deserve a credit and 15 min) plus a first line that stands out.

**Facts used (checked 4 Dec 2026 on codeur.com):** plans €31.90 / €59.90 / €109.90 excl. VAT a month for 80 / 200 /
400 credits ([/subscriptions](https://www.codeur.com/subscriptions)); 4 % commission, min €5 excl. VAT, only on projects
won and paid through Codeur ([/pages/tarifs-codeur-com](https://www.codeur.com/pages/tarifs-codeur-com)). Project pages
show budget band, offers count, views, publication time, "N propositions de devis en moins de 2h", average quote,
estimated delay. Five live projects sampled 4 Dec: 7, 16, 80, 80, 145 offers.

**Competitors:** none found for Codeur specifically (no extension, no skill on GitHub/skills.sh, 4 Dec). Generic
"AI proposal writers" target Upwork (Lancer, GigRadar, Upwex at $20-50/month).

## v1 (built 4 Dec 2026)
- `skill/codeur-offres/SKILL.md`: triage rules, offer structure, pricing, follow-ups.
- `scripts/codeur_check.py` (stdlib, offline): parses the pasted page (budget band fixed or per day, offers, views,
  quotes in < 2 h, average quote, estimated delay, publication date → age), brief gaps, flags (scam, off-platform,
  unpaid work, job post), score 0-100 → GO / MAYBE / SKIP with reasons, credit cost from plan, commission maths.
- Tests on synthetic projects modelled on live listings.

## Out of v1
Browser extension or anything reading Codeur pages automatically (ToS, breaks), sending offers, hosted service,
tax/VAT advice, English UI of the output (Codeur is French).

## Distribution (needs his yes: public repo under ArvtekEarn)
Same as malt-replies: public repo + topics, `npx skills add` install to appear on skills.sh, auto-crawled directories.
## Kill rule
6 weeks after public: < 20★ and no issue → archive.
## Exposure
MIT, as-is, nothing automated or sent. Facts about Codeur prices are dated and sourced. Not near his job.

## Test drive 4 Dec 2026 (helper as the assistant, 5 live projects, fictional Laravel/Stripe profile)
Found and fixed: a cold-calling gig paid per appointment and a job post (CDI-style, VMware) both scored GO; no
skill match; loose gap regexes ("pages", "images"); no rule for all-SKIP or late availability; "why you" pushed
stretching. Now: base 50 so GO needs a positive signal, job post −30, pay-on-results patterns, `--skills`,
honest-gap rule. Result on the 5 live projects: all SKIP for that profile (correct: none fit). 20 tests.
