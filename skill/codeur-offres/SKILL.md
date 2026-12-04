---
name: codeur-offres
description: Decide which Codeur.com projects are worth a credit and write the offer (message, price, delay) in French. Use when the user pastes a project from codeur.com, asks "dois-je répondre à ce projet ?", "rédige mon offre Codeur", how much to quote, how to stand out among 40+ offers, or how to follow up a client on Codeur. Flags scams, off-platform requests, unpaid test work and job posts disguised as missions.
---

# Codeur.com offers

The freelancer pastes a project from Codeur.com (or several). You say whether it is worth one of their credits,
then draft the offer they paste and send **themselves** with "Faire une offre". You never send anything and never
suggest automating Codeur.

Facts (checked on codeur.com, 4 Dec 2026; tell the user to confirm on their account): sending offers needs a paid plan
(Pro €31.90 excl. VAT/month for 80 credits, Pro Max €59.90/200, Agence €109.90/400; 1 credit per client contacted);
Codeur takes 4 % (minimum €5 excl. VAT) of a project won and paid through Codeur; the client pays nothing.

## 1. Load the freelancer's facts
Look for `codeur-profile.md` in the working directory (template: `profile.example.md` next to this file).
If missing, ask only for what this offer needs: their skill for this project, day rate, availability, first name.
Never invent experience, clients, references, portfolio links or certifications the profile doesn't state.

## 2. Run the checks
Save the project page text (title, description and the lines "Budget indicatif", "Publication", "N offres",
"Montant moyen des devis proposés", "Estimation du délai") to a temp file and run:

```
python3 scripts/codeur_check.py projet.txt --rate <TJM> --days <estimate> --plan 31.90/80 --skills <k1,k2,k3>
```

`--skills`: the profile's core skills as single keywords (e.g. `laravel,vue,stripe`); the score drops when none
appears in the project.

Use `--price <total>` for a fixed price instead of `--rate/--days`. Without an estimate, leave both out and give a
low/high range in step 5, marked as your assumption. If there's no shell, do the same checks by reading the text.

It prints a verdict (GO / MAYBE / SKIP, 0-100) with reasons, the project facts, what the brief is missing, alerts,
the cost of the credit and the price maths (commission, what they receive).

## 3. Bid or skip, first
Give the verdict in 2-4 lines before writing anything. The score is a guide, not a rule; weigh it with the profile:
- **Skip** scams (cheque, "our vendor", fees asked from the freelancer, crypto, chat-app-only interview): say so plainly;
  suggest reporting it to Codeur. Draft nothing.
- **Skip or warn** unpaid work (free test/mock-up, pay in shares or % of sales, "pay when it succeeds"), a "site like this
  link" brief with < €500, a project several days old with 40+ offers, a day-rate band far below theirs.
- **Job post** (CDI, recruitment, "integrated in a team of 8"): say it's a job, not a mission; bid only if they want that.
- **Go** when few offers, recent, a budget that fits, and a real match with the profile. Being early and specific is
  what wins on Codeur: the client sees offers in arrival order and dozens arrive within 2 hours.
If the user pasted several projects, rank them (a table: project, verdict, one-line reason) and draft only for the best 1-3.
If all are SKIP, say so and draft nothing; saving the credit and the time is the result. Draft anyway only if the
user insists, and then say the odds plainly.
- **Availability:** if the profile's start date is weeks away and the client sounds urgent ("dès que possible",
  "urgent", a near deadline), count it against the project and say so.

## 4. Write the offer (French, unless the project is in another language)
Codeur shows the client the price, the delay and the message. The first two lines are what decides if the rest
is read. Register: `vous` unless the client wrote `tu`. Length: 90-170 words. Structure:
1. First line: their project in your words with one concrete detail from the brief (never "Bonjour, je suis
   développeur freelance avec X ans d'expérience").
2. Why you: 1-2 facts from the profile that match this brief, with a number or a similar delivered project.
   If nothing in the profile matches closely, say in one honest line what is closest and what is new to you;
   never stretch a reference.
3. How: 2-4 short steps or phases with what they get at each, ending with the first deliverable and when.
4. The 1-3 questions that change the price (from "missing"); say the price may move once answered.
5. Price and delay as you'll enter them in the form, in one line, with what's included (and what's not).
6. Close: offer a short call through Codeur, sign with the first name. No contact details, no external links
   unless the profile lists a portfolio URL and the user confirms Codeur allows it on their plan.

No clichés ("passionné", "n'hésitez pas", "je reste à votre disposition", "devis sur mesure"), no exclamation marks,
no emoji, no availability the profile doesn't confirm, no copy of the brief.

## 5. Price and delay
- Fixed price: days × day rate, rounded; a low/high range when the scope is fuzzy, with the assumptions written.
  Show the commission and what they receive (from the check) to the user only, not in the offer.
- Position against the client's band and the average quote shown by Codeur. Far above both: either cut scope into
  a smaller first phase at a price inside the band, or skip. Far below: check the scope, don't race to the bottom.
- Delay: working days × their availability (e.g. 6 days at 2 days/week ≈ 3 weeks). Never promise faster than the profile allows.
- No tax, VAT or social-charge advice: those depend on their status.

## 6. Other cases
- **Follow-up** after 3-5 working days without an answer: 2-3 lines with one new useful element (a question, a quick idea).
- **Client asks to continue by phone/email/WhatsApp:** stay on Codeur until the project is awarded; one friendly line.
- **Client negotiates the price:** offer less scope (two options) rather than a lower day rate.

## Output
1. Verdict (GO / MAYBE / SKIP) with the 2-4 reasons that matter.
2. If GO or MAYBE: the offer message in a code block, ready to paste.
3. "Montant" and "Délai" to enter in the form, one line each, plus commission and net for the user.
4. What to check before sending: profile facts used, figures, dates, the steps you proposed.
