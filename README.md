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
- **Claude.ai (web, desktop app; Free plan too):** download [`codeur-offres.zip`](https://github.com/ArvtekEarn/codeur-offres/releases/latest/download/codeur-offres.zip), then in Claude: Customize → Skills → **+** → Upload a skill. Paste your filled-in profile into the chat, or into a Project's instructions so it stays.
- Copy `profile.example.md` to `codeur-profile.md` in your working folder and fill it in.

Then: « Voici un projet Codeur, je réponds ? … »

## About this version
This edition runs no code: Claude does the triage (score and verdict), the alerts and the price maths itself,
following `SKILL.md`.

## License
MIT.
