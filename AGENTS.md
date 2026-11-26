# AGENTS.md — Kajer Dak

B2B tender & bidding marketplace for Bangladeshi SMEs, built for AppQuest 2.0 (Applink by hSenid
Mobile on Banglalink). Buyers post tenders, sellers bid via web, SMS and USSD. Product name in this build: **VendorNest**. It replaces the working names Kajer Dak, Tendaak and BidMart in the product. Canonical spec: `docs/MASTER_PROJECT_CONTEXT.md` (Q15: it wins where it differs from `docs/masterplan.md` and `docs/PRD.md`). Do not edit those planning docs unless asked.

## Stack
- Frontend: React + Vite (`web/`). Bangla-first copy, English secondary; mobile-first, works on cheap Android.
- Backend: Django + DRF (`backend/`), PostgreSQL. Django Admin for seller verification.
- Async: management commands + cron first; Celery + Redis when needed.
- Deploy: VPS with a static egress IP (Dhaka/Singapore/Mumbai) — Applink allow-lists the IP (E1303). Not Vercel/serverless.

## Layout (Django apps)
`accounts` (one business account can post and bid; OTP login) · `tenders` · `bids` (sealed until close, weighted score + price, price prioritised) · `telco` (all Applink: client, callbacks, USSD sessions, subscription/CaaS) · `notifications` (SMS/web alerts) · `ratings`. Keep apps thin; no shared "utils" dumping ground.

## Default behaviour (lightweight, always)
Karpathy principles — defaults, not a ritual:
1. **Think before coding**: state assumptions; if two readings exist, ask.
2. **Simplicity first**: minimum code that solves the task; no speculative options/abstractions.
3. **Surgical changes**: touch only what the task needs; match existing style.
4. **Goal-driven**: define how you'll verify (test, command, screenshot) and verify before saying done.

## Skills are opt-in
Skills live in `.agents/skills/` (mirrored to `.claude/skills/`, `.cursor/skills/`). Index with
one-line triggers: `.agents/SKILLS.md`. **Load a skill only when the task genuinely matches its
trigger.** Never invoke skills by default on every message; small edits need none. Any upstream
instruction saying a skill must "always" be used (e.g. superpowers' using-superpowers, not
installed here; ponytail's session-wide mode) does not apply in this project.

Typical (optional) flow for a sizeable feature, scaled to size:
brainstorming → writing-plans → test-driven-development → subagent-driven-development →
verification-before-completion → requesting-code-review. A bug fix may just be
systematic-debugging + a test. A copy tweak needs nothing.

## Applink rules (non-negotiable whenever touching `telco/`)
- Credentials (`APPLINK_APP_ID`, `APPLINK_PASSWORD`) only from env via one settings module; never in code, logs, frontend or git.
- The browser never calls Applink; only the backend does, from the static IP.
- USSD sessions live in PostgreSQL/Redis keyed by session id — never in process memory.
- Callbacks: validate, persist, return 200 fast; do slow work in a queue/cron. Dedupe by request/message id (unique constraint).
- Charging (Subscription/CaaS): explicit consent with amount + frequency stored with timestamp; unique `externalTrxId` persisted before the call; `P1003` is pending, the charging notification is the truth; never re-run OTP to retry.
- Treat `subscriberId`/MSISDN as opaque (masking); send back exactly what you received.
- SMS copy: Bangla Unicode = 70 chars per segment (160 GSM-7). Keep alerts to one segment; include a short code/link.
- Look up contracts with `node .agents/vendor/applink-as-a-skill/tools/applink.mjs show <id>`; don't guess parameter names.
- The Applink skill is proprietary: use it, never copy/modify/commit it (`.gitignore` covers it). Run `.agents/install-skills.sh` on a fresh clone.

## Testing
- Backend: pytest + pytest-django; test scoring, award, deadlines, callback dedupe, USSD state, charging idempotency. Mock Applink (the skill's mock server / recorded fixtures), never hit live APIs in tests.
- Frontend: Playwright E2E for the demo path (webapp-testing skill) — post tender → SMS alert → bid (web + USSD) → compare → award.

## Conventions
- Bangla-first UI strings via i18n files, not hard-coded; amounts in ৳ with BDT integer poisha or Decimal, never float.
- Times stored UTC, shown Asia/Dhaka.
- Contract payments stay off-platform; revenue = Applink Subscription + CaaS fees.
- Commit small; one concern per PR; no secrets in commits.
