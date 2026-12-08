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

## 2. Do the checks yourself
Read the project page text (title, description and the lines "Budget indicatif", "Publication", "N offres",
"Montant moyen des devis proposés", "Estimation du délai") and write down:

- **Project facts**: the budget band (Codeur shows fixed bands: moins de 500 €, 500 € à 1 000 €, 1 000 € à
  10 000 €, 10 000 € et plus; or day-rate bands: moins de 200 €/jour, 200 à 500 €/jour, 500 €/jour et plus);
  the number of offers; the average quote shown; Codeur's estimated delay; views; the publication date and time,
  and its age in hours from now; whether the project is closed ("Fermé").
- **Missing from the brief**: objectif / livrables (features, pages, specs, mock-ups), délai / date, techno /
  existant (the stack or the current site), contenus fournis (texts, photos, logo, charte, data).
- **Alerts**:
  - hors plateforme: an email address (other than @codeur) or a phone number; WhatsApp, Telegram, Signal, Skype;
    "en dehors de Codeur", "sans passer par Codeur", "appelez-moi au", "contactez-moi par";
  - arnaque probable: payment by cheque or "trop-perçu à reverser"; buy equipment or software from "notre
    fournisseur"; fees asked from the freelancer (frais d'inscription, frais de dossier, caution); payment in
    crypto; interview only by Telegram / WhatsApp / Signal;
  - travail non payé: a free test or mock-up before selection; pay in shares, equity, % of sales, "payé quand ça
    marche", bénévolat, pay per lead / appointment / result, commission only; "un site comme celui-ci / clone de"
    with no spec;
  - poste salarié: CDI, CDD, recrutement, salaire, "X ans d'expérience", "intégré à une équipe de N personnes".
- **Score 0-100**, to make the verdict consistent. Closed project or scam → 0, SKIP. Otherwise start at 50 and:
  each unpaid-work risk −20; job post −30; off-platform −10 (answer on Codeur only); 40+ offers −25, 20-39 −12,
  5 or fewer +15; published over 72 h ago −15, under 3 h ago +10; fixed budget ≤ 500 € −10; day-rate band ≤ 200 €
  −15; fixed budget ≥ 10,000 € (not a job) +5; 3 or more items missing from the brief −10; their price more than
  1.5 × the top of the client's band −10 (below the band: check the scope); their day rate more than 1.2 × the top
  of the day-rate band −10; none of the profile's core skills in the project −25, two or more +10. Clamp to 0-100.
  60+ = GO, 35-59 = MAYBE, under 35 = SKIP. Also give their price as a % of the average quote.
- **Costs and maths**: one offer = one credit = plan price ÷ credits (Pro: 31.90 / 80 ≈ 0.40 €), plus the time to
  write it. Price = days × day rate (or their fixed price); Codeur commission = 4 % of the price, minimum 5 € excl.
  VAT; they receive price − commission, if the project is paid through Codeur. E.g. 6 d × 450 = 2,700.00 € HT;
  commission 108.00 €; net 2,592.00 € HT. Without an estimate, give a low/high range in step 5, marked as your
  assumption. Use a code tool for the sums if you have one; otherwise re-check them.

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
  Show the commission and what they receive (from step 2) to the user only, not in the offer.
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
