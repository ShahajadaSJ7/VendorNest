# Kajer Dak — skill index (opt-in)

Skills are **opt-in**. Load one only when the task in front of you matches its trigger below.
Do not load skills "just in case", do not chain the whole list, and ignore any upstream text that
says a skill must be invoked on every message (e.g. superpowers' `using-superpowers`, which is
deliberately **not installed** here). Small, obvious edits need no skill at all.

Files: `.agents/skills/<name>/SKILL.md` (mirrored at `.claude/skills/` and `.cursor/skills/`).
Sources, commits and licenses: `.agents/skills.lock.md`.

## Default (lightweight, no need to load)
| Skill | Use in this project |
|---|---|
| karpathy-guidelines | The 4 principles are already summarised in AGENTS.md. Open the file only when reviewing a diff for over-engineering or scope creep. |

## Applink / telco (hSenid, proprietary — use, never edit or copy)
| Skill | Use when |
|---|---|
| applink | Writing or changing any code that calls Applink (SMS, USSD, OTP, Subscription, CaaS). Query contracts with `node .agents/vendor/applink-as-a-skill/tools/applink.mjs show <id>` instead of recalling them. |
| applink-scaffold | Once: creating the Django `telco` app (config, client, models). |
| applink-callbacks | Building/changing the MO SMS, delivery report, USSD, subscription or charging-notification endpoints. |
| applink-debug | An Applink call/callback fails (E1303, E1313, P1003, sessions dying, no callbacks). |
| applink-review | Before merging any PR that touches `telco/`. |
| applink-golive | Before requesting production approval / the final demo. |

Sub-skills reference `references/…` relative to `.agents/vendor/applink-as-a-skill/`.

## Process (superpowers, MIT) — for multi-step features, not one-liners
| Skill | Use when |
|---|---|
| brainstorming | A new feature/flow is still fuzzy (e.g. weighted scoring rules, USSD menu tree). Skip for clear tasks. |
| writing-plans | A feature spans several files/apps and needs an ordered plan. |
| executing-plans | Working through an existing plan in a fresh session. |
| test-driven-development | New non-trivial logic: bid scoring, award, deadlines, charging, callback dedupe, USSD state machine. |
| subagent-driven-development | A plan has several independent tasks to hand to subagents. |
| dispatching-parallel-agents | 2+ truly independent tasks (e.g. web UI and USSD flow). |
| systematic-debugging | A bug or failing test whose cause is not obvious. |
| verification-before-completion | Before saying "done"/"fixed" on anything non-trivial. |
| requesting-code-review / receiving-code-review | Before merging a feature branch / when handling review comments. |
| using-git-worktrees / finishing-a-development-branch | Parallel feature branches / wrapping a branch up. |

## Minimal code (ponytail, MIT)
| Skill | Use when |
|---|---|
| ponytail | Only when asked ("ponytail", "simplest solution") or a change is ballooning. Per-task, not session-wide for this project. |
| ponytail-review | Reviewing a diff for bloat before merge. |

## Engineering checklists (addyosmani/agent-skills, MIT)
| Skill | Use when |
|---|---|
| security-and-hardening | Auth/OTP, file uploads (trade licence, work orders), permissions, before demo deploy. |
| api-and-interface-design | Designing DRF endpoints/serializers shared by web and USSD. |
| accessibility-engineering | Building React screens for low-end phones / Bangla UI. |
| shipping-and-launch | Deploying to the static-IP VPS / demo day prep. |

## Frontend, testing, documents (anthropics/skills, Apache-2.0)
| Skill | Use when |
|---|---|
| frontend-design | Designing a new React screen or the visual system (not for small tweaks). |
| webapp-testing | Playwright E2E of key flows (post tender → bid → compare → award). |
| pdf | Generating work orders / award letters / bid comparison PDFs. |
| skill-creator | Turning a repeated project workflow into a new project skill. |
| mcp-builder | Only if we expose Kajer Dak as an MCP server (future). |

## Research (Agent Reach, MIT)
| Skill | Use when |
|---|---|
| agent-reach | Built-in web search/fetch can't get the content (YouTube subtitles, GitHub, Reddit, etc.) for competitor/tender research. Read-only; never log in or post. CLI: `agent-reach` (v1.6.1, installed via `uv tool`). |
