# VendorNest: Master Project Context

> **Name resolved (Q16).** The team chose **VendorNest** as the final product name. It replaces the working names Kajer Dak, Tendaak and BidMart. Older sections below still say Kajer Dak where they record that history.

> **Tenders that find you, even on a button phone.**
> টেন্ডার আসবে আপনার কাছে, বাটন ফোনেও।

## Document metadata

| Field | Value |
|---|---|
| Document | `MASTER_PROJECT_CONTEXT.md`: the single authoritative project reference |
| Product (working name) | **Kajer Dak** (কাজের ডাক, "the call for work"). Proposed brand name **Tendaak** is *not adopted* (see §26, §27) |
| Product type | B2B tender and bidding marketplace for Bangladeshi SMEs, reachable by SMS, USSD and web |
| Owner | Abu Dhorr Ahsan and team ("Team [Name]" is still a placeholder in every artifact) |
| Competition | AppQuest 2.0, the Applink Innovation Hackathon (Applink by hSenid Mobile, on Banglalink). Theme 3, Next-Gen Commerce & Industrial Automation; Category 09, Industry 4.0 & Supply Chain Logistics. Track: Community & Industry or Inter-University (not yet fixed in the artifacts) |
| Version | 1.0 |
| Prepared | 22 Nov 2026 (Asia/Dhaka, UTC+6) |
| Supersedes as primary reference | `masterplan.md` (v2) and `PRD.md` (fact-checked). Both remain in the repo as source documents |
| Sources synthesised | `masterplan.md` (v2, called "masterplan_v2.md" by the owner), `masterplan-v1.md`, `PRD.md`, `competitive-strategy.xml`, `AGENTS.md`, `.agents/SKILLS.md`, the pinned Applink-as-a-Skill repo (`.agents/vendor/applink-as-a-skill`, commit `3f3a672f`), the pitch decks (`/workspace/kajer-dak-deck/index.html`, `mobile.html` and their `src/`), the AppQuest 2.0 delegate booklet (`/workspace/comp.txt`) and the recorded conversation decisions (see the note below) |
| Explicit exclusions | No day-by-day or dated build schedule (owner's instruction, t11u). No application source code |

**Note on conversation history.** The owner's conversation decisions are captured from the running project summary and from the artifacts that recorded them at the time (masterplan v1 records the stack-debate outcome and the "team knows Python" answer; the deck appendix records the multi-agent debate's cuts and additions; `AGENTS.md` and memory record the skill-usage rule). The raw CTO-interview widget answers could not be re-opened word for word while this document was being written. Where an interview answer is only known through its effect on v1/v2, that is how it is cited. Anything that could not be traced to a source is labelled **UNDECIDED** or **RECOMMENDED**, never **CONFIRMED**.

### Status labels used throughout

| Label | Meaning in this document |
|---|---|
| **CONFIRMED** | Explicitly decided by the owner in conversation, **or** a hard external constraint verified in official documentation (Applink portal or pinned Applink skill, the AppQuest booklet). The source is named |
| **PLANNED** | In scope in the latest masterplan v2 and the fact-checked PRD (the team's working plan). Intended for implementation, but not individually signed off line by line |
| **PROPOSED** | Suggested in an artifact or conversation and not yet accepted (for example the Tendaak name) |
| **RECOMMENDED** | Added by this document to fill a gap so a developer is not left guessing. Not an existing decision. Can be changed freely |
| **UNDECIDED** | Needs a decision. Listed again in §27 |
| **DEPRECATED** | Previously discussed or shown, then replaced or rejected. Must not be reintroduced |

Scope tags carried over from the masterplan: **[MVP]** (in the 30 Nov demo), **[MVP-lite]** (in the demo, deliberately minimal), **[Later]** (post-hackathon roadmap).

### Source priority used to resolve conflicts

1. The owner's latest explicit clarification or decision.
2. The owner's earlier explicit decisions.
3. The latest PRD (fact-checked 22 Nov 2026) and masterplan v2. **Where the PRD corrects the masterplan, the PRD wins** (Applink technical rules and market figures were re-verified for the PRD).
4. Earlier versions (masterplan v1, the pitch deck) and unconfirmed suggestions.

Conflicts that no later decision resolves are not silently settled; they are in §27.

---

## Table of contents

**PART I: PRODUCT FOUNDATION**
- [1. App Overview](#1-app-overview)
  - 1.1 Name and one-line description · 1.2 Plain-language explanation · 1.3 Central concept · 1.4 What makes it different · 1.5 Competition context and key dates
- [2. Product Vision and Objectives](#2-product-vision-and-objectives)
  - 2.1 Long-term vision · 2.2 Primary objective · 2.3 Secondary objectives · 2.4 Success · 2.5 Judging-criteria map
- [3. Problem Statement](#3-problem-statement)
  - 3.1 The problem · 3.2 Who experiences it · 3.3 Why existing solutions fall short · 3.4 Evidence · 3.5 Why it matters
- [4. Target Audience and User Personas](#4-target-audience-and-user-personas)
  - 4.1 Primary audience · 4.2 Secondary audience · 4.3 Personas · 4.4 Usage scenarios
- [5. Proposed Solution and Value Proposition](#5-proposed-solution-and-value-proposition)
  - 5.1 Core approach · 5.2 Problem → need → solution → benefit · 5.3 Value proposition per side · 5.4 Why choose Kajer Dak
- [6. Competitive Positioning](#6-competitive-positioning)
  - 6.1 Competitor map · 6.2 Verified facts vs our hypotheses · 6.3 USPs and positioning · 6.4 Levers adopted from the competitive analysis

**PART II: PRODUCT REQUIREMENTS AND FUNCTIONALITY**
- [7. User Roles and Permissions](#7-user-roles-and-permissions)
  - 7.1 Account model · 7.2 Roles · 7.3 Permission matrix · 7.4 Channel matrix
- [8. Core Features and Functional Requirements](#8-core-features-and-functional-requirements)
  - F1 Accounts and OTP sign-up · F2 Verification levels · F3 Seller onboarding (USSD, web, join-from-invite) · F4 Tender posting and lifecycle · F5 Invite your vendors · F6 Bring-your-client waiver · F7 Matching, alerts and quotas · F8 Alert-channel layer · F9 Bidding (sealed, OTP-signed) · F10 Joint bid · F11 Unsealing, comparison and scoring · F12 Comparative statement PDF · F13 Award and work-order PDF · F14 Completion and ratings · F15 Seller plans (Subscription) · F16 Verified+ badge (CaaS) · F17 Featured boost (CaaS) · F18 Verified-reach package · F19 Public tender seeding · F20 Admin · F21 Notifications catalogue · F22 Demo-only tooling
- [9. User Journeys and Application Workflows](#9-user-journeys-and-application-workflows)
  - J1 Buyer posts and invites · J2 Seller joins and bids by USSD · J3 Seller bids on web · J4 Unseal, compare, award · J5 Completion and rating · J6 Plan upgrade and charging · J7 Verification · J8 Joint-bid partner confirmation · J9 Admin seeding and moderation
- [10. Product Requirements Document (Consolidated PRD)](#10-product-requirements-document-consolidated-prd)
  - 10.1 Goals and non-goals · 10.2 Functional requirements · 10.3 Non-functional requirements · 10.4 Business rules · 10.5 Usability and accessibility · 10.6 Platform requirements · 10.7 Constraints and dependencies · 10.8 Acceptance criteria · 10.9 Success metrics · 10.10 Pilot price table

**PART III: USER INTERFACE AND EXPERIENCE**
- [11. UI/UX Design Principles](#11-uiux-design-principles)
  - 11.1 Principles · 11.2 Visual identity and palette · 11.3 Typography · 11.4 Iconography, spacing, layout · 11.5 Copy and language rules · 11.6 Interaction patterns · 11.7 Responsive behaviour · 11.8 Accessibility · 11.9 Motion
- [12. Screen-by-Screen UI Specification](#12-screen-by-screen-ui-specification)
  - 12.1 USSD screens · 12.2 SMS templates · 12.3 Seller web screens · 12.4 Buyer web screens · 12.5 Shared web screens · 12.6 Admin screens
- [13. Navigation and Information Architecture](#13-navigation-and-information-architecture)

**PART IV: TECHNICAL ARCHITECTURE**
- [14. High-Level Technology Stack](#14-high-level-technology-stack)
- [15. System Architecture](#15-system-architecture)
- [16. Backend Architecture and Integration](#16-backend-architecture-and-integration)
  - 16.1 Responsibilities · 16.2 API architecture · 16.3 AuthN/AuthZ · 16.4 Background jobs · 16.5 Errors, logging, validation, rate limits · 16.6 Applink integration (dedicated) · 16.7 Other integrations
- [17. Conceptual Data Model](#17-conceptual-data-model)
- [18. Security, Privacy, and Trust](#18-security-privacy-and-trust)

**PART V: DEVELOPMENT BLUEPRINT**
- [19. Codebase Structure and Project Organization](#19-codebase-structure-and-project-organization)
- [20. Development Implementation Plan](#20-development-implementation-plan)
- [21. Testing and Quality Assurance](#21-testing-and-quality-assurance)
- [22. Deployment and Maintenance](#22-deployment-and-maintenance)

**PART VI: RISKS, STRATEGY, AND FUTURE DIRECTION**
- [23. Challenges and Proposed Solutions](#23-challenges-and-proposed-solutions)
- [24. Development Priorities and MVP Scope](#24-development-priorities-and-mvp-scope)
- [25. Future Roadmap and Scalability](#25-future-roadmap-and-scalability)

**PART VII: PROJECT HANDOVER AND REFERENCE**
- [26. Important Decisions and Product Rules](#26-important-decisions-and-product-rules)
- [27. Open Decisions and Unresolved Questions](#27-open-decisions-and-unresolved-questions)
- [28. Glossary and Technical Terminology](#28-glossary-and-technical-terminology)
- [29. Final Project Summary](#29-final-project-summary)
- [Appendix A. Sources](#appendix-a-sources)
- [Appendix B. Demo-day script and 2-minute video cut](#appendix-b-demo-day-script-and-2-minute-video-cut)
- [Appendix C. Naming shortlist](#appendix-c-naming-shortlist)

---

# PART I: PRODUCT FOUNDATION

## 1. App Overview

### 1.1 Name and one-line description

- **Working name:** Kajer Dak (কাজের ডাক). **CONFIRMED** as the working name; nothing has been renamed.
- **Proposed brand name:** Tendaak. **PROPOSED**, not adopted (trademarks unchecked; see Appendix C and §27).
- **One line:** *A sealed-bid B2B tender marketplace for Bangladesh that sends work to small suppliers by SMS and lets them bid from any phone, even a button phone, while buyers bring their own vendors along.*
- **Category:** B2B marketplace / e-procurement (private tenders and requests for quotation) for SMEs, built on telco channels (SMS, USSD, carrier billing).

### 1.2 Plain-language explanation

A school, NGO, clinic, event company or factory needs something made, say 2,000 school shirts or signboards for a district. Today it asks around, posts in a Facebook group or runs a newspaper ad, and ends up with a handful of quotes from people it already knows.

With Kajer Dak, the buyer posts the job once on a website. Every small supplier who has said "I do tailoring in Narayanganj" (or printing in Dhaka, and so on) gets a short Bangla text message with a tender number like **T104**. The supplier does not need a smartphone or mobile data: they dial a short code (USSD, the same kind of menu used to check phone balance), type the tender number, their price, how many days they need and how many pieces they can make, and confirm with a one-time code. Their bid is **sealed**: nobody, not even the buyer, can see any bid until the deadline.

At the deadline the bids open automatically. The buyer sees them sorted by price, can switch to a "best overall" ranking that also weighs delivery time, rating and verification, downloads a printable **comparative statement** for their purchase committee, and awards the job with a one-time code. The platform generates a **work order** document, texts the winner, and politely tells the others they were not selected. After delivery both sides confirm completion and rate each other, which builds reputation for next time.

The buyer can also paste in the phone numbers of vendors they already use. Those vendors get an invitation text, and their first contact with Kajer Dak drops them straight into that buyer's tender. That is how the marketplace fills with suppliers instead of starting empty.

Money for the contract itself never passes through Kajer Dak; buyer and seller pay each other directly (bank, bKash, Nagad). Kajer Dak earns from optional seller plans (more alerts, earlier alerts), a paid "Verified+" trust badge and buyer reach products, billed where possible through Applink (to the user's mobile airtime).

### 1.3 Central concept

**"The call comes to you."** Tenders are pushed to the supplier's phone, matched by **category × district**, and answered from the phone in under a minute, with bids that are sealed and OTP-signed so the result is fair and documentable. **PLANNED** (core loop, never to be cut; see §24).

### 1.4 What makes it different

| Differentiator | Status | Why it matters |
|---|---|---|
| Sealed, OTP-signed bids **from a button phone over USSD** | PLANNED [MVP] | No Bangladeshi competitor found in the 22 Nov 2026 research offers USSD bidding |
| **Buyer-invites-vendors SMS loop** with join-from-invite | PLANNED [MVP] | Demand recruits its own supply; solves cold start and the "buyers already have vendors" objection |
| **Bring-your-client waiver** | PLANNED [MVP] | Rewards sellers who bring buyers |
| **Joint bids** for micro-units (2–5 units pooling capacity) | PLANNED [MVP-lite] | Lets tiny units win jobs too big for one |
| Comparative statement PDF and work-order PDF | PLANNED [MVP] | A paper trail purchase committees accept |
| Honest, plain-language verification levels (Basic / Verified / Verified+) | PLANNED [MVP] | Badge text says exactly what was checked |
| Free bidding; revenue from quotas, badges and buyer reach | PLANNED [MVP], prices are pilot | Does not tax the behaviour a new marketplace needs |
| Bangla-first on SMS and web | CONFIRMED principle | Target users think in Bangla |

**One-line position:** *The only sealed-bid B2B tender marketplace in Bangladesh that works on a button phone, and buyers bring their own vendors.* (Positioning claim, based on the competitive research; not an independently audited fact.)

### 1.5 Competition context and key dates

| Item | Detail | Source |
|---|---|---|
| Submission | 30 Nov 2026, 11:59 PM BST, through the official portal (opens 24 Nov) | Booklet; masterplan v2 |
| Mentoring | 24–30 Nov | Booklet; masterplan |
| Round 1 (shortlist) | 1–4 Dec (booklet also shows "Shortlist 1 to 5 Dec"); top 10 per track go to the finale | Booklet |
| Enhancement sprint | 6–16 Dec; finalists must have a **production-ready Applink app with live APIs, not only sandbox, by 16 Dec** | Booklet; masterplan v1 |
| Grand Finale | December 2026, physical, live demo + jury Q&A; date and venue TBA | Booklet |
| Submission package | 8-page English proposal PDF (P1 name/team, P2 executive summary, P3 problem, P4 solution, P5 technical implementation, P6 Applink APIs and user flows, P7 revenue model + 6-month business plan + marketing, P8 "Blank Page Challenge"), GitHub repo accessible to the jury, demo video ≤ 2 minutes in English showing Applink working, portal form, deployed URL (optional, encouraged). Disclose open-source libraries, third-party services and AI tools. Declare earlier code, ideas or assets. Use test data, not real subscriber data. Keep repo, URL and video accessible until the finale ends | Booklet; masterplan v2 §10 |
| Applink admin | SP account and app approval emails to support@applink.com.bd were due by 22 Nov; send immediately if not sent. Build against the Applink-as-a-Skill mock server until approval lands | Masterplan v2 §5; PRD §6.7 |

These are competition gates, not a build schedule. The build itself is described as dependency-ordered phases in §20 with no day or date scheduling (owner's instruction).

---

## 2. Product Vision and Objectives

### 2.1 Long-term vision

Give every small and micro supplier in Bangladesh, including the roughly one in four households without a smartphone, a fair, documented shot at B2B work, and give buyers a trustworthy, paper-trailed way to source from them. Over time Kajer Dak becomes the record of who delivered what, at what price, which unlocks subcontract documentation (RMG), working-capital referrals and a fair-price index (all **[Later]**, §25). **PLANNED** direction.

### 2.2 Primary objective (hackathon)

A working live demo in which **Applink does the core work**: SMS, USSD and OTP must work end to end for the 30 Nov video, with Subscription and CaaS live if approval allows (otherwise sandbox or mock, labelled honestly). Nearly half the score (45%) comes from innovation (25%) and Applink integration (20%). **CONFIRMED** objective (masterplan v1 and v2, PRD).

### 2.3 Secondary objectives

1. **Business:** a revenue model judges can believe (free bidding, paid seller quotas and badges, buyer-paid reach) on foundations (accounts, data model, a pluggable alert layer) that go live after the finale **without a rewrite**. **PLANNED.**
2. **Impact:** give SMEs with only a basic phone a fair shot at contracts (SDG 9 and SDG 12). **PLANNED.**
3. **Production readiness:** meet the booklet requirement of a production-ready app on live Applink APIs by 16 Dec if shortlisted. **CONFIRMED** external requirement.

### 2.4 What success looks like

| Horizon | Success signal | Status |
|---|---|---|
| Competition | Deployed demo where Applink SMS, USSD and OTP visibly work (or the mock server, labelled); five Applink APIs each doing an essential job, listed on proposal P6; complete submission package | PLANNED |
| Product (tracked in admin from day one) | Alerts sent (by channel, live vs stubbed, delivery status); invite funnel invited → joined → bid; bids per tender; plan and charge status with pending never treated as paid | PLANNED |
| 0–3 month pilot | ~20 hand-onboarded buyers; first 100–300 sellers in apparel, printing and signage in Dhaka and Narayanganj; invite → join → bid conversion; 2-week willingness-to-pay test with ~30 suppliers at ৳30, ৳99 and ৳199; anchor buyers converted to paid verified-reach after 3 free tenders | PLANNED [Later] |

**No numeric conversion targets have been set.** Do not invent them (see §27).

### 2.5 Judging-criteria map

| Criterion (weight) | What earns it |
|---|---|
| Innovation & originality (25%) | Sealed, OTP-signed bids from a button phone over USSD; the buyer-invites-vendors SMS loop; joint bids for micro-units |
| Applink integration (20%) | Five Applink APIs, each essential: SMS (alerts, invites), USSD (join, bid), OTP (signing), Subscription (seller tiers on airtime), CaaS (Verified+ and featured boost) |
| Technical implementation (20%) | Static-IP VPS (`E1303` otherwise), USSD sessions in the database, idempotent callbacks, background fan-out, pluggable alert-channel layer with operator routing, generated PDFs |
| Business viability (20%) | Free bidding; seller tiers anchored on ৳30 airtime alert plans and ৳200/month SMS add-ons; buyer reach anchored on Alltender's ৳6,000 per notice (its other page lists ৳10,000; §27). All prices labelled *pilot prices, to be validated* |
| Problem-solution fit & impact (10%) | Rafiq's story; about a quarter of households have no smartphone; seeded public printing and stationery tenders make the feed real on day one |
| Presentation & Blank Page (5%) | Demo-day script (Appendix B); proposal P8 shows the competitive map plus the "button phone to work order" flow |

---

## 3. Problem Statement

### 3.1 The problem

Private, small and local B2B work in Bangladesh is scattered across newspaper ads (gone the next day), Facebook groups (lost in the scroll), WhatsApp forwards (only your circle) and word of mouth (who you know). Two sides never find each other:

- **Small suppliers** never hear about the work, especially Bangla-first ones with little or no mobile data and no smartphone. The deck captures it in Rafiq's words: *"কাজের খবর পেলে তো বিড করতাম"* ("If I had heard about the job, I would have bid").
- **Buyers** get a handful of bids, cannot easily judge who is trustworthy, and lack a clean paper trail their board or purchase committee will accept.

### 3.2 Who experiences it

- Micro and cottage suppliers: tailoring units, printers, sign makers, packaging shops. First focus Dhaka and Narayanganj.
- Buyers with recurring procurement needs: schools, NGOs, clinics, event companies, RMG factories outsourcing overflow, real estate developers.

### 3.3 Why existing solutions fall short

| Existing option | Shortfall |
|---|---|
| Tender aggregators (TenderBazar, Tender Bangladesh, Alltender, bdtender, Bidorix) | Push public notices one way; no on-platform bidding, no USSD, no private B2B tenders, no ratings or verification |
| Government e-GP | Public tenders only; registration costs Tk 5,000, needs Class-I attested documents posted to BPPA |
| iVendorz and RMG platforms (Threadwel, Sopra, Fabric Lagbe, ProQ) | Web or smartphone only; nothing on SMS, USSD, Bangla or micro-units |
| Facebook, WhatsApp, LinkedIn, phone | Free and habitual, but no sealed or fair bids, no paper trail, no reputation, needs data |

### 3.4 Evidence (re-verified 22 Nov 2026 unless stated)

| Fact | Figure | Verification |
|---|---|---|
| Economic units (Economic Census 2024) | 1.17 crore units: 56.67% micro, 38.74% cottage, 4.20% small; Dhaka division 27.08% | Re-verified via The Business Standard (7 Apr 2026) citing BBS |
| Household connectivity (BBS, Jul–Sep 2025) | 98.9% have a mobile phone; 72.4% a smartphone → roughly a quarter without a smartphone | Re-verified via TBS (18 Dec 2025) |
| Applink SMS reach | Banglalink 38.07M active subscriptions, **19.9%** share of 191.39M (Sep 2026). Applink SMS is two-way messaging to Banglalink subscribers only | Re-verified: BTRC figures via BSS (12 Nov 2026) and telecom.imtiazkarim.com; official Applink portal |
| Public demand in launch verticals | TenderBazar live counter 22 Nov 2026: 266 "Office Stationeries/Printing Materials", 115 "Printing/Packaging/Publication Works", 2 "Tailoring/Dress Making/Sewing Works"; site totals 3,568 new live, 5,495 total | Re-verified on tenderbazar.com |
| Paid-alert habit | Aggregators ~৳1,000/month (TenderBazar ৳1,000 + 5% VAT, SMS add-on ৳200/month/number); Tender Bangladesh ৳99/7 days up to ৳12,000/730 days; Alltender buyer publishing **৳6,000** per notice on one page and **৳10,000** single tender on another | Re-verified; Alltender's own site is inconsistent (§27) |
| Public e-GP | 143,374 registered tenderers (Nov 2025, BPPA); **166,549** registered tenderers/consultants (166,202 national + 347 international) live on 22 Nov 2026, plus 3,698 individual consultants. Registration Tk 5,000, renewal Tk 2,000; 200–300 new registrations a day after PPR 2025 (in force 28 Sep 2025) | Nov 2025 via TBS (9 Dec 2025); live count on eprocure.gov.bd RegistrationDetails |
| Informal incumbent | 5 lakh+ BD business pages on Facebook (e-CAB estimate, 2024 source) | Re-verified in TBS (29 Jul 2024); no newer count found |
| RMG overflow | Subcontracted factories make ~10% of RMG exports (BGMEA, Aug 2025) | Re-verified via TBS (27 Aug 2025) |

### 3.5 Why solving it matters

The addressable base is micro and cottage units, not only formal factories. A supplier without data is invisible to every web-only competitor. Buyers lose price competition and accountability. Documented, sealed awards also create the records later needed for subcontract documentation and access to finance (§25).

---

## 4. Target Audience and User Personas

No demographic statistics beyond §3.4 are claimed. Personas are illustrative (the deck labels Rafiq "illustrative persona").

### 4.1 Primary audience: small sellers

Tailoring units, printers, sign makers, packaging shops. First focus: **Dhaka and Narayanganj**; first categories: **office stationery and printing, printing and packaging, tailoring** (signage also named for the pilot). **PLANNED.**

- **Characteristics:** cheap or button phone, patchy data, Bangla-first, little time.
- **Needs:** hear about relevant work quickly; bid without hassle; be judged fairly; build a track record.
- **Pain points:** work reaches them only through networks they may not be in; no data for web portals; no proof of past performance.

### 4.2 Secondary audience: buyers

Schools, NGOs, clinics, event companies, RMG factories outsourcing overflow, real estate developers. **PLANNED.**

- **Needs:** more and better bids from trustworthy suppliers; a clean paper trail (comparative statement, work order); ability to bring their existing vendors along.
- **Pain points:** few quotes; can't judge trust; board or purchase committees demand documentation.

### 4.3 Other participants

- **Joint-bid groups** (MVP-lite): 2–5 micro-units pooling capacity; one lead bidder lists partner units.
- **Admin:** the Kajer Dak team, keeping the marketplace honest.

### 4.4 Personas

**Hero persona: Rafiq (seller).** Runs a 6-machine tailoring unit in Narayanganj. Cheap phone, patchy data, thinks in Bangla. *If it doesn't work on his phone in under a minute, it doesn't work.* Uses SMS and USSD; may never open the website.

**Second persona: Nasrin (buyer).** Buys uniforms and printed material for a school group in Dhaka. Already has 6 vendors she trusts but wants more quotes and a comparative statement her board will accept. Uses the web dashboard.

### 4.5 Usage scenarios

1. Nasrin posts T104 (2,000 school shirts in the demo script; 5,000 shirts in the SMS sample) and pastes 3 of her vendors' numbers. Rafiq, one of them, gets an invite SMS, dials USSD, joins in a few steps and bids.
2. A printer in Dhaka who follows "printing × Dhaka" gets an alert for a seeded public notice; it shows the source and link, and can't be bid on in Kajer Dak.
3. Three tailoring units bid jointly on a big order; the lead bids, two partners confirm by OTP.
4. A seller upgrades to Pro on USSD to get alerts 30 minutes earlier; billing goes to airtime through Applink Subscription.

---

## 5. Proposed Solution and Value Proposition

### 5.1 Core approach

Kajer Dak puts the tender on the supplier's phone and gives the buyer a fair, documentable way to choose. Channels:

- **SMS** (Applink, Banglalink live; other operators stubbed in the demo): alerts, invites, partner confirmations, award and not-selected messages, deadline reminders. Bangla script.
- **USSD** (Applink): join, browse, bid, joint-bid flag, my bids, my plan. **Plain ASCII only** (romanized Bangla or English).
- **Web** (React): buyers' primary channel; optional for sellers (feed, profile, documents, plans).
- **OTP** (Applink): signs sign-up, bids, awards, completion and partner confirmations (but see the OTP open question, §27 Q1).
- **Subscription and CaaS** (Applink carrier billing): seller plans, Verified+ and featured boost.

### 5.2 Problem → need → solution → benefit

```mermaid
flowchart LR
    P1["Sellers never hear about work"] --> N1["Get relevant jobs without data"] --> S1["Category x district SMS alerts + USSD bidding"] --> B1["More sellers reached, incl. button phones"]
    P2["Buyers get few bids"] --> N2["Wider, faster supply"] --> S2["Matching fan-out + invite-your-vendors loop"] --> B2["More bids per tender"]
    P3["Can't judge trust"] --> N3["Know who is reliable"] --> S3["Verification levels + ratings + completed jobs"] --> B3["Informed awards"]
    P4["No paper trail"] --> N4["Documents a committee accepts"] --> S4["Sealed OTP-signed bids, comparative statement, work order"] --> B4["Defensible, auditable awards"]
    P5["Cold start"] --> N5["Supply on day one"] --> S5["Vendor invites, seeded public notices, anchor buyers"] --> B5["Live feed from launch"]
```

*Explanation:* each row reads left to right: the problem, the user need behind it, the Kajer Dak mechanism, and the expected benefit.

### 5.3 Value proposition per side

- **Seller:** "Tenders that find you, even on a button phone." Free bidding; jobs matched to your trade and district; fair sealed bidding; reputation that wins the next job.
- **Buyer:** post once, the right sellers get the call; bring your own vendors in one SMS; compare sealed bids fairly; download the comparative statement and work order.
- **Ecosystem:** documented awards and completions (future subcontract documentation and finance referrals).

### 5.4 Why choose Kajer Dak over alternatives

Free like Facebook for bidding, but with filtering, button-phone reach, sealed signed bids, a delivery record and documents. Unlike aggregators, it carries private B2B tenders and lets you bid. Unlike iVendorz and RMG platforms, it reaches suppliers without smartphones or data.

---

## 6. Competitive Positioning

### 6.1 Competitor map

Facts from `competitive-strategy.xml` (research 22 Nov 2026, 55 sources); the PRD re-verified a subset.

| Competitor | What they do (verified unless marked) | Where Kajer Dak wins | Where they're ahead, and our answer |
|---|---|---|---|
| **iVendorz.com** (Dhaka; terms effective 15 Oct 2026; terms date not re-opened in the PRD pass) | Structured RFQs to licence-verified vendors; side-by-side comparative statement; "competitive blindness"; free for buyers; 17 sectors incl. packaging and printing; staff review every RFQ; one organisation per trade licence; no payments | Its site says nothing about SMS, USSD, Bangla or micro-units; web-only. We reach the button-phone long tail and have OTP-signed bids | Already has comparative statement and verified vendors → v2 adds both. **Threat: high on the web buyer side** |
| **Tender aggregators** (Tender Bangladesh, TenderBazar, Alltender, bdtender, Bidorix) | Paid one-way public-notice alerts (prices in §3.4); Tender Bangladesh also sends alerts via web, email, SMS, WhatsApp, Facebook; Bidorix sells e-GP bid assistance | No on-platform bidding, no USSD, no private B2B tenders, no ratings or verification | They own the paid-alert habit. We seed public notices as a hook and monetise private tenders and quotas. **Threat: medium** |
| **Government e-GP** (BPPA) | Mandatory public channel; fees and counts in §3.4 | Not a direct rival for private SME work | Habit-former for sealed e-bidding; later on-ramp opportunity (§25). **Threat: low direct, high as habit-former** |
| **Threadwel / Sopra / Fabric Lagbe / ProQ** | Threadwel: RFQ → quotes → auto comparison → auto PO/PI/bank docs, buyer/seller toggle. Sopra: factory-to-factory subcontracting, 33 factories (~Jan 2026). Fabric Lagbe: textile buy-sell with paid packages. ProQ: construction RFQ platform (Aug 2026) | All smartphone/web only; we also cover non-RMG categories | Deeper RMG paperwork → work-order PDF now, subcontract exchange later. **Threat: medium in apparel** |
| **Informal: Facebook, WhatsApp, LinkedIn, phone** | Free, everywhere | Sealed fair bids, paper trail, reputation, alerts without data | Free and habitual → free bidding plus the vendor-invite loop. **Threat: highest** |
| **IndiaMART** (model reference, not in BD) | Lead-quota subscriptions + paid TrustSEAL badge | n/a | Lesson adopted: charge for quota and trust, not per action |
| **Robi bdapps, bulk SMS** (channels, not competitors) | bdapps Alert template ৳30/month or ৳2/SMS, CaaS ৳1–50, 50–90% developer share; Alpha SMS ৳0.31–0.40 non-masked, ৳0.55–0.64 masked | n/a | Used for multi-operator reach (stubbed in demo) |

### 6.2 Verified facts vs our hypotheses

| Type | Items |
|---|---|
| **Verified (cited pages)** | Prices, counts and feature descriptions in §3.4 and §6.1, as of 22 Nov 2026 |
| **Not published / unknown** | iVendorz, Threadwel, Fabric Lagbe pricing and user counts; Applink's revenue share for Kajer Dak (set by agreement); micro-supplier willingness to pay (no BD survey found) |
| **Our strategic hypotheses (not facts)** | That buyers will paste vendor lists; that invites convert to bids; that sellers will pay ~৳30–99/month for quota; that buyers will pay ৳1,500–3,000 for verified reach; that joint bidding is wanted (no BD evidence found); "no BD competitor offers USSD bidding" (true for what the research found, not exhaustive) |

### 6.3 Unique selling points and positioning

1. Button-phone USSD bidding with OTP-signed sealed bids.
2. Buyer-brought supply (invite loop) plus seller-brought demand (bring-your-client waiver).
3. Joint bids for micro-units.
4. Honest trust levels and an honest reach caveat: Applink SMS reaches only Banglalink (19.9%); the website works for everyone, and the alert layer adds bdapps and bulk SMS after the hackathon.

### 6.4 Levers adopted from the competitive analysis

The analysis scored 10 levers (impact × feasibility). The top three (all 20) were folded into v2 at the owner's request (t10u):

| Lever | How it appears in the product | Scope |
|---|---|---|
| Multi-operator reach stack | Pluggable alert-channel layer; Applink live, bdapps and bulk SMS stubbed | [MVP design], live [Later] |
| Buyer-invites-vendors + bring-your-client waiver | F5, F6 | [MVP] |
| Re-pricing: free bidding, quota tiers, Verified+, buyer reach | F15–F18; per-bid fee dropped | [MVP], prices pilot |
| Buyer-side paid publishing (16) | Verified-reach package, free for anchors | [MVP] display, payment [Later] |
| e-GP on-ramp (16) | Alerts + registration help service | [Later] |
| RMG subcontract exchange + BKMEA (15) | Roadmap | [Later] |
| Buyer workflow SaaS (12) | Comparative statement + work order now; SaaS later | [MVP] partial / [Later] |
| Working-capital referrals (8) | Roadmap | [Later] |
| Joint bidding (9) | Flag + partner OTP | [MVP-lite] |
| Price-benchmark data (6) | Store structured bid prices from day one; index later | [Later] |

---
# PART II: PRODUCT REQUIREMENTS AND FUNCTIONALITY

## 7. User Roles and Permissions

### 7.1 Account model

- **One business account can both post tenders and bid.** A printer can sell signage *and* buy fabric. **PLANNED [MVP]** (from v1, kept in v2; mirrors Threadwel's buyer/seller toggle).
- A **Business** is identified primarily by its **phone number**; **one account per phone number**. **PLANNED.**
- A **User** is a person acting for a Business (phone, role). Multi-user businesses are in the data model; team roles and approvals are **[Later]** (buyer SaaS). What the `role` values are is **UNDECIDED** (§27).
- **Accounts created over USSD start in seller mode**; posting is switched on from the website. **PLANNED [MVP].**
- **Posting requires an OTP-confirmed or Verified business.** **PLANNED** (security table).

### 7.2 Roles

#### Seller (small supplier)
- **Who:** tailoring units, printers, sign makers, packaging shops. Hero: Rafiq.
- **Can:** join by USSD or web (including join-from-invite); follow category × district combinations; receive alerts and invites; browse open tenders; bid (sealed, revisable until deadline); mark a joint bid and list partners; view My bids and My plan; upgrade to Pro/Pro+ (airtime) and stop the plan; build a web profile and upload a trade licence; request Verified or buy Verified+; share a referral link/code to bring a buyer; confirm completion by OTP and rate the buyer.
- **Restrictions:** cannot see other bids, ever, before the deadline (and the buyer's comparison view is buyer-only; what sellers see after unsealing is **UNDECIDED**, §27). One active bid per seller per tender. Cannot bid on public seeded notices. Free tier receives at most 2 matched-tender alerts a week. Cannot complete a CaaS payment inside a USSD session.

#### Buyer
- **Who:** schools, NGOs, clinics, event companies, RMG factories, real estate developers. Persona: Nasrin.
- **Can:** post and manage tenders; invite existing vendors by phone; add a featured boost (CaaS) or verified-reach (shown, free for anchors); after the deadline compare unlocked bids (price or Best overall); download the comparative statement; award with OTP; download the work order; confirm completion and rate the seller; see the invite funnel (invited, joined, bid).
- **Restrictions:** cannot see any bid before the deadline; cannot see seller phone numbers until award; invites capped per tender and per day and only after passing OTP; posting needs OTP-confirmed or Verified status; **buyers do not bid over USSD** (the buyer channel is web). Tenders are moderated.

#### Joint-bid partner (MVP-lite)
- **Who:** 2–5 micro-units pooling capacity with a lead bidder.
- **Can:** receive a partner-confirmation SMS and confirm by OTP.
- **Restrictions:** no revenue splitting, quantity-share workflow or partner ratings in the MVP. A bid counts as joint only after every partner confirms.

#### Admin (Kajer Dak team)
- **Can (Django Admin):** verification queue (Verified and Verified+, with a link to the official e-Trade License lookup); tender moderation and public-notice seeding; user suspension; fraud flags; Applink event log; alert-routing log (channel, live or stub, status, cost); plans and charges view; basic stats (alerts sent, invites converted, bids per tender); demo clock fast-forward (demo only, F22).
- **Restrictions:** separate admin roles; every admin action is audit-logged. Admin cannot view sealed bids before the deadline: **RECOMMENDED** (the masterplan says "nobody" sees bids early and logs every view; whether that explicitly includes database-level admin is **UNDECIDED**, §27).

#### Guest / unauthenticated visitor
- Not defined in either source. **UNDECIDED** whether public tender cards are visible without login (relevant to SEO and the Tendaak naming rationale). §27.

### 7.3 Permission matrix

| Action | Seller | Buyer | Joint partner | Admin | Notes |
|---|---|---|---|---|---|
| Sign up with phone + OTP | ✅ USSD/web | ✅ web | via OTP confirm only | n/a | One account per phone |
| Post tender | after posting enabled on web | ✅ (OTP-confirmed or Verified) | ❌ | moderate, seed public | Same business can be both |
| Invite vendors | ❌ | ✅ after OTP; capped | ❌ | view logs | Fixed template, STOP opt-out |
| Follow category × district | ✅ | n/a | n/a | n/a | |
| Receive matched alerts | ✅ within tier quota | n/a | n/a | n/a | Pro/Pro+ 30 min earlier |
| View open tender summary | ✅ | own tenders | ✅ partner tender ref | ✅ | |
| Place / revise bid | ✅ before deadline | ❌ on own tender (RECOMMENDED rule, §27) | ❌ | ❌ | OTP-signed, versioned |
| See bids before deadline | ❌ | ❌ | ❌ | ❌ (RECOMMENDED) | Sealed |
| See bids after deadline | own bid status | ✅ full comparison | ❌ | ✅ | |
| Download comparative statement | ❌ | ✅ | ❌ | ✅ | |
| Award | ❌ | ✅ with OTP | ❌ | ❌ | |
| See counterparty phone | after award | after award | n/a | ✅ | Seller numbers hidden until award |
| Confirm completion + rate | ✅ OTP | ✅ OTP | ❌ | ❌ | Two-way |
| Upgrade / stop plan | ✅ USSD, web, SMS stop | n/a | n/a | view | Subscription |
| Buy Verified+ | ✅ web (CaaS) | n/a | n/a | review | Not inside USSD |
| Boost tender | n/a | ✅ (CaaS) | n/a | view | |
| Verified-reach | n/a | ✅ (free for anchors; payment later) | n/a | manage anchor status | |
| Verification review, suspension, fraud flags | ❌ | ❌ | ❌ | ✅ | Audit-logged |

### 7.4 Channel matrix

| Channel | Seller | Buyer | Partner | Admin |
|---|---|---|---|---|
| SMS (Bangla script, 70 UCS-2 chars/part) | alerts, invites, award/not-selected, reminders, plan results | none required (vendors and bidders receive SMS on the buyer's actions) | confirmation request | n/a |
| USSD (ASCII) | join, browse, bid, joint flag, my bids, my plan | ❌ | ❌ (confirms via OTP; USSD path for partners not specified) | ❌ |
| Web (Bangla-first, English second) | optional: feed, detail, bid with note/attachments, profile, plans, referral link, completion | primary: dashboard, post form, comparison, award, completion | ❌ | Django Admin |
| OTP (Applink) | sign-up, bid, completion | award, completion, posting where required | partner confirmation | n/a |

---

## 8. Core Features and Functional Requirements

Each feature lists purpose, problem, interaction, behaviour, inputs/outputs, validation, notifications, dependencies, edge cases and status. FR/BR IDs refer to §10.

### F1. Business accounts and OTP sign-up

1. **Purpose:** establish a phone-based business identity that can both buy and sell.
2. **Problem solved:** fake accounts; users without email; button-phone users.
3. **Interaction:** USSD join (F3) or web sign-up (phone → OTP → business details).
4. **Behaviour:**
   1. User enters phone (web) or dials USSD (phone known from the session's `sourceAddress`).
   2. System sends an OTP; user enters it.
   3. On success, a Business and User are created (or matched if the phone exists: one account per phone).
   4. USSD-origin accounts start in seller mode. Web sign-ups choose modes; posting can be switched on later from the web.
   5. The system issues **its own session** after OTP; it does not re-run OTP to log the user in again (Applink guidance: OTP/Subscription/CaaS are transactions, not a login API). **CONFIRMED constraint** (Applink skill).
5. **Inputs:** phone; OTP; business name; category; district. **Outputs:** Business, User, verification level **Basic**, referral code, derived operator (from prefix).
6. **Validation:** Bangladeshi MSISDN format, normalised to `tel:880…` through one helper (**RECOMMENDED**, from the Applink production checklist); one account per phone; OTP attempt cap and per-number/per-IP request rate limit (**CONFIRMED** Applink rule); OTP valid 5 minutes (Applink).
7. **Notifications:** OTP SMS (platform-sent).
8. **Dependencies:** telco OTP (but see §27 Q1 on the Applink OTP API's purpose); alert layer for any welcome SMS (welcome SMS **not specified**).
9. **Edge cases:** expired OTP (`E1851`) → request a new one; invalid OTP (`E1850`) → re-enter against the same reference until the attempt cap; masked `subscriberId` when Applink masking is on (identity vs phone, §27 Q5); non-Banglalink numbers cannot receive Applink OTP (§27 Q2); Limited Production whitelisting (`E1343`) during the demo.
10. **Status:** PLANNED [MVP].

### F2. Verification levels

1. **Purpose:** honest, tiered trust signals.
2. **Problem:** buyers can't judge trust; licences can be faked.
3. **Interaction:** seller uploads trade licence on web profile; requests Verified; optionally buys Verified+.
4. **Behaviour:**
   - **Basic:** phone confirmed by OTP (automatic at sign-up).
   - **Verified:** trade licence uploaded and reviewed manually by the team in the verification queue.
   - **Verified+ (paid):** licence also checked by the reviewer against the official e-Trade License lookup (etradelicense.gov.bd/ULicVerify), **a manual admin step**; plus a phone or field check later. Paid through CaaS in the demo (F16).
   - Badge text states exactly what was checked, e.g. "Trade licence reviewed by our team" (v1 honest wording, still shown in the deck). No claim of government verification beyond what was checked.
5. **Inputs:** licence file; level requested. **Outputs:** Verification record (level requested, file, official-lookup result recorded by reviewer, reviewer, decision, CaaS charge reference for Verified+); Business.current verification level.
6. **Validation:** file type/size limits **RECOMMENDED** (not specified); Verified+ cannot be granted before payment settles via charging notification (BR); level is granted only by a reviewer decision.
7. **Notifications:** decision SMS/web notice **RECOMMENDED** (not specified).
8. **Dependencies:** file storage; admin; CaaS for Verified+.
9. **Edge cases:** payment settles but review rejects (refund policy **UNDECIDED**, §27); review approves but payment pending (stay pending); NCC lookup mentioned only in the competitive analysis (not adopted).
10. **Status:** PLANNED [MVP]. Real KYC (NID, TIN) and automated registry lookup **[Later]**.

### F3. Seller onboarding: USSD quick join, web profile, join-from-invite

1. **Purpose:** get a seller from zero to bidding in about 30 seconds.
2. **Problem:** button-phone users can't use web sign-up.
3. **Interaction (USSD):** dial code → category → district → business name → OTP.
4. **Behaviour:**
   1. Platform sends `mo-init` with a `sessionId`; backend replies fast with the first screen (`mt-cont`).
   2. Each answer (`mo-cont`) is saved to the server-side USSD session (menu step, partial answers, entry context).
   3. On the final step, OTP confirmation; account created in seller mode with the category × district as the first subscription preference.
   4. **Join from an invite:** if the dialling number has a pending Vendor invite, the session's entry context is set (e.g. "came from invite T104"). After joining, the next screen is "T104 is waiting for your bid. 1. Bid now", which opens F9's bid flow. The demo script expects this path to take **4 steps**.
   5. **Web profile (optional):** photos, portfolio, capacity, address, trade licence upload, bid history.
5. **Inputs:** category (from a numbered list), district (numbered list), business name (free text, ASCII on USSD). **Outputs:** Business, SubscriptionPref, linked VendorInvite.joined_business.
6. **Validation:** ASCII-only USSD copy; menus numbered 1–9 with an explicit exit; invalid input reshows the menu with "Invalid option" (Applink guidance); ~160 characters per USSD screen (Applink guidance).
7. **Notifications:** none specified beyond OTP; invite SMS precedes it.
8. **Dependencies:** USSD session store; OTP; tenders (for join-from-invite); category and district reference lists (**UNDECIDED** contents beyond the launch categories and Dhaka/Narayanganj, §27).
9. **Edge cases:** session dropped mid-join → partial answers retained for the ~2-minute store TTL; resume by tender ID; long category/district lists must be paginated (RECOMMENDED); typing a Bangla business name on a keypad is impossible on USSD → ASCII name, editable later on web (RECOMMENDED).
10. **Status:** PLANNED [MVP].

### F4. Tender posting and lifecycle

1. **Purpose:** buyers publish a structured request.
2. **Problem:** scattered, unstructured requests.
3. **Interaction:** single-page web form with a live preview of the SMS alert.
4. **Behaviour:**
   1. Buyer fills title, category, district, quantity, specs or attachments, deadline, delivery window, optional budget range.
   2. The form shows the Bangla SMS preview and a character counter; it must fit **70 UCS-2 characters** in one part.
   3. Buyer optionally adds vendor invites (F5), a featured boost (F17) or verified-reach (F18).
   4. On publish the tender gets a short ID (e.g. **T104**) and moves **Draft → Open**; matching fan-out is queued (F7). Tenders are moderated (pre- or post-publication moderation is **UNDECIDED**, §27).
   5. At the deadline: **Open → Closed** (bids revealed). Award: **Closed → Awarded**. Completion: **Awarded → Completed**. Any non-final state may go to **Cancelled**.
5. **Inputs/outputs:** as above; Tender with `origin` = private (or public notice, F19) and `boosted` flag.
6. **Validation:** deadline in the future; required fields; posting allowed only for OTP-confirmed or Verified businesses; budget range optional.
7. **Notifications:** matched alerts (F7); invites (F5); deadline reminders (F21).
8. **Dependencies:** accounts; alert layer; scheduler for unsealing.
9. **Edge cases:** editing an Open tender after bids exist (**UNDECIDED**); cancelling with bids (notify bidders? **UNDECIDED**); zero bids at deadline (**UNDECIDED** display/next step); short-ID format and uniqueness rules beyond "T104" (**UNDECIDED**).
10. **Status:** PLANNED [MVP].

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Open: publish (fan-out queued)
    Open --> Closed: deadline passes (auto-unseal)
    Closed --> Awarded: buyer awards with OTP
    Awarded --> Completed: both sides confirm by OTP
    Draft --> Cancelled
    Open --> Cancelled
    Closed --> Cancelled
    Completed --> [*]
    Cancelled --> [*]
```

*Explanation:* the tender lifecycle from the masterplan. Bids are visible to the buyer only from **Closed** onward. Which transitions into Cancelled are allowed (and from Awarded) is not specified; the diagram shows the minimum.

### F5. Invite your vendors

1. **Purpose:** buyers bring existing suppliers so every tender starts with supply.
2. **Problem:** cold start; "I already have my vendors" objection.
3. **Interaction:** "Invite your vendors" box on the post form: paste numbers or upload a list; preview of the invite SMS.
4. **Behaviour:**
   1. Buyer enters numbers; system validates and de-duplicates.
   2. Each number gets one fixed, pre-approved Bangla invite SMS with the tender ID and USSD code.
   3. Each invite is routed by operator prefix (F8): Banglalink → Applink (live); others → stub adapters (logged "would send via …").
   4. When the invitee joins, the invite records the joined business; when they bid, "bid placed" is set and the bid gets the **invited** flag.
   5. Buyer dashboard shows the funnel: invited → joined → bid.
   6. Comparison rows show an "Invited by buyer" tag.
5. **Inputs:** phone list. **Outputs:** VendorInvite rows (tender, inviting buyer, invited phone, SMS status, joined business, bid placed).
6. **Validation / abuse rules (PLANNED):** cap per tender and per day (numbers **UNDECIDED**); only OTP-passed buyers can invite; fixed template; STOP opt-out; invites logged per number; invited numbers stored only for that invite.
7. **Notifications:** invite SMS; delivery status in the routing log.
8. **Dependencies:** F4, F8, F3 (join-from-invite), F9.
9. **Edge cases:** invitee already registered (skip join, go to tender); invitee opted out (do not send); non-Banglalink invitee in the demo receives nothing (stub); whether Applink MT SMS can reach a number not subscribed to the app (**needs verification**, §27 Q3); upload file format (**UNDECIDED**).
10. **Status:** PLANNED [MVP]. **Never cut.**

### F6. Bring-your-client waiver

1. **Purpose:** reward sellers who bring buyers.
2. **Problem:** demand-side acquisition.
3. **Interaction:** seller shares a referral link or code from the profile; buyer signs up through it.
4. **Behaviour:** a Referral (referring seller, referred buyer, date) is stored. That seller's bids on that buyer's tenders "don't use up their monthly quota" and are flagged `quota_waived`. Precedent: Upwork's reduced fee on Direct Contracts.
5. **Inputs:** referral code or link. **Outputs:** Referral; Bid.quota_waived.
6. **Validation:** a buyer can have only one referring seller (**RECOMMENDED**); self-referral not allowed (**RECOMMENDED**).
7. **Notifications:** none specified.
8. **Dependencies:** F1, F7 quota engine, F9.
9. **Edge cases / conflict:** the masterplan says bidding is always free and never consumes quota, and quotas are **weekly alert** quotas; the waiver text says bids "don't use up their **monthly** quota". What exactly is waived is therefore **UNDECIDED** (§27 Q8).
10. **Status:** PLANNED [MVP].

### F7. Matching, alerts and quotas

1. **Purpose:** send each open tender to the right sellers.
2. **Problem:** sellers never hear about work.
3. **Interaction:** sellers pick category × district combinations (web "Alerts and plan" screen; USSD join sets the first one).
4. **Behaviour:**
   1. On Open, find sellers whose subscription preferences match the tender's category × district.
   2. Apply tier rules: **Free** = up to **2 matched-tender alerts a week**; **Pro/Pro+** = larger guaranteed weekly quota and alerts **30 minutes earlier**; **Pro+** also neighbouring districts and priority listing.
   3. Throttle sends; queue fan-out in the background (cron/management command first, Celery later).
   4. Each alert is a short Bangla SMS: tender ID + USSD code (deck sample: "নতুন টেন্ডার #T104: ৫০০০ শার্ট, ঢাকা, শেষ তারিখ ২৮ নভেম্বর। বিড: *XXX#", exactly 70/70 characters; `*XXX#` is a placeholder code).
   5. Weekly quota resets on a schedule (quota reset job).
5. **Inputs:** tender; preferences; plans. **Outputs:** Message rows; quota usage.
6. **Validation:** never exceed quota; never alert opted-out numbers.
7. **Notifications:** the alert itself.
8. **Dependencies:** F8 alert layer; F15 plans; scheduler.
9. **Edge cases:** Pro/Pro+ quota numbers are **UNDECIDED**; what happens to matches beyond quota (dropped vs digest) **UNDECIDED**; boosted tenders reach neighbouring districts (F17); verified-reach alerts every Verified seller in the category within 24 hours (F18) and how that interacts with quotas is **UNDECIDED**; week boundary and reset time **UNDECIDED** (RECOMMENDED: Asia/Dhaka week).
10. **Status:** PLANNED [MVP].

### F8. Pluggable alert-channel layer

1. **Purpose:** one internal "send message" service with interchangeable adapters.
2. **Problem:** Applink SMS reaches only Banglalink (19.9%).
3. **Interaction:** none for users; admin sees the routing log.
4. **Behaviour:**
   1. Every outbound message goes through one routing step.
   2. The route is chosen by the recipient's operator prefix: **Banglalink → Applink SMS (live)**; **Robi and Airtel → Robi bdapps adapter (stub)**; **Grameenphone, Teletalk and any failure → bulk-SMS adapter (stub)**; WhatsApp adapter **[Later]**.
   3. Stubs record "would send via …" in the routing log and send nothing; they must never fail silently or send.
   4. Each Message stores recipient, template, text, channel used, live/stub, delivery status, cost.
5. **Inputs:** recipient, template, variables. **Outputs:** Message; ApplinkEvent for live sends.
6. **Validation:** SMS length (one part target); template-only invites.
7. **Notifications:** n/a.
8. **Dependencies:** telco client; AlertChannel and AlertRoute configuration.
9. **Edge cases:** number portability makes prefix routing imperfect (**RECOMMENDED** note; not discussed); switching a stub to live must be a configuration change, not a rewrite (**PLANNED** design goal).
10. **Status:** PLANNED [MVP, partly stubbed].

```mermaid
flowchart TD
    A["Feature code: send(template, recipient)"] --> B["Alert-channel layer"]
    B --> C{"Operator prefix"}
    C -->|Banglalink| D["Applink SMS adapter - LIVE"]
    C -->|Robi / Airtel| E["Robi bdapps adapter - STUB"]
    C -->|Grameenphone / Teletalk| F["Bulk-SMS adapter - STUB"]
    D -->|failure| F
    E --> G["Routing log: would send via bdapps"]
    F --> H["Routing log: would send via bulk SMS"]
    D --> I["Message + Applink event log"]
```

*Explanation:* feature code never calls a provider directly. The router picks an adapter from the AlertRoute table; in the demo only the Applink adapter actually sends. "Failure → bulk SMS" follows the masterplan's "anything that fails goes to bulk SMS".

### F9. Bidding (sealed, OTP-signed)

1. **Purpose:** collect fair, non-repudiable offers.
2. **Problem:** late edits, peeking, deniable bids.
3. **Interaction:** USSD (tender ID → summary → price → delivery days → quantity → joint? → confirm → OTP) or web (same fields plus note and attachments).
4. **Behaviour:**
   1. Seller opens a tender by ID (USSD "Bid by tender ID") or from the feed (web).
   2. USSD summary example: "T104: 5,000 shirts, Dhaka, deadline 28 Nov. 1. Bid 0. Back" (ASCII).
   3. Enter price, delivery days, quantity; USSD asks "Joint bid? 1. No 2. Yes"; confirm screen "Confirm ৳X, Y days? 1. Yes 2. Edit" (the ৳ sign is not ASCII: on USSD write "Tk", §27 Q6).
   4. Sign with OTP. The bid is stored **sealed** with timestamp and OTP signature reference.
   5. Screen/SMS confirms "Sealed until <deadline>" (demo shows "Sealed until 4:00 PM").
   6. A seller may revise before the deadline; every revision is a new version, re-signed (RECOMMENDED: each revision OTP-signed, consistent with "every bid is OTP-signed").
5. **Inputs:** tender ID, price, delivery days, quantity, joint flag + partner phones, note/attachments (web). **Outputs:** Bid (+ version history), invited flag, quota-waived flag.
6. **Validation:** tender is Open and private (not public-notice); before deadline; one active bid per seller per tender; numeric fields positive; quantity ≤ tender quantity (RECOMMENDED); money stored as integer poisha or Decimal, never float (CONFIRMED convention).
7. **Notifications:** OTP; confirmation screen; SMS confirmation **RECOMMENDED** (deck shows "বিড সিল করা হয়েছে T104, খুলবে ২৮ নভেম্বর" = "Bid sealed, opens 28 Nov").
8. **Dependencies:** F3, F4, OTP, USSD session store.
9. **Edge cases:** USSD session times out mid-bid → resume by tender ID; OTP arrives after session ended → OTP entry must happen in a new session or on web (design detail **UNDECIDED**, §27 Q1/Q7); price unit per piece vs total (**UNDECIDED**, §27 Q6); bid after deadline rejected.
10. **Status:** PLANNED [MVP]. **Never cut** (sealed bid).

### F10. Joint bid (MVP-lite)

1. **Purpose:** let 2–5 micro-units win jobs too big for one.
2. **Interaction:** web joint-bid section or USSD yes/no; lead lists partner units by phone.
3. **Behaviour:** partners get an SMS asking them to confirm by OTP; only after every partner confirms does the bid count as joint; comparison shows e.g. "Joint bid: 3 units, lead: Rafiq Tailors".
4. **Inputs:** partner phones; optional share of quantity (field exists, workflow does not). **Outputs:** JointBid, JointBidPartner (OTP confirmation status).
5. **Validation:** 2–5 units total; partners distinct from lead.
6. **Edge cases:** a partner never confirms before deadline → bid stays a normal (non-joint) bid (**RECOMMENDED** interpretation of "before the bid counts as joint"); partner not registered (**UNDECIDED** whether they must join).
7. **Status:** PLANNED [MVP-lite]. **First item in the cut order.** No revenue splitting or partner workflow.

### F11. Unsealing, comparison and scoring

1. **Purpose:** fair, explainable choice.
2. **Behaviour:**
   1. At the deadline bids unlock automatically (scheduled job); a snapshot of all bids at opening is stored.
   2. Default sort: **price, lowest first**.
   3. One tap switches to **"Best overall"**: weighted score where **price weighs most**, then delivery time, rating, verification level and completed jobs. The reason is shown in plain words (v1 example: "Best overall: lowest price band, 12-day delivery, 4.8 ★, Verified").
   4. Rows show price, delivery, quantity, verification level, rating, invited and joint tags, weighted score, reason.
3. **Validation:** exact weights and normalisation are **UNDECIDED** (§27 Q9); "new seller" with no rating must be handled (deck shows "new seller").
4. **Dependencies:** F9, F14 (ratings), F2.
5. **Status:** PLANNED [MVP]. **Never cut.**

### F12. Comparative statement PDF

- **Purpose:** the document a school board, NGO or factory committee asks for.
- **Behaviour:** one click produces a printable PDF listing every bid with price, delivery, quantity, verification level, rating, joint and invited flags, sealed-at and opened-at timestamps and OTP signature references; generated from the **opening snapshot**.
- **Outputs:** ComparativeStatement (tender, generated-at, snapshot, PDF file).
- **Edge cases:** language of the PDF (Bangla, English or both) **UNDECIDED**; Bangla font embedding needed if Bangla (RECOMMENDED).
- **Status:** PLANNED [MVP]. Styling is the **last item in the cut order** (the statement itself is not cut).

### F13. Award and work-order PDF

- **Behaviour:**
  1. Buyer chooses a winner and confirms with OTP.
  2. Platform generates a work order: tender, winner, price, quantity, delivery date, both parties' details, award reference number.
  3. Winner receives an award SMS with the reference; other bidders receive a polite "not selected" SMS.
  4. Seller phone numbers become visible to the buyer at award (and vice versa).
  5. Award confirmation screen shows the PDF preview/download and SMS status for winner and non-winners.
- **Outputs:** Award, WorkOrder.
- **Edge cases:** winner declines (**UNDECIDED**); award to a joint bid (work order lists lead; partners **UNDECIDED**); deck award SMS includes a confirmation code ("নিশ্চিত করতে কোড: ৫৮২১"), whether the winner must accept by code is **UNDECIDED**.
- **Status:** PLANNED [MVP]. **Never cut.**

### F14. Completion and ratings

- **Behaviour:** after delivery both sides confirm completion by OTP, then rate each other (stars + comment). Ratings and completed-job counts feed reputation and the weighted score. Completed awards keep a signed record (award, completion, both OTP confirmations): base for later subcontract documentation and finance referrals.
- **Edge cases:** one side never confirms (**UNDECIDED** timeout); disputes (no platform money; no dispute flow defined).
- **Status:** PLANNED [MVP].

### F15. Seller plans: Free, Pro, Pro+ (Applink Subscription)

- **Behaviour:**
  1. USSD "My plan" or web plan screen shows current tier, alerts left this week, pilot prices labelled "to be validated"; bidding stays free.
  2. Upgrade → explicit consent with amount and frequency stored with timestamp → Applink Subscription register.
  3. Plan status changes **only** on Applink's confirmation (subscription notification); pending until then.
  4. Stop plan by USSD or SMS (Subscription unregister; STOP/UNSUB/OFF MO words must be honoured).
  5. If Subscription is not approved in time, the same screens run against sandbox/mock labelled "sandbox".
- **Pilot prices:** Free ৳0 (2 alerts/week); Pro ~৳30/month equivalent; Pro+ ~৳99/month equivalent. Applink subscription frequency can be daily, weekly, monthly or yearly.
- **Edge cases:** `TEMPORARY_BLOCKED` when recurring charge fails → downgrade behaviour **UNDECIDED**; how two paid tiers map onto Applink Subscription (which has no plan/amount parameter on register; amount and frequency are set at provisioning) is **UNDECIDED** (§27 Q4).
- **Status:** PLANNED [MVP] (billing live only if Applink approves in time). Pro+ is **third in the cut order** (keep Free and Pro).

### F16. Verified+ badge (Applink CaaS)

- **Behaviour:** on the web profile, "Get Verified+" → consent (amount) → persist unique `externalTrxId` → `POST /caas/direct/debit` → **`P1003` (Partial: OTP sent, nobody charged)** → user enters OTP → `POST /caas/otp/verify` with the `requestCorrelator` → **charging notification** settles → Verification proceeds/completes. Never flip to paid on `P1003`.
- **Pilot price:** ~৳49–৳199 one-off, depending on the CaaS ceiling Applink allows (ceiling **unverified**).
- **Status:** PLANNED [MVP]; live only if approved, else sandbox/mock.

### F17. Featured boost (Applink CaaS)

- **Behaviour:** buyer boosts a tender: it also alerts sellers in neighbouring districts and is pinned in the feed. Small CaaS one-off charge, same two-step flow as F16. Boost record: tender, type featured, price, status, CaaS charge reference.
- **Edge cases:** neighbouring-district map **UNDECIDED**; boosts apply only after charge settles (RECOMMENDED, consistent with charging rules); CaaS charges a **Banglalink** mobile account, so a non-Banglalink buyer cannot pay this way (§27 Q2).
- **Status:** PLANNED [MVP]. **Second in the cut order.** Price "a small one-off charge per tender" (amount **UNDECIDED**).

### F18. Verified-reach package

- **Behaviour:** alert every Verified seller in a category within 24 hours. Shown with its pilot price (৳1,500–৳3,000 per tender after 3 free tenders); free for the first anchor buyers (3 free tenders). Payment by invoice or bKash **[Later]**; not live in demo.
- **Outputs:** Boost with type verified-reach and "free anchor" marker.
- **Status:** PLANNED [MVP] price display + free-tier logic; payment [Later]. Who counts as an anchor buyer (an admin flag) is **RECOMMENDED** (competitive analysis says "first ~20 anchor buyers").

### F19. Public tender seeding

- **Behaviour:** admin seeds ~20–40 curated public notices (reducible to 10 if short of time) in the launch categories. Each carries "Public notice, source: …", a link to the original, and **no on-platform bidding**. They make the feed and alerts real on day one. Feed separates private and public-notice cards.
- **Status:** PLANNED [MVP]. Whether public notices trigger SMS alerts and consume quota is **UNDECIDED** (masterplan says they make "the feed and alerts real", §27).

### F20. Admin (Django Admin)

Verification queue (Verified and Verified+, with link to official lookup), tender moderation and public-notice seeding, user suspension, fraud flags, Applink event log, alert-routing log (channel, live/stub, status, cost), plans and charges view, basic stats (alerts sent, invites converted, bids per tender), audit log of admin actions. **PLANNED [MVP].**

### F21. Notifications catalogue

| Trigger | Recipient | Channel | Content | Timing | On interaction | On failure |
|---|---|---|---|---|---|---|
| Tender opens and matches | Matching sellers within quota | SMS via alert layer | Tender ID, short summary, USSD code (Bangla, 1 part) | Queued at publish; Pro/Pro+ 30 min before Free | Seller dials USSD / opens web | Logged with delivery status; stub channels log "would send" |
| Buyer invites vendor | Invited phone | SMS | Fixed invite template with tender ID + USSD code | Queued at publish/invite | Dialling joins and opens tender | Logged per number; STOP honoured |
| Joint-bid partner listed | Partner phone | SMS + OTP | Confirmation request | Immediately after lead's bid | Partner confirms by OTP | Bid stays non-joint until all confirm |
| Bid sealed | Bidder | USSD final screen (+ SMS RECOMMENDED) | "Sealed until …" | Immediate | n/a | n/a |
| Deadline reminder | **UNDECIDED** (likely followers/bidders) | SMS | **UNDECIDED** | **UNDECIDED** | n/a | Logged |
| Award | Winner | SMS | Award + reference | On award | Winner may see work order on web | Logged |
| Not selected | Other bidders | SMS | Polite not-selected | On award | n/a | Logged |
| Plan / charge result (USSD-started) | Seller | SMS | Result of async charge/subscription | After charging/subscription notification | n/a | Logged; pending not treated as paid |
| OTPs | Actor | SMS (platform) | Code | Immediate | Entered in USSD/web | Re-request after expiry |

Messages for opt-outs, verification decisions and tender cancellations are not specified (**UNDECIDED/RECOMMENDED**, §27).

### F22. Demo-only tooling

- **Demo clock fast-forward:** the admin advances the demo clock past a deadline (and to completion) during the live demo. **PLANNED** (demo script). Must be clearly demo-only and disabled in production (**RECOMMENDED**).
- **Seeded demo data:** demo sellers and buyers labelled as demo data. **PLANNED.**
- **Stubs and sandbox labels** visible in UI and admin. **PLANNED.**

---

## 9. User Journeys and Application Workflows

### J1. Buyer posts a tender and invites vendors

- **Start:** Nasrin logs in on the web dashboard.
- **Steps:** Post a tender → fill fields → SMS preview fits 70 chars → paste 3 vendor numbers → preview invite → optional boost/verified-reach → Publish.
- **System:** assigns T104, status Open; queues matched alerts (Pro/Pro+ first) and invites; router sends Banglalink via Applink (live) and logs others as stubs.
- **Next state:** dashboard with T104 Open, bid count hidden as sealed, invite funnel.
- **Errors:** SMS preview too long → must shorten; invite cap reached → extra numbers rejected; unverified buyer → blocked from posting until OTP/Verified.

```mermaid
sequenceDiagram
    actor Buyer as Buyer (web)
    participant Web as React web
    participant API as Django API
    participant Q as Cron / queue
    participant Router as Alert layer
    participant AL as Applink SMS
    Buyer->>Web: Fill tender + vendor numbers
    Web->>API: Create tender (draft) + preview
    API-->>Web: SMS preview, length check
    Buyer->>Web: Publish
    Web->>API: Publish
    API->>API: Status Open, short ID T104, store invites
    API->>Q: Enqueue fan-out (alerts + invites)
    API-->>Web: Published
    Q->>Router: send(alert/invite, recipient)
    Router->>AL: Banglalink numbers (live)
    Router->>Router: Others: log "would send via ..."
    AL-->>API: Delivery report callback (if requested)
```

*Explanation:* the browser only talks to the Django API; fan-out happens in the background so the publish request returns quickly.

### J2. Seller joins and bids by USSD (including join-from-invite)

```mermaid
flowchart TD
    A["Invite or alert SMS with T104 and USSD code"] --> B["Dial USSD code (mo-init)"]
    B --> C{"Known number?"}
    C -->|No, invited| D["Join: category, district, business name"]
    C -->|No, not invited| M["Main menu: 5. Join"] --> D
    C -->|Yes| E["Main menu: 1 Open tenders, 2 Bid by ID, 3 My bids, 4 My plan, 5 Profile"]
    D --> F["OTP confirm"]
    F --> G{"Invited?"}
    G -->|Yes| H["T104 is waiting for your bid. 1. Bid now"]
    G -->|No| E
    E -->|2| I["Enter tender ID"]
    H --> J["Tender summary: 1 Bid 0 Back"]
    I --> J
    J --> K["Price, delivery days, quantity, joint?"]
    K --> L["Confirm Tk X, Y days? 1 Yes 2 Edit"]
    L --> N["OTP sign"]
    N --> O["Sealed until deadline (mt-fin)"]
```

*Explanation:* the USSD tree is shallow. Every answer is saved server-side by `sessionId` so a dropped session can resume by tender ID. How OTP entry fits a USSD session that times out in seconds is an open design point (§27 Q7).

- **Errors:** invalid option → "Invalid option" + menu; tender closed or public → message and back; session timeout → resume; OTP invalid/expired → re-enter or request again.

### J3. Seller bids on the web

Feed → tender detail (specs, attachments, buyer badge and rating, joint-bid section) → bid form (price, delivery days, quantity, note, attachments) → OTP → "Sealed until …". Revise from My bids before deadline.

### J4. Unseal, compare, award

```mermaid
sequenceDiagram
    participant Cron as Scheduler
    participant API as Django API
    actor Buyer
    participant PDF as PDF generator
    participant Router as Alert layer
    Cron->>API: Deadline reached for T104
    API->>API: Status Closed, snapshot bids
    Buyer->>API: Open comparison (price sort)
    Buyer->>API: Toggle Best overall
    Buyer->>API: Download comparative statement
    API->>PDF: Render from snapshot
    PDF-->>Buyer: PDF
    Buyer->>API: Award bid (OTP)
    API->>PDF: Render work order
    API->>Router: Award SMS to winner, not-selected to others
    API-->>Buyer: Award confirmation + SMS status
```

*Explanation:* unsealing is time-driven, not user-driven; documents are generated server-side; notifications go through the alert layer.

### J5. Completion and rating

Both parties confirm delivery by OTP (web "Completion" screen; seller USSD path not specified) → rate each other → profile shows completed jobs and stars (demo: "1 completed job and 5★").

### J6. Plan upgrade and charging with consent

```mermaid
sequenceDiagram
    actor Seller
    participant USSD as USSD session
    participant API as Django API
    participant AL as Applink
    Seller->>USSD: My plan, 1. Upgrade to Pro
    USSD->>API: mo-cont
    API->>API: Store consent (amount, frequency, timestamp, sessionId)
    API-->>USSD: mt-fin "Processing, we will SMS you"
    API->>AL: Subscription register (async)
    AL-->>API: Subscription notification (status)
    API->>API: Update SellerSubscription only on notification
    API->>Seller: SMS result
    Note over API,AL: CaaS (Verified+, boost) on web: persist externalTrxId, then /caas/direct/debit -> P1003 (OTP sent, not paid) -> /caas/otp/verify -> charging notification settles
```

*Explanation:* nothing is "paid" until Applink's notification arrives. CaaS is never completed inside a USSD session.

### J7. Verification

Seller uploads licence → requests Verified (or buys Verified+) → admin queue → reviewer checks (and for Verified+ opens the official lookup manually and records the result) → decision → badge updates with exact wording.

### J8. Joint-bid partner confirmation

Lead marks joint, lists partners → partners receive SMS → confirm by OTP → comparison shows joint tag once all confirmed.

### J9. Admin seeding and moderation

Admin creates public-notice tenders with source name and link (no bidding) → moderates private tenders → reviews fraud flags → watches routing and Applink event logs.

---

## 10. Product Requirements Document (Consolidated PRD)

### 10.1 Goals and non-goals

**Goals:** see §2.2–2.3.

**Non-goals (not in the demo; several are on the roadmap):**
- Contract money on the platform (no escrow or in-platform payment by default).
- A per-bid fee (**DEPRECATED** in v2: it taxed liquidity).
- Live multi-operator SMS in the demo (bdapps and bulk SMS stubbed).
- Taking payment for verified-reach in the demo.
- Automated registry KYC or e-Trade License API (Verified+ lookup is manual).
- Full joint-bid commercial workflow.
- e-GP services, WhatsApp, bKash billing, buyer team SaaS, price index, IVR, native Android app.
- Bangla *script* on USSD.

### 10.2 Functional requirements

Original PRD IDs FR-1…FR-20 are kept as FR-001…FR-020; FR-021+ are additions traced to the masterplan.

| ID | Requirement | Status |
|---|---|---|
| FR-001 | A business is identified primarily by phone. Sign-up and sensitive actions (bid, award, completion, joint-bid partner confirmation, posting where required) are OTP-signed. One account per phone number | PLANNED |
| FR-002 | One business can post and bid. USSD-origin accounts start in seller mode; posting is enabled on the web | PLANNED |
| FR-003 | Verification levels Basic, Verified, Verified+ with badge text stating exactly what was checked. Verified = manual licence review. Verified+ adds a manual official-lookup result and is paid by CaaS in the demo | PLANNED |
| FR-004 | Sellers can join over USSD or web, and can join-from-invite into a specific tender's bid flow | PLANNED |
| FR-005 | Buyers post tenders with title, category, district, quantity, specs/attachments, deadline, delivery window, optional budget range; short ID; lifecycle Draft → Open → Closed → Awarded → Completed (or Cancelled) | PLANNED |
| FR-006 | Buyers invite vendors by phone; invites are templated, capped, logged, opt-out capable, and tagged in comparison once a bid is placed | PLANNED |
| FR-007 | A seller referral creates a waiver so that seller's bids on that buyer's tenders do not consume quota (scope of "quota" open, §27 Q8) | PLANNED |
| FR-008 | Matching alerts go to sellers following the tender's category × district, are throttled, respect weekly quotas, and (Pro/Pro+) go out 30 minutes earlier. Bidding does not consume quota and is always free | PLANNED |
| FR-009 | All outbound messages pass through one alert-channel layer routed by operator prefix. Applink SMS live for Banglalink; bdapps and bulk SMS stubbed and must log "would send via …" | PLANNED |
| FR-010 | USSD and web bids capture price, delivery days, quantity (web also note and attachments). Sealed until deadline, OTP-signed, timestamped, revisable before close, versioned | PLANNED |
| FR-011 | A bid may be marked joint, partners listed by phone and confirmed by OTP before it counts as joint. No share-splitting | PLANNED |
| FR-012 | At deadline, bids unseal automatically. Default sort lowest price; "Best overall" toggle applies the weighted score (price first, then delivery time, rating, verification level, completed jobs) with a plain-words reason | PLANNED |
| FR-013 | Buyer can generate a comparative-statement PDF from the opening snapshot, award with OTP, and generate a work-order PDF. Winner and non-winners notified by SMS | PLANNED |
| FR-014 | Both parties confirm completion by OTP and rate each other. Ratings and completed-job counts feed the weighted score and seller profile | PLANNED |
| FR-015 | Seller plans Free, Pro, Pro+ with the quota and early-alert rules; plan screens show pilot prices; unsubscribe on USSD and SMS | PLANNED |
| FR-016 | Featured boost is a CaaS one-off. Verified-reach shows its pilot price and honours 3 free tenders for anchor buyers; payment collection later | PLANNED |
| FR-017 | Public seeded tenders are labelled with source, link to original, and cannot be bid on. ~20–40 in the demo (reducible to 10) | PLANNED |
| FR-018 | Admin can review verification, moderate tenders, seed public notices, suspend users, flag fraud, inspect Applink events, alert routing (channel, live/stub, status, cost) and charges | PLANNED |
| FR-019 | Seller numbers hidden from buyers until award. Invited numbers stored only for that invite | PLANNED |
| FR-020 | UI Bangla-first, English second (Django and React i18n) on web and SMS. USSD screens plain ASCII (encoding `440`). Amounts in ৳ as integer poisha or Decimal, never float. Times stored UTC, shown Asia/Dhaka. Stubbed channels and pilot prices labelled in UI and admin | PLANNED (conventions CONFIRMED in AGENTS.md) |
| FR-021 | Buyer dashboard shows tenders by status, bid counts, deadlines and the invite funnel (invited, joined, bid) | PLANNED |
| FR-022 | Post form shows a live preview of the alert SMS and the invite SMS | PLANNED |
| FR-023 | Feed separates private tender cards from public-notice cards | PLANNED |
| FR-024 | Seller profile shows photos, portfolio, trade licence, verification level, "Get Verified+", rating, completed jobs, referral link | PLANNED |
| FR-025 | One active bid per seller per tender; rate limits on bidding | PLANNED |
| FR-026 | Completed awards keep a signed record (award, completion, both OTP confirmations) | PLANNED |
| FR-027 | Audit log of every bid view and edit, and of admin actions | PLANNED |
| FR-028 | Demo clock can be fast-forwarded by admin for the live demo; disabled outside demo mode | PLANNED (demo); disable rule RECOMMENDED |
| FR-029 | Structured bid prices are stored from day one for a later price index | PLANNED |
| FR-030 | USSD sessions resume by tender ID after a drop | PLANNED |

### 10.3 Non-functional requirements

| ID | Requirement | Status |
|---|---|---|
| NFR-001 | **Static, provisioned egress IP** (VPS in Dhaka, Singapore or Mumbai). Unprovisioned IP → `E1303`. Not Vercel/serverless. Browser never calls Applink | CONFIRMED |
| NFR-002 | **USSD state on the server** (PostgreSQL, then Redis) keyed by the platform `sessionId`; never in process memory; never an invented ID for platform sessions. Store menu step, partial answers, expiry, entry context. **Live session times out in seconds**; store TTL ~2 minutes | CONFIRMED |
| NFR-003 | **Fast callback acks:** validate, persist, return `S1000` immediately; slow work in queue/cron. Applink often returns HTTP 200 for app-level failures: branch on body `statusCode` | CONFIRMED |
| NFR-004 | **Dedupe by platform IDs:** SMS/USSD `requestId`, CaaS `externalTrxId` with unique constraints; persist `externalTrxId` before the CaaS call | CONFIRMED |
| NFR-005 | **Bangla SMS = 70 UCS-2 characters per part** (GSM-7 = 160). One part per alert; short tender IDs; fixed invite template; fallback: Bangla in English letters | CONFIRMED |
| NFR-006 | **Stored consent** (amount, frequency, timestamp; who, channel, wording) before any subscribe or charge | CONFIRMED |
| NFR-007 | **`P1003` is Partial, not paid.** Charging notification is the source of truth. Never retry with a new `externalTrxId` or re-run OTP generation | CONFIRMED |
| NFR-008 | Banglalink-only live SMS reach is a stated constraint; web works for everyone; alert layer is the path to other operators | CONFIRMED |
| NFR-009 | Credentials (`APPLINK_APP_ID`/`applicationId`, `APPLINK_PASSWORD`) only from env via one settings module; never in code, logs, frontend or git. `subscriberId`/MSISDN opaque, masked in logs, sent back exactly as received. Callbacks only from Applink IPs with app ID/password validation | CONFIRMED |
| NFR-010 | HTTPS; hashed secrets; minimal personal data. USSD flows fit a seconds-long session, with saved partial answers and resume | CONFIRMED |
| NFR-011 | Tests: pytest + pytest-django against the Applink mock server or fixtures, never live Applink; Playwright E2E for the demo path | CONFIRMED (AGENTS.md) |
| NFR-012 | Built for weak data: small pages, few images, large tap targets; works on cheap Android | PLANNED |
| NFR-013 | Three taps or fewer for the most common actions | PLANNED |
| NFR-014 | USSD menus: ~160 characters per screen, options 1–9, explicit exit, 2–3 levels deep, explicit invalid-input handling | CONFIRMED (Applink guidance) |
| NFR-015 | OTP request rate-limited per number and per IP; verification attempts capped per reference; OTP and reference never logged or sent to the client | CONFIRMED (Applink guidance) |
| NFR-016 | Performance targets (page weight, response times) | **UNDECIDED**: no numbers set. RECOMMENDED: USSD callback acknowledged and next screen sent well inside the platform timeout; measure in Limited Production |

### 10.4 Business rules

| ID | Rule | Status |
|---|---|---|
| BR-001 | Contract payments stay off-platform (bank, bKash, Nagad) | CONFIRMED (stated since v1, repeated in AGENTS.md) |
| BR-002 | Bidding is always free | PLANNED |
| BR-003 | No per-bid fee | PLANNED (v1 fee DEPRECATED) |
| BR-004 | All product prices are "pilot prices, to be validated" in UI, proposal and video | CONFIRMED (owner's handover rules) |
| BR-005 | Free tier: up to 2 matched-tender alerts a week | PLANNED |
| BR-006 | Pro/Pro+ alerts go out 30 minutes before Free | PLANNED |
| BR-007 | Sealed: nobody, including the buyer, sees any bid until the deadline | PLANNED |
| BR-008 | One active bid per seller per tender | PLANNED |
| BR-009 | A bid counts as joint only after every partner confirms by OTP | PLANNED |
| BR-010 | Public notices cannot be bid on | PLANNED |
| BR-011 | Plan or badge status changes only on Applink's confirmation/charging notification, never on `P1003` | CONFIRMED |
| BR-012 | No charge or subscription without stored explicit consent and disclosed amount/frequency | CONFIRMED |
| BR-013 | Verified-reach free for anchor buyers' first 3 tenders, then ৳1,500–3,000 (pilot) | PLANNED |
| BR-014 | Posting needs an OTP-confirmed or Verified business | PLANNED |
| BR-015 | Seller phone numbers hidden from buyers until award | PLANNED |
| BR-016 | Invites: capped per tender and per day; only OTP-passed buyers; fixed template; STOP opt-out | PLANNED |
| BR-017 | Badge text states exactly what was checked | PLANNED |
| BR-018 | Mocked/stubbed parts are labelled honestly (UI, admin, video) | CONFIRMED |
| BR-019 | Applink revenue share is set by agreement and not public; projections must say so | CONFIRMED |
| BR-020 | Kajer Dak never lends; finance is referral-only (Later) | PLANNED [Later] |

### 10.5 Usability and accessibility

- Bangla first, English second; Bangla default for SMS; USSD ASCII.
- Prices in ৳ (Tk on USSD), local date style, no jargon like "RFQ".
- Trust signals beside every name (verification level, rating, completed jobs, invited and joint tags).
- Large tap targets; weak-data friendly.
- Accessibility specifics (contrast targets, screen readers) are not specified: **RECOMMENDED** in §11.8. IVR for low-literacy users is [Later].

### 10.6 Platform requirements

| Surface | Requirement |
|---|---|
| Button phone | USSD + SMS only; no app, no data |
| Smartphone / desktop browser | Mobile-first responsive React web app; cheap Android is the baseline |
| Admin | Desktop browser, Django Admin |
| Native apps | Not built; Android only once web proves demand [Later] |

### 10.7 Constraints and dependencies

- Applink approvals (SP account and app), Limited Production whitelisting (`E1343` for non-whitelisted numbers), provisioning of each API (`E1309` if not provisioned), static IP registration.
- Subscription/CaaS sandbox availability and CaaS ceiling: confirm at mentoring.
- Banglalink-only reach for Applink SMS/OTP/CaaS.
- USSD: ASCII only, seconds-long sessions, ~160 chars per screen.
- Competition: test data only; disclosures; repo/URL/video accessible.
- External: e-Trade License lookup site (manual), public tender sources for seeding.

### 10.8 Acceptance criteria (core, testable)

| ID | Given / When / Then |
|---|---|
| AC-01 | Given a seller following tailoring × Narayanganj on Free with 0 alerts used, when a matching tender opens, then exactly one Bangla SMS of ≤ 70 UCS-2 characters containing the tender ID and USSD code is queued, and the routing log shows the channel |
| AC-02 | Given a Pro seller and a Free seller matching the same tender, the Pro alert is scheduled 30 minutes before the Free alert |
| AC-03 | Given a Free seller who already received 2 alerts this week, no further matched alert is sent that week |
| AC-04 | Given a GP number, when an alert is sent, nothing is transmitted and the log reads "would send via bulk SMS" (stub) |
| AC-05 | Given an invited number with no account, when it dials USSD, then after join + OTP the next screen offers "T104 is waiting for your bid. 1. Bid now" |
| AC-06 | Given an Open tender, any request by the buyer (or any user) for bid contents before the deadline returns no bid data |
| AC-07 | Given the deadline passes, then status becomes Closed, a snapshot is stored, and the comparison is sorted by price ascending |
| AC-08 | The comparative statement PDF lists every bid with price, delivery, quantity, level, rating, joint/invited flags, sealed-at/opened-at and OTP references, matching the snapshot |
| AC-09 | Given an award confirmed by OTP, then a work order with an award reference is generated, the winner gets an award SMS and every other bidder a not-selected SMS |
| AC-10 | Given a duplicate callback with the same `requestId`, it is acknowledged and ignored (no second side effect) |
| AC-11 | Given a CaaS debit returning `P1003`, the badge/boost stays pending; only a successful charging notification marks it paid |
| AC-12 | Given a USSD process restart mid-session, the next `mo-cont` resumes from the stored step |
| AC-13 | Every USSD screen sent is ASCII-only and ≤ ~160 characters |
| AC-14 | A seller cannot place a second active bid on the same tender; a revision creates a new version |
| AC-15 | A public-notice tender shows its source label and link and offers no bid action on any channel |
| AC-16 | Plan screens and proposal show prices with the "pilot price, to be validated" label |

### 10.9 Success metrics

See §2.4. Tracked in admin: alerts by channel/live/stub/status; invite funnel; bids per tender; plan and charge status.

### 10.10 Pilot price table (all prices are pilot prices, to be validated)

| Product | Who pays | How charged | Pilot price | In demo? |
|---|---|---|---|---|
| Free seller tier | n/a | n/a | ৳0: bidding always free, up to 2 matched-tender alerts a week | [MVP] |
| Pro seller tier | Seller | Applink Subscription (airtime) | ~৳30/month equivalent (frequency daily/weekly/monthly/yearly as Applink allows): guaranteed weekly alert quota, early alerts | [MVP] sandbox or live |
| Pro+ seller tier | Seller | Applink Subscription | ~৳99/month equivalent: bigger quota, neighbouring districts, priority listing | [MVP] same plan engine |
| Verified+ badge | Seller | Applink CaaS one-off | ~৳49–৳199, depending on the CaaS ceiling (unverified) | [MVP] |
| Featured boost | Buyer | Applink CaaS | a small one-off charge per tender | [MVP] |
| Verified-reach package | Buyer | Invoice or bKash (later); free for anchors | ৳1,500–৳3,000 per tender after 3 free tenders | [MVP] display + free logic; payment [Later] |
| Buyer team SaaS | Buyer | Monthly plan | to be decided | [Later] |

**Anchors:** Robi bdapps Alert template ৳30/month or ৳2/SMS; TenderBazar SMS add-on ৳200/month; Alltender ৳6,000 per notice (and ৳10,000 on another page); IndiaMART lead quotas + TrustSEAL. Applink is free to build; Banglalink bills subscribers; the developer share follows the agreement (public calculator example: 5,000 subscribers × ৳2/day → ৳150,000/month at 50%). WTP test: ~30 Narayanganj suppliers in December at ৳30, ৳99, ৳199.

---
# PART III: USER INTERFACE AND EXPERIENCE

## 11. UI/UX Design Principles

### 11.1 Principles (PLANNED, from masterplan v1 → v2)

1. **Bangla first, English second.** Bangla is the default for SMS and the web. (Correction: USSD is ASCII-only, so USSD copy is romanized Bangla or English; see §11.5.)
2. **Built for a phone with weak data.** Small pages, few images, large tap targets.
3. **Three taps or fewer** for the most common actions.
4. **Use the user's own numbers and words.** Prices in ৳, local date style, no jargon like "RFQ".
5. **Show trust everywhere.** Verification level, rating, completed jobs, and the invited and joint tags next to every name.
6. **Say what's real.** Stubbed channels and pilot prices labelled in the UI and admin; demo data labelled "demo data".
7. **Same look as the deck:** deep green and teal with a warm orange accent, Hind Siliguri for Bangla.

### 11.2 Visual identity and colour palette

Taken directly from the pitch deck's design tokens (`kajer-dak-deck/src/style.css`). The deck is the established visual reference (**CONFIRMED** as the design source by principle 7). Roles for the product UI are **RECOMMENDED** mappings of those tokens.

| Token | Hex | Deck usage | RECOMMENDED product role |
|---|---|---|---|
| `deep` | `#052119` | Stage background | Darkest surface, header on dark screens |
| `forest` | `#0B3B2C` | Dark section gradient | Primary brand colour, nav bar |
| `teal` | `#12806E` | Accent | Primary action buttons, links |
| `teal2` | `#25B096` | Bright accent, glows | Hover/active, success highlights |
| `mari` (marigold) | `#F59A23` | Warm orange accent, "mari" slides | Highlight / call-to-action accent (e.g. Award, Upgrade) |
| `mari2` | `#FFC261` | Light marigold | Badges, pilot-price tag backgrounds |
| `chili` | `#E4572E` | Alert accent | Errors, destructive actions, "deadline soon" |
| `paper` | `#EEF5EF` | Light background | Default app background |
| `mint` | `#D7EADF` | Soft surface | Cards, table stripes |
| `ink` | `#0A2A1F` | Text on light | Body text |
| `lcd` | `#C3DDA0` | Button-phone screen mock | USSD simulator/preview background |
| `lcdink` | `#1B3614` | Text on LCD | USSD simulator text |

Deck surfaces come in three moods: **dark** (forest gradient with teal glow), **light** (paper gradient) and **marigold** (orange radial). The deck also uses blurred colour "blobs", a subtle film-grain overlay and a large faint Bangla "ghost" word (ডাক) in the background. These are pitch-deck effects; using them in the product is **not decided** and, given the weak-data principle, **RECOMMENDED** only sparingly (e.g. landing page hero), never on working screens.

### 11.3 Typography

| Role | Font stack (from deck) | Status |
|---|---|---|
| Bangla and body | `'Hind Siliguri', 'Noto Sans Bengali', 'Vrinda', sans-serif` | CONFIRMED (Hind Siliguri for Bangla is a stated principle) |
| Display / headings (Latin) | `'Bricolage Grotesque', 'Hind Siliguri', system-ui, sans-serif` | Used in the deck; product use RECOMMENDED |
| PDFs (statement, work order) | Must embed a Bangla-capable font if any Bangla appears | RECOMMENDED |

The deck subsets and embeds fonts (`/workspace/refs/subset.py`, `fonts-embed.css`); for the weak-data web app, **RECOMMENDED**: self-host subsetted WOFF2 files and fall back to system fonts.

### 11.4 Iconography, spacing and layout

- **Iconography:** no icon set was chosen. **RECOMMENDED:** a small, consistent outline set, always paired with a text label (low-literacy friendliness), inline SVG to save requests.
- **Shapes:** the deck uses small radii (2–5 px) on cards and tables, pill shapes (999 px) for tags/chips, and rounded phone mockups. **RECOMMENDED:** 4–6 px radius for cards and inputs, pills for status and trust tags.
- **Layout:** single-column mobile-first; tables become stacked cards on small screens (RECOMMENDED); the deck's buyer comparison mock shows a breadcrumb ("kajer-dak / buyer / tenders / T104"), a header with tender ID, title, badge ("Trade license reviewed"), category, district, "Closes 28 Nov", bid count, and a ranked table with an Award button per row.
- **Spacing scale:** not specified. **RECOMMENDED:** 4 px base scale.

### 11.5 Copy and language rules

| Surface | Script | Rule | Status |
|---|---|---|---|
| SMS | Bangla (UCS-2) | One part = 70 characters; use short tender IDs (`#T104`) and the USSD code; fallback Bangla in English letters | CONFIRMED |
| USSD | ASCII only (encoding `440`) | Romanized Bangla or English; no Bangla script, emoji or smart quotes; "Tk" instead of "৳"; ~160 chars per screen; options 1–9 with explicit back/exit | CONFIRMED (Applink). Romanized vs English copy **UNDECIDED** (§27 Q6) |
| Web | Bangla default, English toggle | All strings in i18n files (Django `bn`/`en`, React i18n), never hard-coded | CONFIRMED (AGENTS.md) |
| Numbers/dates | Local style | ৳ amounts; Bangla numerals on Bangla UI (as in the deck's SMS mock) **RECOMMENDED**; dates shown Asia/Dhaka | PLANNED / RECOMMENDED |
| Honesty labels | Both | "demo data", "sandbox", "stub: would send via …", "pilot price, to be validated" | CONFIRMED |

**DEPRECATED:** the deck's USSD mockups show Bangla-script menus ("কাজের ডাক ১. নতুন টেন্ডার …"). The fact-check confirmed USSD is ASCII-only, so those mockups must not be implemented as shown.

### 11.6 Interaction patterns

- **Sealed state** is a first-class UI state: "5 bids sealed until 28 Nov, 23:59. No one can open them early, including you" (deck), with bid count visible but contents hidden. (Whether even the bid **count** is shown before deadline is a deck detail, not in the masterplan: **UNDECIDED**.)
- **OTP confirmation** for every signing action (bid, award, completion, partner confirm), with clear "what you are signing" summary (RECOMMENDED).
- **Live previews** of SMS (character counter "70/70") on the post form.
- **Sort toggle** Price ↔ Best overall, with plain-words reason per row.
- **Trust chips** next to every business name.
- **Status chips** for tender state and bid state (sealed, won, lost).
- **Confirm-then-sign** on USSD: "Confirm Tk X, Y days? 1. Yes 2. Edit".

### 11.7 Responsive behaviour

Mobile-first; works on cheap Android. **RECOMMENDED** breakpoints: phone (default), tablet ≥ 640 px (two columns for feed), desktop ≥ 1024 px (buyer comparison as a full table). The deck has a separate mobile version (`mobile.html`), confirming the team cares about phone-first presentation.

### 11.8 Accessibility (RECOMMENDED unless marked)

- Large tap targets (PLANNED); text contrast WCAG AA on paper/ink and white-on-forest/teal.
- Never rely on colour alone for state (chips carry text).
- Bangla screen-reader friendly markup (`lang="bn"`), semantic tables for comparisons.
- Respect `prefers-reduced-motion`.
- Low-literacy: icons with labels; IVR voice alerts [Later].

### 11.9 Motion

The deck uses rich motion (blur/scale slide transitions, "breathe" camera zoom, drifting blobs, animated grain, easing curves `--in: cubic-bezier(.16,1,.3,1)`, `--back: cubic-bezier(.34,1.56,.64,1)`). For the product, **RECOMMENDED:** reuse the easing curves for small transitions (≤ 200 ms) on state changes (sealed → opened, award confirmation), no ambient animation on working screens, and none on low-end devices or with reduced motion.

---

## 12. Screen-by-Screen UI Specification

Screens 1–16 are the masterplan's key screens. Empty, loading and error states are mostly **RECOMMENDED** (not specified in the sources) and marked so.

### 12.1 USSD screens (button phone, ASCII)

The masterplan's English labels are shown; final copy (romanized Bangla vs English) is **UNDECIDED**. `*XXX#` is a placeholder code; the real code is assigned by Applink.

| # | Screen | Content | Actions | States |
|---|---|---|---|---|
| U1 | Main menu | "1. Open tenders 2. Bid by tender ID 3. My bids 4. My plan and alerts 5. Join or Profile" | 1–5, 0 exit | Unknown number sees Join first (RECOMMENDED); invalid input → "Invalid option" + menu |
| U2 | Join | Category list → district list → business name → OTP | Numbered choices, text entry | If invited: next is "T104 is waiting for your bid. 1. Bid now". Long lists paginated "9. More" (RECOMMENDED) |
| U3 | Open tenders | Matching open tenders (paginated) | Pick to open summary | Empty: "No open tenders for you now" (RECOMMENDED) |
| U4 | Tender summary | "T104: 5,000 shirts, Dhaka, deadline 28 Nov. 1. Bid 0. Back" | 1 Bid, 0 Back | Closed/public: message + back |
| U5 | Bid entry | price → delivery days → quantity → "Joint bid? 1. No 2. Yes" → "Confirm Tk X, Y days? 1. Yes 2. Edit" → OTP | Numeric input | Timeout → resume by tender ID; final `mt-fin` "Sealed until …" |
| U6 | My bids | Tender ID and status (sealed, won, lost) | Pick to view | Empty state RECOMMENDED |
| U7 | My plan | Current tier, alerts left this week, "1. Upgrade to Pro (airtime)", "2. Stop plan" | 1, 2 | Upgrade ends session with `mt-fin` "Processing, we'll SMS you"; result by SMS |

### 12.2 SMS templates (Bangla, 1 part ≤ 70 UCS-2 chars)

| Template | Example / content | Status |
|---|---|---|
| Tender alert | "নতুন টেন্ডার #T104: ৫০০০ শার্ট, ঢাকা, শেষ তারিখ ২৮ নভেম্বর। বিড: *XXX#" (deck, 70/70) | PLANNED |
| Vendor invite | One fixed, pre-approved template with tender ID and USSD code (exact text **UNDECIDED**) | PLANNED |
| Partner confirmation | Request to confirm joint bid by OTP (text **UNDECIDED**) | PLANNED |
| Bid sealed | "বিড সিল করা হয়েছে T104, খুলবে ২৮ নভেম্বর" (deck) | RECOMMENDED |
| Award | Award + reference (deck example adds a confirmation code; §27) | PLANNED |
| Not selected | Polite not-selected | PLANNED |
| Plan/charge result | Result after async subscription/charge | PLANNED |
| Deadline reminder | Text and audience **UNDECIDED** | PLANNED |

### 12.3 Seller web screens

**S7. Home feed.** *Purpose:* matching open tenders. *Layout:* header (logo, language toggle, plan badge), filter chips (category × district), card list. *Card:* tender ID, title, category, district, quantity, deadline, buyer trust chips, "Bid" button (v1). *Private vs public:* public-notice cards visually separated and labelled "Public notice, source: …" with an external link and **no Bid button**. *Empty:* "No matching tenders yet. Add categories/districts" → Alerts screen (RECOMMENDED). *Loading:* skeleton cards (RECOMMENDED). *Error:* retry banner (RECOMMENDED). *Connects to:* S8, S10, profile.

**S8. Tender detail.** Specs, attachments, buyer badge and rating, bid form (price, delivery days, quantity, note, attachments), joint-bid section (toggle, partner phone fields). *States:* Open (form) · already bid (show own sealed bid + "Revise") · Closed (form hidden; own status) · public notice (source + link, no form) · boosted (pinned label, RECOMMENDED). *Actions:* Submit → OTP modal → "Sealed until …". *Errors:* deadline passed, validation, OTP invalid/expired.

**S9. Profile.** Photos, portfolio, capacity, address, trade licence upload, verification level with exact badge text, "Get Verified+" (CaaS) button, rating, completed jobs, referral link/code to bring a buyer. *States:* Verified+ pending payment, pending review, approved, rejected (RECOMMENDED).

**S10. Alerts and plan.** Category × district picker; Free/Pro/Pro+ comparison with pilot prices labelled "to be validated"; "Subscribe through Applink"; alerts left this week; Stop plan. *States:* active, pending, cancelled, sandbox label when not live.

**S-MyBids (web).** RECOMMENDED counterpart to USSD My bids: list with status and revise action.

### 12.4 Buyer web screens

**B11. Dashboard.** My tenders by status, bid counts, deadlines, invite funnel (invited, joined, bid). *Empty:* "Post your first tender" CTA. *Connects to:* B12, B13.

**B12. Post a tender.** Single-page form: title, category, district, quantity, specs/attachments, deadline, delivery window, optional budget range; **live SMS alert preview** with counter; **"Invite your vendors"** box (paste numbers or upload a list) with invite SMS preview; **Boost** and **verified-reach** options with pilot prices (verified-reach shows "free for anchor buyers" where applicable). *Actions:* Save draft, Publish. *Errors:* SMS too long, invalid numbers, invite cap, not allowed to post.

**B13. Bid comparison.** *Before deadline:* sealed state with countdown. *After:* rows sorted by price (default) with "Best overall" toggle. Columns: seller, district, price (per piece in the deck mock, §27), delivery days, quantity, verification level, rating ("new seller" if none), invited and joint tags, weighted score, plain-words reason; "Download comparative statement"; per-row **Award** (OTP). Deck note: "Deadline passed, bids opened. OTP-signed timestamps verified". *Empty:* "No bids received" (RECOMMENDED next steps).

**B14. Award confirmation.** Work-order PDF preview and download; SMS status of winner and non-winners ("Awarded to Rafiq Tailors. Award SMS sent. Other bidders notified").

**B15. Completion.** Confirm delivery by OTP, then rate (stars + comment).

### 12.5 Shared web screens (RECOMMENDED; implied by flows but not listed as key screens)

- **Landing page** (tagline, how it works, USSD code, sign-up). 
- **Sign-up / log-in** (phone → OTP → business details; modes).
- **Language toggle** (Bangla/English) in the header.
- **Error pages** (offline, 404, session expired).

### 12.6 Admin screens (Django Admin)

**A16.** Verification queue (Verified and Verified+, link to the official lookup, record lookup result, decide); tender moderation and public-notice seeding (source name, link); fraud flags; user suspension; Applink event log; alert-routing log (channel, live/stub, status, cost); plans and charges view; basic stats; demo clock control (demo only).

---

## 13. Navigation and Information Architecture

```mermaid
flowchart TD
    Root["Kajer Dak"] --> USSD["USSD (*XXX#)"]
    Root --> Web["Web app"]
    Root --> Admin["Django Admin"]
    USSD --> U1["Main menu"]
    U1 --> U3["1 Open tenders"] --> U4["Tender summary"] --> U5["Bid entry"]
    U1 --> U2b["2 Bid by tender ID"] --> U4
    U1 --> U6["3 My bids"]
    U1 --> U7["4 My plan and alerts"]
    U1 --> U2["5 Join or Profile"]
    Web --> L["Landing"] --> Auth["Sign up / Log in (OTP)"]
    Auth --> SellerArea["Seller area"]
    Auth --> BuyerArea["Buyer area"]
    SellerArea --> S7["Home feed"] --> S8["Tender detail + bid"]
    SellerArea --> SB["My bids"]
    SellerArea --> S9["Profile + Verified+ + referral"]
    SellerArea --> S10["Alerts and plan"]
    BuyerArea --> B11["Dashboard"]
    B11 --> B12["Post a tender + invites + boost"]
    B11 --> B13["Bid comparison"] --> B14["Award confirmation"] --> B15["Completion + rating"]
    Admin --> A1["Verification queue"]
    Admin --> A2["Tenders + public seeding"]
    Admin --> A3["Users, fraud flags"]
    Admin --> A4["Applink event log, routing log"]
    Admin --> A5["Plans and charges, stats"]
```

*Explanation:* three entry points share one backend. Because one business can be both buyer and seller, the web app needs a mode switch between the seller and buyer areas (RECOMMENDED: a top-level toggle shown only when both modes are enabled).

**Routing (RECOMMENDED; no routes were specified):**

| Route | Screen |
|---|---|
| `/` | Landing |
| `/login`, `/signup` | Auth |
| `/feed` | S7 |
| `/tenders/:shortId` | S8 (seller) / B13 (buyer owner) |
| `/bids` | My bids |
| `/profile` | S9 |
| `/plan` | S10 |
| `/buyer` | B11 |
| `/buyer/tenders/new` | B12 |
| `/buyer/tenders/:shortId/award` | B14 |
| `/buyer/tenders/:shortId/complete` | B15 |
| `/r/:referralCode` | Referral sign-up |

Deep links: SMS may carry "a short code/link" (AGENTS.md) next to the USSD code; a tender deep link `/tenders/T104` lets smartphone users open the tender directly (RECOMMENDED; link shortening/format **UNDECIDED**, it must still fit 70 characters).

---
# PART IV: TECHNICAL ARCHITECTURE

## 14. High-Level Technology Stack

**Decision history (CONFIRMED):** a three-way stack debate compared **Next.js + Supabase**, **Laravel** and **React + Python (Django)**. The owner's team knows Python, which decided it. Next.js + Supabase was rejected because Vercel/serverless hosting complicates the fixed IP Applink requires; Laravel because the team doesn't know PHP. The deck's architecture slide ("React / Next.js web", "Node or Python" backend) predates the decision and is **DEPRECATED**.

| Layer | Technology | Role / why | Talks to | Status |
|---|---|---|---|---|
| Web frontend | **React + Vite** in `web/`, mobile-first, Bangla + English | Buyer and seller UI; fast, modern, looks good to judges | Django REST API only | CONFIRMED |
| Mobile | **None** (responsive web + USSD/SMS). Native Android only once web proves demand | Avoid two apps during the hackathon | n/a | CONFIRMED (native app cut in the debate; Android [Later]) |
| Backend API | **Django + Django REST Framework** in `backend/` | Business logic, API, Applink integration; Applink's Python handlers port directly | PostgreSQL, Applink, file storage, PDF lib | CONFIRMED |
| Admin | **Django Admin** | Verification queue, moderation, logs without a custom back office | Django models | CONFIRMED |
| Database | **PostgreSQL** | Relational data; keeps structured bid prices for later benchmarks | Django ORM | CONFIRMED |
| Background jobs | **Hackathon:** Django management commands + cron (unsealing, alert/invite fan-out, quota reset). **Sprint:** Celery + Redis + celery-beat | Start simple; add a broker when fan-out and billing need it | DB, Applink | CONFIRMED (sequence) |
| USSD session store | Postgres table, then Redis; keyed by platform `sessionId`; TTL ~2 min | Survives restarts; never in memory | Django | CONFIRMED |
| Alert-channel layer | Internal "send message" service with adapters (Applink live; bdapps, bulk SMS stubbed; WhatsApp later) + operator-prefix routing table | Fix Banglalink-only reach without touching feature code | Applink SMS; stub adapters | PLANNED |
| Document generation | Server-side HTML-to-PDF library | Comparative statement, work order | Django templates | PLANNED (specific library **UNDECIDED**) |
| File storage | Server disk, then S3-compatible storage | Licences, attachments, generated PDFs | Django | CONFIRMED (sequence) |
| Hosting | VPS with a **static IP** in Dhaka, Singapore or Mumbai, provisioned with Applink | Required by Applink (`E1303`) | Internet, Applink | CONFIRMED (provider **UNDECIDED**) |
| i18n | Django i18n (`bn`, `en`) + React i18n | Bangla first; strings in files | n/a | CONFIRMED (React i18n library **UNDECIDED**) |
| Authentication | Phone + OTP, then the app's own session | No passwords required for button-phone users | Applink OTP; Django sessions/tokens | PLANNED (session vs token mechanism **UNDECIDED**) |
| API contract | Shared **OpenAPI** schema between React and Django; one owner per side | Two codebases risk | Both | PLANNED (generator tool **UNDECIDED**) |
| Testing | pytest + pytest-django; Playwright E2E | §21 | Applink mock server / fixtures | CONFIRMED |
| Applink tooling | Applink-as-a-Skill (pinned `3f3a672f`): contracts CLI (`node .agents/vendor/applink-as-a-skill/tools/applink.mjs show <id>`), mock server (`scripts/mock-applink.mjs`) | Never guess parameter names; local testing | Dev only | CONFIRMED (proprietary: use, never copy, modify or commit) |
| AI agent skills | 31 opt-in skills in `.agents/skills/` (see §19) | Dev workflow support | Dev only | CONFIRMED (opt-in only) |
| Monitoring / analytics | Admin stats + Applink event log + routing log | Product metrics in admin | DB | PLANNED. Error tracking/uptime tools **UNDECIDED** (§22) |

---

## 15. System Architecture

```mermaid
flowchart LR
    subgraph Users
        BP["Button phone (USSD + SMS)"]
        SP["Smartphone / desktop browser"]
        AD["Admin browser"]
    end
    subgraph Banglalink["Applink platform (api.applink.com.bd)"]
        ASMS["SMS"]
        AUSSD["USSD"]
        AOTP["OTP"]
        ASUB["Subscription"]
        ACAAS["CaaS"]
    end
    subgraph VPS["VPS with static, provisioned egress IP"]
        WEB["React (Vite) static build"]
        API["Django + DRF API"]
        DJA["Django Admin"]
        TEL["telco app: Applink client + callbacks + USSD sessions + charging"]
        NOTIF["notifications: alert-channel layer"]
        JOBS["Cron jobs, later Celery + Redis"]
        PDF["PDF generator"]
        DB[("PostgreSQL")]
        FS[("Files: disk, later S3")]
    end
    STUBS["bdapps + bulk-SMS adapters (STUB, log only)"]
    BP <--> AUSSD
    BP <--> ASMS
    SP --> WEB
    WEB --> API
    AD --> DJA
    API --> DB
    DJA --> DB
    API --> TEL
    JOBS --> NOTIF
    NOTIF --> TEL
    NOTIF --> STUBS
    TEL -->|"outbound calls from static IP"| ASMS
    TEL --> AUSSD
    TEL --> AOTP
    TEL --> ASUB
    TEL --> ACAAS
    AUSSD -->|"callbacks"| TEL
    ASMS -->|"MO + delivery reports"| TEL
    ASUB -->|"subscription notification"| TEL
    ACAAS -->|"charging notification"| TEL
    API --> PDF --> FS
    JOBS --> DB
```

*Explanation:* everything runs behind one static IP so Applink accepts outbound calls. The browser only reaches the React build and the Django API; it never calls Applink. Inbound Applink callbacks land on the `telco` app, which acknowledges fast and hands slow work to jobs. Only the backend holds Applink credentials.

**System boundaries:**
1. **Applink boundary:** all Applink traffic in `telco/`; nothing else imports the Applink client (RECOMMENDED enforcement of the AGENTS.md rule).
2. **Channel boundary:** feature code sends messages only via `notifications` (alert layer).
3. **Money boundary:** no contract money; only Applink Subscription/CaaS (and later bKash) for product fees.
4. **Trust boundary:** callbacks validated (Applink IPs, app ID/password), deduplicated.

**Authentication flow (PLANNED, mechanism RECOMMENDED):** phone → OTP request (backend) → OTP verify → create/match Business → issue the app's own session (cookie or token, **UNDECIDED**) → subsequent requests use that session. USSD users are identified per session by the platform's `sourceAddress`.

**Data flow (core loop):** tender created → fan-out job → alert layer → Applink SMS → seller dials → USSD callback → session store → bid stored sealed → deadline job unseals → buyer compares → PDFs → award → SMS → completion → ratings update reputation.

---

## 16. Backend Architecture and Integration

### 16.1 Responsibilities

- Accounts, OTP-based identity, verification workflow.
- Tenders, invites, referrals, boosts, public seeding.
- Bids, sealing, versioning, joint bids, unsealing, scoring, awards, documents.
- Matching and quota engine; plans and charges.
- Alert-channel layer and Applink integration.
- Ratings and reputation.
- Audit logging; admin.

### 16.2 API architecture

- **REST via DRF**, consumed only by the React app; schema published as OpenAPI (PLANNED).
- Endpoint design guidance: the `api-and-interface-design` skill ("Designing DRF endpoints/serializers shared by web and USSD"). **No endpoint paths for Kajer Dak's own API have been decided**; the resource list below is **RECOMMENDED** and is not an existing contract.

| Resource (RECOMMENDED) | Operations |
|---|---|
| auth | request OTP, verify OTP, logout |
| businesses / me | read/update profile, modes, preferences |
| verifications | request Verified, start Verified+ |
| tenders | create draft, publish, list feed, detail, cancel |
| tenders/{id}/invites | add invites, funnel |
| tenders/{id}/bids | create/revise (seller), list after close (buyer) |
| bids/{id}/joint | partners, confirmations |
| tenders/{id}/statement | generate/download PDF |
| tenders/{id}/award | award (OTP), work order |
| awards/{id}/completion | confirm, rate |
| plans / subscription | list plans, upgrade, stop |
| charges | start CaaS, verify OTP, status |

- **Shared domain services** (RECOMMENDED): the same service functions back both DRF views and USSD handlers (e.g. "place bid"), so rules live in one place.

### 16.3 Authentication and authorization

- Phone + OTP sign-up; app-issued session afterwards (never re-run OTP to log in: Applink guidance).
- Authorization by business mode (seller/buyer), ownership (buyer owns tender), state (sealed), and admin role.
- Sensitive actions re-confirmed by OTP (bid, award, completion, partner confirm, posting where required). The OTP mechanism for these is an open question (§27 Q1).

### 16.4 Background jobs

| Job | Trigger | Hackathon | Sprint |
|---|---|---|---|
| Alert and invite fan-out (with Pro/Pro+ 30-min head start) | Tender publish | management command via cron | Celery task |
| Bid unsealing + opening snapshot | Deadline | cron (every minute, RECOMMENDED) | celery-beat |
| Weekly quota reset | Weekly | cron | celery-beat |
| Charging follow-up / plan state from notifications | Callback | inline persist + job | Celery |
| Deadline reminders | Before deadline | cron | celery-beat |
| USSD session eviction (TTL ~2 min) | Periodic | cron / Redis TTL | Redis TTL |

### 16.5 Error handling, logging, validation, rate limiting

- **Applink errors:** branch on body `statusCode` (`S…` success, `P…` pending/partial, `E…` error), not HTTP status. Decode with `applink code <statusCode>` in the skill CLI.
- **Logging:** Applink event log stores every request and callback with request ID / `externalTrxId`; MSISDN masked; never log OTPs, `referenceNo`, credentials or the subscription notification's `password` field.
- **Validation:** DRF serializers; USSD input validated per step with "Invalid option" re-prompt.
- **Rate limiting:** OTP requests per number and IP; verification attempts per reference; bids; invites per tender/day. Numbers **UNDECIDED**.
- **Throttling to Applink:** handle `E1318`/`E1319` (per-second/per-day transaction limits) by backing off.

### 16.6 Applink integration (dedicated)

**How Applink fits:** Applink is the carrier layer that makes Kajer Dak reachable without data and billable without cards. Five APIs, each essential (masterplan). Build priority: **SMS → USSD → OTP** (all end to end for the 30 Nov video), then **Subscription**, then **CaaS**.

**Endpoint reference.** Paths below come from the pinned Applink-as-a-Skill catalog (`catalog/applink-api.json`, commit `3f3a672f`) and the official portal pages cited in the PRD. Base URL: `https://api.applink.com.bd`. Always re-check a contract with `node .agents/vendor/applink-as-a-skill/tools/applink.mjs show <id>` before coding; do not guess parameter names. Request bodies carry `applicationId` and `password` from env.

| API | Outbound endpoint(s) | Inbound callback | Kajer Dak job | Key behaviour | Demo status |
|---|---|---|---|---|---|
| **SMS** | `POST /sms/send` (id `sms-send`): `destinationAddresses` array of `tel:` addresses, `message`, optional `sourceAddress` (provisioned alias only), `deliveryStatusRequest`, `encoding` | MO SMS (`sms-mo`), delivery report (`sms-dlr`) | Alerts, invites, partner confirmations, award/not-selected, reminders, plan results; STOP handling | Long messages split and charged per part; Bangla UCS-2 = 70/part; `E1334`/`E1335` too long; `tel:all` broadcasts to the whole base: guard it (never used for alerts) | Live for Banglalink (or mock server) |
| **USSD** | `POST /ussd/send` (`ussd-send`): `sessionId`, `ussdOperation` `mt-cont`/`mt-fin`, message, `encoding` `440` | `ussd-receive`: `mo-init`, `mo-cont` with `sessionId`, `sourceAddress` | Join, join-from-invite, browse, bid, joint flag, my bids, my plan | Callback response is only an ack `{statusCode:S1000}`; the screen is sent via `/ussd/send`; `mt-fin` closes the session; seconds-long timeout; ASCII only | Live (or mock) |
| **OTP** | `POST /otp/request` (`otp-request`) → `referenceNo`; `POST /otp/verify` (`otp-verify`) with `referenceNo` + `otp` | none | Sign-up and (per plan) signing bids, awards, completion, partner confirmations | OTP valid 5 min; `referenceNo` server-side only; cap attempts; `E1850` invalid, `E1851` expired, `E1855` invalid reference. **Documented purpose: activating an Applink subscription from a web/app form; success returns `subscriptionStatus: REGISTERED` and the `subscriberId`.** Using it to sign individual bids is **unverified** (§27 Q1) | Live (or mock) |
| **Subscription** | `POST /subscription/send` `action:"1"` register / `"0"` unregister; `POST /subscription/query-base`; `POST /subscription/getSubscriberChargingInfo` (≤ 10 numbers) | Subscription notification (`subscription-notification`), incl. user STOP and failed recurring charges; carries `frequency` | Pro/Pro+ seller tiers on airtime; stop plan | No plan/amount parameter on register; amount and frequency are provisioning-level; statuses `REGISTERED`, `UNREGISTERED`, `TEMPORARY_BLOCKED`; idempotent by reading `subscriptionStatus`; mirror state from notifications | Live if approved, else sandbox/mock |
| **CaaS** | `POST /caas/direct/debit` (`caas-otp-generation`, sends OTP, returns **`P1003`** + `requestCorrelator`); `POST /caas/otp/verify` (`caas-otp-verify`, money moves); `POST /caas/get/balance` (`caas-query-balance`) | Charging notification (`charging-notification`): `paidAmount`, `balanceDue`, final `statusCode` | Verified+ fee; featured boost | Amount as string, `Currency` = BDT (capital C on generation); persist `externalTrxId` first; never retry with new ID or re-run OTP generation; cannot complete inside USSD; compare `paidAmount`/`balanceDue` to ledger | Live if approved, else sandbox/mock |

**Callback URLs** are configured in the Applink portal, not in code. The skill's templates use paths such as `/api/applink/sms/receive`, `/api/applink/sms/report`, `/api/applink/ussd/receive`, `/api/applink/subscription/notify`, `/api/applink/caas/charging-notification`; these are **our own routes** (RECOMMENDED to follow the skill's convention), not Applink endpoints.

**Status codes the code must handle** (skill `references/08-status-codes.md`): `S1000` success; `P1003` partial (CaaS OTP sent, not paid); `E1303` IP not provisioned; `E1309` service not provisioned; `E1312` invalid request; `E1313` auth failed; `E1317` MSISDN invalid/not allowed; `E1325` bad address format; `E1331` invalid source address; `E1334`/`E1335` message too long; `E1343` number not whitelisted (Limited Production); `E1318`/`E1319` rate limits; `E1850`/`E1851`/`E1855`/`E1856` OTP errors; `E1601`/`E1603` transient.

**Addressing:** `tel:880…` format; `subscriberId` may be **masked** depending on app settings; treat as opaque and send back exactly what was received.

**Approval lifecycle:** SP account approval → app approval → **Limited Production** (whitelisted numbers only) → production approval (`applink-golive` skill checklist). The booklet requires **live APIs, not only sandbox, by 16 Dec** for finalists.

```mermaid
sequenceDiagram
    participant H as Handset
    participant A as Applink USSD
    participant T as telco callback
    participant S as Session store
    participant D as Domain services
    H->>A: Dial code
    A->>T: POST ussd-receive (mo-init, sessionId, sourceAddress, requestId)
    T->>T: Dedupe requestId, validate
    T->>S: Create session (entry context e.g. invite T104)
    T-->>A: 200 {statusCode: S1000}
    T->>A: POST /ussd/send (mt-cont, menu)
    H->>A: Key press
    A->>T: POST ussd-receive (mo-cont)
    T->>S: Load step, save answer
    T->>D: Validate / place bid (sealed)
    T-->>A: 200 S1000
    T->>A: POST /ussd/send (mt-fin, "Sealed until ...")
```

*Explanation:* the callback reply is just an acknowledgement; each screen is a separate outbound call. All state is in the session store so any worker can handle the next key press.

```mermaid
sequenceDiagram
    actor U as Seller or buyer (web)
    participant API as Django
    participant AL as Applink CaaS
    U->>API: Buy Verified+ / Boost (consent shown: amount)
    API->>API: Store consent + Charge(pending) + unique externalTrxId
    API->>AL: POST /caas/direct/debit
    AL-->>API: P1003 + requestCorrelator (OTP sent, NOT paid)
    U->>API: Enter OTP
    API->>AL: POST /caas/otp/verify (requestCorrelator, otp)
    AL-->>API: statusCode (not final settlement)
    AL->>API: Charging notification (paidAmount, balanceDue, statusCode)
    API->>API: Dedupe, compare to ledger, mark Charge paid, unlock badge or boost
```

*Explanation:* the two-step CaaS flow. An invalid OTP (`E1850`) is re-entered against the same correlator; an expired OTP (`E1851`) abandons the charge; a new charge starts only if the user asks again.

### 16.7 Other integrations

| Integration | Purpose | Status | Notes |
|---|---|---|---|
| Robi bdapps | SMS (and carrier billing) for Robi/Airtel numbers | Stub [MVP], live [Later] | Same API family per competitive analysis (unverified in code); Alert template ৳30/month or ৳2/SMS |
| Bulk SMS (Alpha SMS / sms.bd) | GP, Teletalk, fallback | Stub [MVP], live [Later] | ৳0.31–0.40 non-masked |
| WhatsApp | Smartphone channel | [Later] | Adapter in alert layer |
| bKash | Verified-reach and Pro+ annual payments | [Later] | 1.35% settlement charge cited in analysis |
| e-Trade License lookup | Verified+ check | Manual [MVP] | etradelicense.gov.bd/ULicVerify; no API integration |
| e-GP | On-ramp service | [Later] | No integration specified |
| HTML-to-PDF library | Documents | PLANNED | Library UNDECIDED |

---

## 17. Conceptual Data Model

Entities and attributes come from masterplan v2 §7 and PRD §6.6. Nothing is added as fact; additions are marked **RECOMMENDED**. Primary keys: every entity has an internal ID (RECOMMENDED); Tender also has a human short ID (e.g. T104).

```mermaid
erDiagram
    BUSINESS ||--o{ USER : "has members"
    BUSINESS ||--o{ SUBSCRIPTION_PREF : "follows category x district"
    BUSINESS ||--o| SELLER_SUBSCRIPTION : holds
    PLAN ||--o{ SELLER_SUBSCRIPTION : defines
    BUSINESS ||--o{ VERIFICATION : submits
    VERIFICATION_LEVEL ||--o{ VERIFICATION : grants
    BUSINESS ||--o{ TENDER : posts
    TENDER ||--o{ VENDOR_INVITE : sends
    BUSINESS ||--o{ VENDOR_INVITE : "receives once joined"
    BUSINESS ||--o{ REFERRAL : "brings buyer"
    TENDER ||--o{ BID : receives
    BUSINESS ||--o{ BID : places
    BID ||--o| JOINT_BID : "may be"
    JOINT_BID ||--o{ JOINT_BID_PARTNER : lists
    TENDER ||--o| COMPARATIVE_STATEMENT : produces
    TENDER ||--o| AWARD : "ends in"
    AWARD ||--o| WORK_ORDER : generates
    AWARD ||--o{ RATING : produces
    TENDER ||--o{ BOOST : "may have"
    ALERT_CHANNEL ||--o{ ALERT_ROUTE : serves
    ALERT_ROUTE ||--o{ MESSAGE : routes
    BUSINESS ||--o{ MESSAGE : receives
    BUSINESS ||--o{ APPLINK_EVENT : triggers
    BUSINESS ||--o{ CHARGE : pays
    BUSINESS ||--o{ USSD_SESSION : "dials (by phone)"
```

*Explanation:* the Business is the hub. A tender collects invites, bids and boosts and ends in a statement and an award; awards produce work orders and ratings. Messaging and billing hang off the Business through the alert layer and Applink logs. `USSD_SESSION` is linked by phone (it may exist before a Business does).

| Entity | Purpose | Key attributes (source) | Relationships / constraints |
|---|---|---|---|
| Business | Company on the platform | name, phone (main identity), district, categories, current verification level, rating, completed-job count, account modes, operator (from prefix), referral code | Unique phone; one account per phone |
| User | Person acting for a business | phone, role | FK Business; role values UNDECIDED |
| Subscription preference | What a seller follows | category × district | FK Business; unique (business, category, district) RECOMMENDED |
| Plan | Free / Pro / Pro+ | weekly alert quota, early-alert minutes, extra districts, pilot price, Applink subscription product reference | Reference data |
| Seller subscription | A business's plan | plan, status (active, pending, cancelled), Applink subscription reference, start and renewal dates, quota used this week | FK Business (0..1), FK Plan; status changes only on Applink notification |
| Verification level | Basic / Verified / Verified+ | plain-language badge text; what was checked | Reference data |
| Verification | A review case | level requested, trade licence file, official-lookup result recorded by reviewer, reviewer, decision, CaaS charge reference (Verified+) | FK Business, FK level, FK Charge (RECOMMENDED) |
| Tender | Posted or seeded request | short ID, buyer, category, district, quantity, specs, attachments, deadline, delivery window, budget range, status, origin (private / public notice + source name + link), boosted flag | FK Business (buyer); unique short ID; public notices: no bids |
| Vendor invite | Buyer-brought supply | tender, inviting buyer, invited phone, SMS status, joined business, bid placed | FK Tender; invited phone stored only for that invite |
| Referral | Bring-your-client | referring seller, referred buyer, date | FKs to Business |
| Bid | Sealed offer | tender, seller, price, delivery days, quantity, note, OTP signature reference, timestamp, version history, invited flag, quota-waived flag | One active bid per (tender, seller); money as integer poisha/Decimal |
| Joint bid / partner | MVP-lite pooling | lead bid, partner phone or business, share of quantity (optional), OTP confirmation status | 2–5 units |
| Comparative statement | Opening snapshot + PDF | tender, generated-at, snapshot of all bids at opening, PDF file | 0..1 per tender |
| Award | Chosen bid | tender, winning bid, OTP confirmations, completion status | 0..1 per tender |
| Work order | Award document | award, reference number, PDF file, issued-at | 0..1 per award; unique reference |
| Rating | Two-way reputation | from, to, award, stars, comment | One per direction per award RECOMMENDED |
| Boost | Paid or free-anchor reach | tender, type (featured / verified-reach), price, status, CaaS charge reference or "free anchor" | FK Tender |
| Alert channel | Transport | Applink SMS, bdapps, bulk SMS, WhatsApp (later); live/stub flag; cost per message | Reference data |
| Alert route | Operator routing | operator prefix → channel, fallback channel | FK Alert channel |
| Message | Outbound alert/invite | recipient, template, text, channel used, live/stubbed, delivery status, cost | FK route/channel, FK Business (if known) |
| Charge | Billable event | business, product (subscription renewal, Verified+, boost), amount, Applink reference (`externalTrxId`, correlator, status) | Unique `externalTrxId`; `P1003` stays pending |
| USSD session | Menu state | platform `sessionId`, phone, menu step, partial answers, expiry (~2 min TTL), entry context | Unique `sessionId` |
| Applink event log | Audit and dedupe | every SMS, USSD, OTP, subscription and charge request and callback, with request ID / `externalTrxId` | Unique request ID per kind |
| Consent (**RECOMMENDED** entity or fields) | Charging consent evidence | who, when, channel, wording shown, amount, frequency, sessionId | Required by NFR-006; masterplan does not name an entity |
| Audit log (**RECOMMENDED** entity) | Bid views/edits, admin actions | actor, action, object, time | Required by FR-027; not named as an entity |
| Opt-out (**RECOMMENDED**) | STOP list for invites/alerts | phone, channel, time | Needed for BR-016 |

**Ownership rules:** a buyer business owns its tenders, invites, boosts, statements and awards; a seller business owns its bids, profile, verification and subscription; admins own reference data (plans, levels, channels, routes) and seeded public tenders (RECOMMENDED: seeded tenders owned by a system "Kajer Dak" buyer record or with a null buyer, **UNDECIDED**).

---

## 18. Security, Privacy, and Trust

### 18.1 Confirmed / planned defences (masterplan security table, updated by PRD)

| Risk | Defence | Status |
|---|---|---|
| Fake accounts | Phone + OTP at sign-up, one account per phone | PLANNED |
| Fake tenders / harvesting numbers | Posting needs OTP-confirmed or Verified business; tenders moderated; seller numbers hidden until award | PLANNED |
| Invite abuse | Caps per tender/day; fixed template; STOP opt-out; only OTP-passed buyers; logged per number | PLANNED |
| Spam bids | Rate limits; one active bid per seller per tender; weekly Free-tier alert quotas (quotas and moderation replace the dropped per-bid fee) | PLANNED |
| Bid leaking or rigging | Sealed until deadline; OTP-signed timestamps; audit log of every view and edit; opening snapshot. **Not fully solvable, and we say so** | PLANNED |
| Fake joint bids | Every partner confirms by OTP | PLANNED |
| Faked licences | Manual review; Verified+ adds the official lookup; exact badge text | PLANNED |
| Public-notice accuracy | Source link, "Public notice" label, no bidding | PLANNED |
| Payment disputes | No contract money on platform; OTP-confirmed completion; two-way ratings | PLANNED |
| Billing errors | Idempotent by `externalTrxId`/request ID; status changes only on Applink notification, not `P1003`; clear unsubscribe on USSD and SMS | CONFIRMED |
| Callback spoofing | Accept only Applink IPs; validate app ID and password; dedupe; branch on `statusCode` | CONFIRMED |
| Data protection | HTTPS; hashed secrets; credentials in env; minimal personal data; invited numbers stored only for that invite | CONFIRMED |
| Admin abuse | Separate admin roles; audit log of admin actions | PLANNED |
| SMS bombing via OTP | Rate-limit OTP per number and IP; cap verification attempts | CONFIRMED (Applink rule) |

### 18.2 Sensitive data handling

- **Never** log OTPs, `referenceNo`, `requestCorrelator`, credentials, or the subscription notification's `password` field; mask `subscriberId`/MSISDN in logs. **CONFIRMED** (Applink).
- Trade licence files: access restricted to the owner and admins (**RECOMMENDED**); served via authorised URLs, not public paths.
- Delete or anonymise subscriber data on unsubscribe (Applink production checklist; **RECOMMENDED** to adopt).
- Competition rule: demo uses **test data, not real subscriber data**. **CONFIRMED** (booklet).

### 18.3 Session management

- USSD: server-side store keyed by platform `sessionId`, TTL ~2 min; raw MSISDN kept no longer than the session needs.
- Web: app-issued session after OTP; secure, HttpOnly cookies or short-lived tokens (**RECOMMENDED**; mechanism **UNDECIDED**).

### 18.4 Input validation and file security

Server-side validation for all inputs; file type/size whitelists for licences and attachments; PDF generation from server data only (**RECOMMENDED**). Use the `security-and-hardening` skill for auth/OTP, uploads and permissions before demo deploy (opt-in skill guidance).

### 18.5 Backup, recovery, compliance

- Backups: not specified. **RECOMMENDED:** daily PostgreSQL dumps + file storage backups off the VPS.
- Compliance: Applink consent and disclosure obligations (amount, currency BDT, frequency) are mandatory; opt-out in every channel; opted-out users never re-subscribed without fresh consent. Bangladesh data-protection law review is **UNDECIDED** (not discussed).
- Honest gaps stated publicly: bid leaking by a poster cannot be fully prevented; licences can be faked; real KYC is on the roadmap.

---
# PART V: DEVELOPMENT BLUEPRINT

## 19. Codebase Structure and Project Organization

**Basis:** the Django app layout in `AGENTS.md` (**CONFIRMED**: `accounts`, `tenders`, `bids`, `telco`, `notifications`, `ratings`; keep apps thin; **no shared "utils" dumping ground**), React + Vite in `web/`, Django in `backend/`. The v2 entities that AGENTS.md does not place (plans, charges, invites, referrals, boosts, joint bids, documents) are assigned below as a **RECOMMENDED** mapping, chosen to keep the masterplan's "alert layer, plan engine and document generator are separate modules" boundary. Where a new app is suggested, it is flagged; adding apps beyond the six is **UNDECIDED** (§27).

### 19.1 Repository tree (existing items marked ✔, the rest RECOMMENDED)

```text
kajer-dak/
├── AGENTS.md                      ✔ project guide for humans and AI agents (opt-in skills, Applink rules)
├── CLAUDE.md                      ✔ points to AGENTS.md
├── MASTER_PROJECT_CONTEXT.md      ✔ this document
├── masterplan.md                  ✔ v2 source (AGENTS.md calls it the source of truth; do not edit unless asked)
├── masterplan-v1.md               ✔ v1 backup (historical)
├── PRD.md                         ✔ fact-checked PRD
├── competitive-strategy.xml       ✔ competitive analysis (55 sources)
├── .gitignore                     ✔ vendor dir, Applink skills, .env files
├── .env.example                   committed template of variable NAMES only
├── .agents/                       ✔ AI-agent tooling
│   ├── SKILLS.md                  ✔ opt-in skill index with triggers
│   ├── skills.lock.md             ✔ repos, commits, licences
│   ├── install-skills.sh          ✔ re-clones pinned repos
│   ├── skills/                    ✔ 31 skills (applink* are symlinks, git-ignored)
│   └── vendor/                    ✔ pinned clones (git-ignored)
├── .claude/skills -> ../.agents/skills   ✔
├── .cursor/
│   ├── skills -> ../.agents/skills       ✔
│   └── rules/kajer-dak.mdc               ✔ always-on summary of AGENTS.md
├── docs/                          proposal sources, diagrams, demo script, API schema export
├── backend/                       Django + DRF
│   ├── manage.py
│   ├── config/                    project package
│   │   ├── settings/              base, dev, prod; THE one settings module that reads env (Applink creds)
│   │   ├── urls.py                root routing: /api/…, /admin/, Applink callback routes
│   │   └── wsgi.py / asgi.py
│   ├── accounts/                  Business, User, OTP sign-up/login, modes, Verification, levels, Referral
│   ├── tenders/                   Tender, lifecycle, short IDs, VendorInvite, Boost, public-notice seeding, matching
│   ├── bids/                      Bid + versions, sealing/unsealing, JointBid, scoring, ComparativeStatement, Award, WorkOrder
│   ├── telco/                     ALL Applink: client, callbacks, USSD menus + session store, Subscription/CaaS, ApplinkEvent, Charge
│   ├── notifications/             alert-channel layer: AlertChannel, AlertRoute, Message, adapters, templates
│   ├── ratings/                   Rating, completion confirmations, reputation counters
│   ├── plans/                     (OPTIONAL new app) Plan, SellerSubscription, quota engine
│   ├── documents/                 (OPTIONAL new module) HTML templates + PDF rendering for statement/work order
│   ├── templates/                 PDF and admin templates
│   ├── locale/                    bn, en translation files
│   └── tests/ or <app>/tests/     pytest + pytest-django
├── web/                           React + Vite
│   ├── index.html
│   ├── vite.config.*
│   ├── public/                    favicon, self-hosted subset fonts
│   └── src/
│       ├── main.* / App.*         bootstrap, router, providers
│       ├── routes/                route table (§13)
│       ├── features/
│       │   ├── auth/              phone + OTP screens
│       │   ├── feed/              S7
│       │   ├── tender/            S8, B12
│       │   ├── bids/              my bids, bid form, OTP modal
│       │   ├── compare/           B13, B14
│       │   ├── completion/        B15
│       │   ├── profile/           S9, Verified+
│       │   ├── plan/              S10
│       │   └── dashboard/         B11
│       ├── components/            shared presentational pieces: TrustChip, StatusChip, SmsPreview, SealedBanner
│       ├── api/                   generated OpenAPI client + fetch wrapper
│       ├── i18n/                  bn and en message files
│       ├── theme/                 design tokens from the deck (§11.2), typography
│       └── assets/
└── e2e/                           Playwright tests for the demo path
```

### 19.2 Responsibilities and "do not put here" rules

| Folder | Contains | Must NOT contain | Depended on by |
|---|---|---|---|
| `config/settings` | Env reading (incl. `APPLINK_APP_ID`, `APPLINK_PASSWORD`), installed apps | Secrets in code; business logic | Everything |
| `accounts` | Identity, modes, verification workflow, referrals | Applink HTTP calls (go through `telco`) | All apps |
| `tenders` | Tender model and lifecycle, invites, boosts, seeding, matching query | Message sending details (use `notifications`); bid logic | `bids`, `notifications`, `telco` USSD menus |
| `bids` | Bids, sealing, scoring, statement, award, work order | Direct SMS sending; PDF library details (use `documents`) | `ratings`, `telco` USSD |
| `telco` | Applink client, all callbacks, USSD session store and menu state machine, Subscription/CaaS, Applink event log, Charge | Product rules (it calls domain services in other apps); credentials outside settings | `notifications` (Applink adapter), `accounts` (OTP), plans |
| `notifications` | Router, adapters (Applink live, bdapps/bulk stubs), templates, Message log | Feature-specific decisions about *who* to notify (callers decide) | `tenders`, `bids`, `ratings`, `telco` |
| `ratings` | Completion confirmations, ratings, reputation counters | Scoring weights (live in `bids`) | `bids` scoring |
| `plans` (optional) | Plans, seller subscriptions, quota counters | Applink calls (via `telco`) | `tenders` matching, `telco` |
| `documents` (optional) | PDF templates and rendering | Querying business data itself (receives prepared data) | `bids` |
| `web/src/features/*` | Screen-level components and hooks per feature | Cross-feature shared UI (goes to `components/`) | Router |
| `web/src/components` | Reusable presentational components | API calls, feature logic | Features |
| `web/src/api` | Generated client from the OpenAPI schema | Hand-written duplicate types | Features |
| `web/src/i18n` | All UI strings | Strings in components | All screens |

**Separation of concerns (RECOMMENDED):** domain rules live in service functions inside each app and are reused by DRF views, USSD handlers and admin actions. USSD and web are two front-ends over the same services.

### 19.3 AI-agent and skills setup (CONFIRMED)

- 31 skills from: anthropics/skills (frontend-design, webapp-testing, pdf, skill-creator, mcp-builder), obra/superpowers (14 process skills, **`using-superpowers` deliberately excluded**), multica-ai/andrej-karpathy-skills (karpathy-guidelines), Panniantong/Agent-Reach (agent-reach), addyosmani/agent-skills (security-and-hardening, api-and-interface-design, accessibility-engineering, shipping-and-launch), DietrichGebert/ponytail (ponytail, ponytail-review), hSenidMobileCPaaS/Applink-as-a-Skill (applink, applink-scaffold, applink-callbacks, applink-debug, applink-review, applink-golive; symlinked, proprietary).
- **Skills are opt-in:** load one only when a task matches its trigger; never by default; small edits need none; upstream "always use" instructions (using-superpowers, ponytail session-wide mode) do not apply. **CONFIRMED** (owner, t14u).
- Karpathy principles are light defaults: think before coding, simplicity first, surgical changes, goal-driven verification.
- Agent Reach CLI 1.6.1 installed on the build box; `setup` not run; no logins or keys entered; read-only research use only.
- "agent skill" was interpreted as addyosmani/agent-skills; whether the owner meant Vercel's agent-skills is **UNDECIDED** (§27).

---

## 20. Development Implementation Plan

**Scope rule:** dependency-ordered phases only. **No day-by-day or dated schedule** (owner's explicit instruction, t11u; recorded in §26). Competition gates (§1.5) are external deadlines, not plan dates. Within the MVP, the masterplan's priority order applies: core loop → invite loop and work order → comparative statement → plans and badge → routing log and public seeding → joint bid.

```mermaid
flowchart TD
    P0["Phase 0: Foundations - repo, VPS static IP, Applink approvals, mock server, skills"] --> P1["Phase 1: Accounts and telco core - models, OTP, Applink client, callbacks, event log, session store"]
    P1 --> P2["Phase 2: Tenders, matching and alert layer - post form, short IDs, fan-out, routing, stubs"]
    P2 --> P3["Phase 3: USSD and bidding - menus, join, join-from-invite, sealed bids, web bid"]
    P3 --> P4["Phase 4: Unseal, compare, award, documents - scheduler, scoring, statement PDF, work order, SMS"]
    P4 --> P5["Phase 5: Completion and reputation - OTP confirm, ratings"]
    P2 --> P6["Phase 6: Growth loops - invites funnel, referral waiver, public seeding"]
    P1 --> P7["Phase 7: Monetisation - plans + Subscription, Verified+ and boost via CaaS, verified-reach display"]
    P5 --> P8["Phase 8: Demo hardening and submission - admin views, labels, seed data, E2E, video, proposal"]
    P6 --> P8
    P7 --> P8
    P3 --> P9["Phase 9: Joint bid (MVP-lite, first to cut)"]
    P9 --> P8
    P8 --> P10["Phase 10: Finalist sprint - live Applink everywhere, Celery + Redis, abuse hardening, rehearsal"]
    P10 --> P11["Phase 11+: Post-hackathon roadmap (section 25)"]
```

*Explanation:* arrows are "must exist before". Phases 6, 7 and 9 can proceed in parallel once their prerequisites exist. The "never cut" items (SMS, USSD, OTP end to end; invite loop; sealed bid; award with work order) sit on the main spine P0 → P4 plus P6's invite part.

### Phase 0: Foundations
- **Objective:** make Applink integration possible and the repo ready.
- **Work:** confirm SP account and app approval emails were sent (they were due 22 Nov); provision a VPS with a static egress IP and register it with Applink; run the Applink-as-a-Skill mock server; create `backend/` and `web/` skeletons per §19; `.env.example`; CI to run tests (RECOMMENDED); run `.agents/install-skills.sh` on fresh clones.
- **Dependencies:** none. **Output:** deployable skeleton reachable from the static IP. **Done when:** a call from the VPS to the mock server succeeds and no `E1303` appears against the real platform once approved.

### Phase 1: Accounts and telco core
- **Objective:** identity and a safe Applink layer.
- **Backend/DB:** Business, User, VerificationLevel, SubscriptionPref, ApplinkEvent, UssdSession, Charge; settings module for credentials; Applink client (one function per API); callback endpoints that validate, dedupe by `requestId`, persist and return `S1000` fast; `tel:` normalisation helper.
- **Integrations:** OTP request/verify (subject to §27 Q1), SMS send. **Skills (opt-in):** applink-scaffold (once), applink-callbacks.
- **Done when:** a web user can sign up with phone + OTP against the mock; duplicate callbacks are ignored (test); USSD session survives a process restart (test).

### Phase 2: Tenders, matching and alert-channel layer
- **Objective:** a published tender reaches matching sellers.
- **Work:** Tender model and lifecycle; short IDs; post form with SMS preview and 70-char check; matching by category × district; Plan defaults (Free quota 2/week) so matching can respect quotas; alert layer (router, AlertChannel, AlertRoute, Message; Applink adapter live, bdapps and bulk stubs); fan-out management command + cron; Pro/Pro+ 30-minute head start.
- **Depends on:** Phase 1. **Done when:** AC-01 to AC-04 pass.

### Phase 3: USSD and bidding
- **Objective:** a button-phone seller can join and bid.
- **Work:** USSD state machine (main menu, join, open tenders, bid by ID, my bids, my plan placeholder); ASCII copy; join-from-invite entry context; Bid model with versions; sealing; OTP signing; one active bid rule; web bid form with note and attachments; resume by tender ID.
- **Depends on:** Phases 1–2. **Done when:** AC-05, AC-06, AC-12, AC-13, AC-14 pass on the mock and in Limited Production with whitelisted numbers.

### Phase 4: Unseal, compare, award, documents
- **Work:** deadline job (Closed + snapshot); comparison API and screen with price sort and Best overall (weights per §27 Q9 decision); comparative statement PDF; award with OTP; work-order PDF; award and not-selected SMS; phone reveal on award.
- **Depends on:** Phase 3. **Done when:** AC-07 to AC-09 pass.

### Phase 5: Completion and reputation
- **Work:** two-sided OTP completion; ratings; reputation counters feeding scoring and profile; signed record.
- **Depends on:** Phase 4. **Done when:** profile shows completed jobs and stars after a full loop.

### Phase 6: Growth loops
- **Work:** vendor invites (caps, template, STOP, funnel); referral code/link and waiver flag (pending §27 Q8); public-notice seeding in admin with source and link, no bidding, feed separation.
- **Depends on:** Phase 2 (invites need routing), Phase 3 (join-from-invite, invited flag). **Done when:** invite funnel shows invited → joined → bid on demo data; AC-15 passes.

### Phase 7: Monetisation
- **Work:** Plan and SellerSubscription; consent capture; Subscription register/unregister and notification handling; USSD "My plan" upgrade (ends with `mt-fin`, async, SMS result); STOP/UNSUB/OFF handling; CaaS two-step flow for Verified+ and boost with charging notification; verified-reach display with 3-free-tenders logic; sandbox labels when not live; pilot price labels.
- **Depends on:** Phase 1 (telco), Phase 2 (quota engine). **Done when:** AC-11 and AC-16 pass; no status flips on `P1003`.

### Phase 8: Demo hardening and submission
- **Work:** admin views (verification queue, routing log, event log, plans/charges, stats, demo clock); "demo data" labels; seeded demo users and 20–40 public notices; Playwright E2E for post → alert → bid (web + USSD) → compare → award; deploy URL; 2-minute video and 8-page proposal; disclosures of open-source and AI tools.
- **Depends on:** Phases 5–7 (and 9 if kept). **Done when:** the demo script (Appendix B) runs end to end with backup clips recorded.

### Phase 9: Joint bid (MVP-lite)
- **Work:** joint flag (web + USSD yes/no), partner list, partner SMS + OTP confirmation, joint tag in comparison and statement.
- **Depends on:** Phase 3. **First to cut** if time runs short.

### Phase 10: Finalist sprint
- **Work:** live Applink everywhere (required by 16 Dec for finalists); Subscription and CaaS billing live; move cron to Celery + Redis + celery-beat; harden invite-abuse and fraud checks; act on Round 1 feedback; rehearse live demo; go-live checklist (applink-golive).
- **Depends on:** Phase 8 and shortlisting.

### Phase 11+: Post-hackathon roadmap
See §25.

### Cut order (if time runs short; cut from the top)
1. Joint bid → 2. Featured boost → 3. Pro+ tier (keep Free and Pro) → 4. Public notices reduced to 10 → 5. Comparative statement styling.
**Never cut:** SMS, USSD and OTP end to end; the invite loop; the sealed bid; the award with work order.

---

## 21. Testing and Quality Assurance

**CONFIRMED tooling:** backend pytest + pytest-django; frontend Playwright E2E (`webapp-testing` skill); Applink mocked via the skill's mock server or recorded fixtures; **never live Applink in tests**. Skill guidance (opt-in): `test-driven-development` for scoring, award, deadlines, charging, callback dedupe, USSD state machine.

| Area | What to test | Type |
|---|---|---|
| Scoring | Price sort; Best overall order; plain-words reason; new-seller handling | Unit |
| Sealing | No bid data before deadline for any role/API; audit log entries on views | Unit + API |
| Deadlines | Auto-unseal at deadline; snapshot equals bids at that instant; time zone (stored UTC, shown Asia/Dhaka) | Unit |
| Award | OTP required; work order fields; award/not-selected SMS queued; phone reveal | Unit + integration |
| Callback dedupe | Same `requestId` twice → one side effect; ack is fast `S1000` | Unit |
| USSD state | Each menu path; invalid input; resume after restart; TTL eviction; ASCII-only and length checks on every screen | Unit |
| Join-from-invite | Invited number jumps to the tender after join | Integration |
| Charging idempotency | `externalTrxId` persisted before call; `P1003` stays pending; notification settles; `E1850` re-entry; `E1851` abandon; no new ID on retry | Unit |
| Subscription | Register idempotent via `subscriptionStatus`; notification updates mirror; STOP → unregister; `TEMPORARY_BLOCKED` | Unit |
| Alert layer | Prefix routing; stubs log and never send; failure → fallback; quota and head-start rules | Unit |
| Invites | Caps; opt-out; only OTP-passed buyers | Unit |
| Auth | OTP rate limits; attempt cap; session issuance; no OTP re-run for login | Unit + API |
| PDFs | Statement and work order contain required fields; Bangla renders if used | Integration |
| UI | Demo path E2E: post tender → SMS alert → bid (web + USSD) → compare → award | Playwright |
| Device | Cheap Android browser; slow 3G throttling; real button phone on Banglalink in Limited Production | Manual |
| Performance | USSD callback latency well inside timeout; fan-out of a few hundred messages without blocking requests (RECOMMENDED targets) | Load (light) |
| UAT | Run the demo script with a non-team tester; Rafiq-style test: a button-phone user bids in under a minute | Manual |

Use `verification-before-completion` before claiming done on non-trivial work and `applink-review` before merging anything touching `telco/` (opt-in skills).

---

## 22. Deployment and Maintenance

| Topic | Plan | Status |
|---|---|---|
| Dev environment | Local Django + Postgres + Vite; Applink mock server; fixtures | PLANNED |
| Staging | Not specified. **RECOMMENDED:** the same VPS with a separate settings profile is acceptable for the hackathon; Applink Limited Production acts as the integration stage | UNDECIDED |
| Production | VPS with static IP (Dhaka, Singapore or Mumbai) registered with Applink; HTTPS; serves React build and Django | CONFIRMED (provider UNDECIDED) |
| Build and release | Small commits, one concern per PR, no secrets in commits (CONFIRMED conventions). CI pipeline and release tagging **RECOMMENDED** | PLANNED |
| Environment variables | `APPLINK_APP_ID`, `APPLINK_PASSWORD` (CONFIRMED names); DB URL, Django secret, allowed hosts, storage settings (RECOMMENDED). Read only in one settings module; `.env` git-ignored | CONFIRMED / RECOMMENDED |
| Migrations | Django migrations, run on deploy; back up before migrating (RECOMMENDED) | RECOMMENDED |
| Async upgrade | Cron → Celery + Redis + celery-beat in the finalist sprint | CONFIRMED sequence |
| Storage upgrade | Server disk → S3-compatible | CONFIRMED sequence |
| Monitoring | Admin stats, Applink event log, routing log (PLANNED). Error tracking, uptime checks and log aggregation tools **UNDECIDED** (RECOMMENDED: add an error tracker before the finale) | PLANNED / UNDECIDED |
| Crash reporting | Not specified | UNDECIDED |
| Go-live | Applink production approval via the go-live checklist (`applink-golive`); booklet: live APIs by 16 Dec for finalists; keep repo, URL and video accessible until the finale ends | CONFIRMED requirement |
| Maintenance | Quota reset job; session eviction; log retention (RECOMMENDED limits); dependency updates; `.agents/install-skills.sh` keeps skills pinned | PLANNED / RECOMMENDED |
| Future updates | Switch stub adapters to live by configuration; add WhatsApp/bKash adapters | PLANNED [Later] |

---
# PART VI: RISKS, STRATEGY, AND FUTURE DIRECTION

## 23. Challenges and Proposed Solutions

| # | Challenge | Why it may happen | Impact | Mitigation | Status |
|---|---|---|---|---|---|
| C1 | Very short build window (the masterplan estimated about 8 days) | Hackathon timeline | Unfinished demo | Strict MVP table and cut order; mock server from day one; reuse Django Admin | PLANNED |
| C2 | Applink approval delays | SP/app approval process | No live APIs | Build against the mock server; label anything not live "sandbox" in the video | PLANNED |
| C3 | Subscription or CaaS not available in time | Provisioning/sandbox availability | No live billing | Plan and badge logic works without billing; show sandbox; say so honestly | PLANNED |
| C4 | Applink SMS reaches only Banglalink (19.9%) | Platform constraint | ~80% of sellers get no live SMS | Web works for everyone; alert layer with bdapps and bulk-SMS adapters stubbed now, live later | CONFIRMED constraint / PLANNED fix |
| C5 | USSD sessions time out in seconds | Platform behaviour | Dropped bids | Short flows; reply immediately; defer slow work (incl. CaaS); save partial answers (~2 min TTL); resume by tender ID; join-from-invite skips steps | CONFIRMED |
| C6 | USSD cannot render Bangla script | Encoding 440 ASCII only | Copy unreadable if Bangla | ASCII / romanized copy on USSD; Bangla on SMS and web | CONFIRMED |
| C7 | Bangla SMS fits 70 characters per part | UCS-2 | Multi-part cost, truncation | Short templates with tender IDs; fallback Bangla in English letters | CONFIRMED |
| C8 | CaaS cannot finish inside USSD | Two-step OTP flow | Failed upgrades | Close with `mt-fin`, charge async, SMS the result | CONFIRMED |
| C9 | Cold start | Two-sided marketplace | Empty feed | Vendor-invite loop; seeded public notices; anchor buyers onboarded by hand | PLANNED |
| C10 | Willingness to pay unknown | No BD survey | Wrong prices | Free bidding; all prices pilot; WTP test in December; CaaS ceiling unverified | PLANNED |
| C11 | Fraud and trust | Open marketplace | Bad actors | §18 defences; honesty about remaining gaps | PLANNED |
| C12 | Live-demo network failure | Venue network | Failed live demo | Pre-recorded backup clip for every beat; hotspot on a second operator | PLANNED |
| C13 | Two codebases (React + Django) | Team split | Integration drift | Shared OpenAPI schema; one owner per side | PLANNED |
| C14 | Applink OTP API is documented for subscription activation, not per-action signing | Plan assumes OTP signs every bid/award | Rework of signing design; cost/rate limits | Confirm at mentoring; see §27 Q1 options | UNDECIDED |
| C15 | Non-Banglalink users can't use Applink OTP/CaaS/Subscription | Banglalink-only platform | Most users can't sign or pay via Applink | Decide fallback (§27 Q2) | UNDECIDED |
| C16 | Limited Production whitelisting (`E1343`) | First approval state | Demo numbers silently fail | Whitelist all demo numbers in the portal; test each | CONFIRMED (Applink) |
| C17 | Bid leaking by a poster | Human behaviour | Unfair awards | Sealed + timestamps + audit; state openly that it is not fully solvable | PLANNED |
| C18 | Number portability breaks prefix routing | Ported numbers | Wrong channel | Fallback on failure; later delivery-report based correction | RECOMMENDED |
| C19 | Competing with free Facebook/WhatsApp habits | Habit | Low adoption | Free bidding; invite loop brings existing WhatsApp vendors in one SMS | PLANNED |
| C20 | iVendorz on the web buyer side | Strong web rival | Buyer acquisition harder | Comparative statement + verified tiers + button-phone reach | PLANNED |

---

## 24. Development Priorities and MVP Scope

### 24.1 MVP (AppQuest demo): what the jury sees

| Feature | Tag | Live in demo | Mocked or stubbed |
|---|---|---|---|
| USSD join (+ join-from-invite) and USSD bid with OTP | MVP | ✅ Applink (or mock if approval late) | n/a |
| SMS alerts to matching sellers | MVP | ✅ via Applink to Banglalink | Non-Banglalink → stub adapters, visible in routing log |
| Buyer invites vendors by SMS | MVP | ✅ | Same as above |
| Bring-your-client waiver | MVP | ✅ referral code, quota not used | n/a |
| Sealed bids, auto-unseal, price sort, Best-overall toggle | MVP | ✅ | n/a |
| Comparative statement PDF | MVP | ✅ | n/a |
| Award with OTP, work-order PDF, award and not-selected SMS | MVP | ✅ | n/a |
| Completion with OTP and two-way rating | MVP | ✅ | n/a |
| Seller tiers Free/Pro/Pro+ via Applink Subscription | MVP | ✅ quota logic and plan screens | Billing live only if approved; else sandbox/mock, labelled |
| Verified+ badge and featured boost via CaaS | MVP | ✅ flow and admin | Same as above |
| Verified-reach package | MVP | ✅ pilot price shown, 3-free-tenders logic | Payment not live |
| Multi-operator routing (bdapps, bulk SMS) | MVP (design) | ✅ routing table and log | Adapters stubbed, nothing sent |
| Public tender seeding (printing, stationery, tailoring) | MVP | ✅ ~20–40 curated notices with source links | n/a |
| Joint bid flag with partner OTP | MVP-lite | ✅ | No shares or splitting |
| Verification queue (Verified, Verified+) | MVP | ✅ | Official lookup checked by hand |
| Bangla UI, seeded demo data | MVP | ✅ | Demo users labelled as demo data |

**What must exist first for a usable version (the spine):** accounts + OTP → telco core → tender posting → matching + alert layer → USSD + sealed bidding → unseal + compare → award + work order. These, plus the invite loop, are the "never cut" set.

### 24.2 Important post-MVP (0–3 months)
Multi-operator reach live (bdapps, bulk SMS); pilot (~20 buyers, 100–300 sellers); price validation (WTP test); bKash payments (verified-reach, Pro+ annual); e-GP on-ramp service; WhatsApp adapter.

### 24.3 Future enhancements (3–12 months)
RMG subcontract capacity exchange with BKMEA; buyer workflow SaaS (PO/proforma templates, vendor register, team approvals, monthly plan); working-capital referrals (partner, never lend); price-benchmark index (after ~200 bids); full joint bidding; real KYC (NID, TIN); IVR voice alerts; smarter matching and fair-price suggestions; native Android (only after web proves demand); more categories (packaging, events) and districts (Chattogram, Gazipur).

### 24.4 Optional ideas (beyond 12 months)
Escrow/milestone payments through a licensed partner **only if users ask**; government partnership for small-value public RFQs; regional expansion; public "trusted supplier" index; open API for ERP/accounting tools; MCP server exposure (mentioned only as a skill trigger: "only if we expose Kajer Dak as an MCP server (future)").

### 24.5 Explicitly out of the MVP / postponed / rejected
- **Out of MVP (postponed):** e-GP services, WhatsApp, bKash billing, buyer team SaaS, price index, IVR, native apps, automated KYC.
- **Rejected / deprecated:** see §26.3. Do not move future features into the MVP silently.

---

## 25. Future Roadmap and Scalability

### 25.1 Product evolution (PLANNED [Later] unless marked)

```mermaid
flowchart LR
    MVP["Demo MVP: SMS/USSD/OTP loop, invites, sealed bids, PDFs, plans"] --> R1["0-3 months: multi-operator live, pilot, WTP test, bKash, e-GP on-ramp, WhatsApp"]
    R1 --> R2["3-12 months: BKMEA subcontract exchange, buyer SaaS, finance referrals, price index, full joint bids, KYC, IVR, Android, more categories and districts"]
    R2 --> R3["12+ months (speculative): escrow if asked, gov small RFQs, regional expansion, trusted-supplier index, open API"]
```

*Explanation:* each stage builds on data and modules from the previous one; stage R3 items are speculative, not commitments.

### 25.2 Scalability considerations

- **Async:** cron → Celery + Redis + celery-beat for fan-out, unsealing, billing follow-up (CONFIRMED path).
- **USSD sessions:** Postgres → Redis, shared across instances (CONFIRMED path); never in process memory.
- **Storage:** disk → S3-compatible (CONFIRMED path).
- **Horizontal scaling:** all instances must egress through the provisioned static IP (static NAT or fixed-IP proxy; Applink skill guidance; RECOMMENDED to decide before choosing a host).
- **Channels:** adding operators/WhatsApp is configuration + adapter, not feature changes (PLANNED design goal).
- **Data:** structured bid prices from day one enable the price index (PLANNED).
- **Rate limits:** Applink per-second/per-day transaction limits (`E1318`/`E1319`) require throttled fan-out (CONFIRMED constraint).

### 25.3 Architectural decisions that affect growth

Module boundaries for the alert layer, plan engine and document generator; off-platform payments (no escrow licensing burden); phone-as-identity (affects multi-user businesses and masked IDs); signed award/completion records (future subcontract documentation and finance referrals, with consent).

### 25.4 Opportunities

Robi/Airtel (~30.9% base) via bdapps; GP via bulk SMS; e-GP's 166k+ registered tenderers as an on-ramp audience; RMG subcontracting (~10% of exports); finance referrals (partner models: PriyoShop with BRAC Bank).

---

# PART VII: PROJECT HANDOVER AND REFERENCE

## 26. Important Decisions and Product Rules

### 26.1 Confirmed and planned decisions (with reasons)

| # | Decision | Reason | Source | Status |
|---|---|---|---|---|
| D1 | Build Kajer Dak, a B2B tender marketplace for BD SMEs on SMS, USSD and web, for AppQuest 2.0 (Theme 3, Category 09) | Owner's chosen concept after the multi-agent debate | Conversation; deck; masterplan | CONFIRMED |
| D2 | Stack: React (Vite) + Django/DRF + PostgreSQL; Django Admin; cron first, Celery + Redis later; static-IP VPS | Team knows Python; Applink requires a fixed IP | Stack debate; masterplan v1/v2; AGENTS.md | CONFIRMED |
| D3 | Contract money stays off-platform | Avoid payment licensing/risk; asset-light | Masterplan v1/v2; AGENTS.md | CONFIRMED |
| D4 | Sealed, OTP-signed bids; auto-unseal; price default sort + Best overall | Fairness and non-repudiation | Masterplan | PLANNED |
| D5 | Category × district subscriptions (replaced the earlier "follow system") | Simpler matching that fits SMS | Debate (deck appendix) | CONFIRMED (debate outcome) |
| D6 | Integrate the competitive-analysis fixes into the masterplan with MVP vs Later split | Owner request t10u | Conversation | CONFIRMED |
| D7 | Free bidding; drop per-bid fee; seller quota tiers, Verified+, buyer reach | Per-bid fee taxed liquidity; IndiaMART model | Competitive analysis; masterplan v2 | PLANNED |
| D8 | All prices labelled "pilot prices, to be validated" | No WTP data | Masterplan v2; PRD | CONFIRMED |
| D9 | Mocked/stubbed parts labelled honestly everywhere | Credibility with judges | Masterplan v2; PRD | CONFIRMED |
| D10 | Five Applink APIs, build order SMS → USSD → OTP → Subscription → CaaS | Video must show SMS/USSD/OTP | Masterplan v1/v2 | PLANNED |
| D11 | Applink engineering rules (static IP, DB/Redis sessions, fast ack, dedupe, 70-char SMS, consent, P1003 pending, CaaS not in USSD, ASCII USSD) | Platform constraints | Stack debate; PRD fact-check; Applink skill | CONFIRMED |
| D12 | No day-by-day build plan in project documents | Owner instruction t11u | Conversation | CONFIRMED |
| D13 | Install skill packs (ponytail, Agent Reach, agent skills, Anthropic skills, Superpowers, Karpathy) into the project | Owner request t12u/t13u | Conversation | CONFIRMED (done) |
| D14 | Skills are opt-in, used only when a task needs them | Owner instruction t14u | Conversation; AGENTS.md; memory | CONFIRMED |
| D15 | Fact-check documents against sources rather than memory alone | Owner instruction t16u | Conversation | CONFIRMED |
| D16 | VendorNest is the final product name. Kajer Dak and Tendaak were working names only | Team decision after the master context | Owner, Nov 2026 | CONFIRMED |
| D17 | First focus Dhaka + Narayanganj; printing/stationery, packaging, tailoring (signage for pilot) | Demand evidence and hero persona | Masterplan; analysis | PLANNED |
| D18 | Public notices seeded with source credit, no bidding | Day-one content without misrepresentation | Masterplan v1/v2 | PLANNED |
| D19 | Verified+ official lookup is manual | No API; honesty | Masterplan v2 | PLANNED |
| D20 | Native Android only after web proves demand | Focus | Debate; masterplan | CONFIRMED (deferral) |

### 26.2 UI/UX rules
Bangla first (web, SMS); USSD ASCII; weak-data design; ≤ 3 taps; ৳ and local dates, no "RFQ"; trust chips everywhere; honesty labels; deck palette (forest/teal/marigold) and Hind Siliguri.

### 26.3 Rejected alternatives and negative requirements (do NOT reintroduce)

| Item | Status | Why / replaced by |
|---|---|---|
| Next.js + Supabase stack | DEPRECATED | Vercel/serverless complicates the fixed IP |
| Laravel stack | DEPRECATED | Team doesn't know PHP |
| "React / Next.js" web and "Node or Python" backend (deck architecture slide) | DEPRECATED | Superseded by D2 |
| Serverless/Vercel hosting | Rejected | `E1303` without provisioned static IP |
| USSD sessions in process memory | Rejected | Break on restart/scale |
| Per-bid CaaS fee / "token bid fee against spam" | DEPRECATED (v1, deck) | Replaced by quotas, moderation and paid trust/reach |
| "৳[TBD]" placeholder prices | DEPRECATED | Replaced by pilot prices |
| Bangla script on USSD (deck mockups) | DEPRECATED | ASCII only |
| "Two-minute USSD timeout" | DEPRECATED | Live timeout is seconds; ~2 min is store TTL |
| Treating `P1003` as paid / as a generic pending code | DEPRECATED | It is CaaS OTP-sent Partial; settle on charging notification |
| Charging inside a USSD session | Rejected | Close with `mt-fin`, charge async |
| Polls | Rejected (debate) | Not core |
| Follow system | Rejected (debate) | Replaced by category × district subscriptions |
| Chat | Rejected (debate) | Not core |
| Native app (for now) | Postponed | Web + USSD first |
| Escrow (for now) | Postponed | Off-platform payments; only if users ask later |
| "Any B2B contract" vague scope | Rejected (debate) | Focused verticals |
| Contract money on platform | Rejected | D3 |
| Kajer Dak lending money | Rejected | Partner referrals only |
| Day-by-day build plan | Rejected (t11u) | Dependency-ordered phases |
| Always-on skills / using-superpowers / ponytail session-wide mode | Rejected (t14u) | Opt-in |
| Names that are real words or clash (Daakto, Kaazly, Kajzo, Bidbari, Daakzo, Kajbid, and the 20 names already registered as .com) | Rejected | Naming brief: coined, ownable |
| Public notices biddable on platform | Rejected | Accuracy and honesty |
| Copying/modifying/committing the Applink skill | Prohibited | Proprietary licence |
| Live Applink in automated tests | Prohibited | Use mock/fixtures |
| Credentials in code, logs, frontend or git; browser calling Applink | Prohibited | Security |
| Float for money | Prohibited | Integer poisha or Decimal |
| Claiming government verification beyond what was checked | Prohibited | Honest badges |

### 26.4 Changes from earlier versions (v1 → v2 → PRD)

| Earlier | Now |
|---|---|
| Single "Verified" badge | Basic / Verified / Verified+ |
| Paid alert plan (single) | Free / Pro / Pro+ with quotas and 30-min early alerts |
| CaaS per-bid fee + featured boost | Verified+ + featured boost via CaaS; per-bid fee dropped |
| Prices ৳[TBD] | Pilot prices, to be validated |
| No buyer revenue | Featured boost; verified-reach package |
| No documents | Comparative statement + work-order PDFs |
| Group bids as future | Joint-bid flag (MVP-lite) |
| Reach "may be Banglalink-only, confirm" | Confirmed Banglalink-only; alert layer with stubs |
| Phase 2 sprint 6–16 Dec (v1) | v2 says "Dec, before the finale"; booklet still requires production-ready live APIs by 16 Dec |
| USSD timeout ~2 min (v1/v2) | Seconds; ~2 min = store TTL (PRD) |
| Bangla default for SMS **and USSD** (v1) | USSD ASCII only (PRD) |
| e-GP count 143,374 | 166,549 live on 22 Nov 2026 (PRD) |
| Alltender ৳6,000 | ৳6,000 and ৳10,000 both listed (PRD) |

---

## 27. Open Decisions and Unresolved Questions

"Can proceed?" says whether development can continue before the decision.

| ID | Question | Why it matters | Affects | Can proceed? |
|---|---|---|---|---|
| Q1 | **Can the Applink OTP API be used to sign each bid, award, completion and partner confirmation?** The pinned skill documents `/otp/request` + `/otp/verify` as the flow that *activates an Applink subscription* from a web/app form (success returns `subscriptionStatus: REGISTERED`), and warns OTP/Subscription/CaaS are transactions, not a login API, each run sending real SMS and counting against limits. Options: (a) confirm with Applink at mentoring that repeated OTP use is allowed; (b) generate an app-side one-time code and deliver it via Applink SMS; (c) use Applink OTP only at sign-up and a different confirmation for actions. **Conflict not resolved by any decision** | Core "OTP-signed" promise; Applink-integration story; cost | telco, accounts, bids, USSD flows | Yes, behind a signing interface; decide before Phase 3 completes |
| Q2 | **How do non-Banglalink users sign up, sign and pay?** Applink SMS/OTP/CaaS/Subscription work on Banglalink only (19.9%); the web is "for everyone", but OTP and payments are not | Most sellers and buyers are on other operators | F1, F9, F15–F17, alert layer | Demo yes (Banglalink demo phones); product no |
| Q3 | Can Applink MT SMS reach numbers that have not subscribed to the app (invites, alerts)? `tel:all` targets the subscribed base; Limited Production only reaches whitelisted numbers | Invite loop and alerts to fresh vendors | F5, F7 | Demo yes with whitelisted numbers; verify at mentoring |
| Q4 | How do two paid tiers (Pro ~৳30, Pro+ ~৳99) map onto Applink Subscription, whose register call has no plan/amount parameter (amount and frequency are provisioning-level)? Separate Applink apps per tier? Pro+ via CaaS? Daily vs weekly vs monthly frequency? | Plan engine design | F15, telco | Yes (plan logic works without billing) |
| Q5 | `subscriberId` may be masked by Applink; the plan uses phone as the main identity, derives operator from prefix and reveals numbers at award | Identity model | accounts, notifications, F13 | Yes; check app masking setting |
| Q6 | USSD copy: romanized Bangla or English? "Tk" for ৳. **Bid price unit: per piece (deck mock "৳/pc", "৳320/পিস") or total (masterplan "Confirm ৳X")?** | Copy, scoring, PDFs | F9, F11, F12, U5 | Copy yes; price unit must be decided before bids are stored |
| Q7 | How OTP entry fits a USSD session that times out in seconds (OTP arrives by SMS while the session waits?). Enter in the same session, a new session, or reply by SMS? | Bid signing on button phones | F3, F9, Q1 | Partially; prototype on Limited Production |
| Q8 | **Bring-your-client waiver semantics.** Bidding is free and never consumes quota, quotas are weekly alert quotas, yet the waiver says bids "don't use up their monthly quota". What is waived: alerts for that buyer's tenders (beyond quota)? Something else? | F6 has no effect as written | F6, F7, Bid.quota_waived | Yes; decide before Phase 6 |
| Q9 | Weighted score: exact weights and normalisation (only order is fixed: price, then delivery, rating, verification, completed jobs); handling of new sellers | Ranking fairness; tests | F11 | Yes with placeholder weights |
| Q10 | Pro/Pro+ weekly quota numbers; what happens to matches beyond quota; week boundary/reset time; Pro+ "priority listing" meaning | Quota engine | F7, F15 | Yes |
| Q11 | Invite caps (per tender, per day) and upload format | Abuse prevention | F5 | Yes |
| Q12 | Featured boost price; definition of anchor buyer and count (~20 in analysis); neighbouring-district map | Pricing and logic | F17, F18 | Yes |
| Q13 | Applink CaaS amount ceiling (unpublished; confirm at mentoring) → Verified+ price within ৳49–199 | Pricing | F16 | Yes |
| Q14 | Alltender anchor: ৳6,000 (price-and-payment page) vs ৳10,000 (publishing page) | Proposal credibility | Business viability text | Yes; cite both |
| Q15 | **Which document is canonical.** `AGENTS.md` names `masterplan.md` the source of truth, but `masterplan.md` still has pre-fact-check statements (P1003 wording, USSD timeout, Bangla on USSD, e-GP figure). The owner was asked whether to apply the PRD fixes to the masterplan; no answer yet. RECOMMENDED: treat this document as primary and update `AGENTS.md`'s pointer when the owner agrees | Agents may follow outdated rules | All | Yes; developers follow this document |
| Q16 | ~~Adopt Tendaak?~~ **Resolved: the product name is VendorNest.** | Branding | UI, proposal | Done |
| Q17 | Did "agent skill" mean addyosmani/agent-skills (installed) or Vercel's agent-skills? | Tooling only | `.agents/` | Yes |
| Q18 | The pitch deck is outdated (token bid fee, Next.js/Node, Bangla USSD, ৳[TBD], "[add survey result]", team placeholders). Update it? | Pitch consistency | Deck, proposal | Yes |
| Q19 | Team name, track (Community & Industry vs Inter-University), contact details (placeholders) | Submission | Proposal | Yes |
| Q20 | Do seeded public notices trigger SMS alerts and count against quota? | Alert cost and quota | F7, F19 | Yes |
| Q21 | What sellers see after unsealing (own status only vs rank vs others' prices)? | Fairness, privacy | F11, S8 | Yes; default own status only (RECOMMENDED) |
| Q22 | Can admins read sealed bid contents before the deadline (DB/admin access)? | "Nobody" sees bids early | Admin, security | Yes; RECOMMENDED hide in admin + audit |
| Q23 | Is the sealed bid **count** shown before the deadline (deck shows "5 bids sealed")? | Information leakage vs reassurance | B13 | Yes |
| Q24 | Tender edits after bids; cancellation with bids (notify?); zero bids at deadline; winner declines; completion timeout; whether the award SMS's confirmation code (deck) requires winner acceptance | Edge-case behaviour | F4, F13, F14 | Yes |
| Q25 | Moderation before or after publication? | Time-to-alert vs safety | F4, admin | Yes |
| Q26 | Public visibility of tender pages to guests (SEO) | Growth, privacy | Web, routing | Yes |
| Q27 | Refund policy if Verified+ is paid but review fails; downgrade on `TEMPORARY_BLOCKED` | Billing fairness | F15, F16 | Yes |
| Q28 | Full category and district lists | USSD menus, matching | F3, F7 | Yes with launch lists |
| Q29 | Technical picks: PDF library, PDF language (bn/en), web auth mechanism (cookie vs token), React i18n library, OpenAPI tooling, hosting provider, error tracker | Implementation | §14, §22 | Yes |
| Q30 | Deadline reminders: audience, timing, text | Notifications | F21 | Yes |
| Q31 | Data retention and Bangladesh data-protection review | Compliance | §18 | Yes for demo |
| Q32 | Real USSD code (deck uses `*XXX#` placeholder) and SMS shortcode/keyword (MO STOP replies need a provisioned keyword) | Copy, SMS templates, opt-out | F5, F7, F15 | Yes with placeholders |
| Q33 | Add Django apps beyond the six in AGENTS.md (e.g. `plans`, `documents`) or fold them into existing apps? | Code layout | §19 | Yes |
| Q34 | Joint-bid partners: must they be registered sellers? Behaviour if a partner never confirms | F10 | bids | Yes |
| Q35 | User `role` values within a business | Multi-user | accounts | Yes |
| Q36 | Performance targets (none set) | NFR testing | §10.3 | Yes |

---

## 28. Glossary and Technical Terminology

| Term | Meaning |
|---|---|
| Kajer Dak (কাজের ডাক) | "The call for work"; working product name |
| Tendaak | Proposed coined brand name (tender + daak); not adopted |
| Applink | hSenid Mobile's telco API platform on Banglalink (SMS, USSD, OTP, Subscription, CaaS) |
| AppQuest 2.0 | The Applink Innovation Hackathon this project is entered in |
| SP account | Applink service-provider account; needs approval before app approval |
| Limited Production | First Applink approval state; only whitelisted numbers work (`E1343` otherwise) |
| MSISDN / `tel:` address | A mobile number in `tel:8801…` format |
| `subscriberId` | Applink's identifier for a user's number; may be masked; treat as opaque |
| MT / MO | Mobile-terminated (app → user) / mobile-originated (user → app) messages |
| DLR | Delivery report callback for an MT SMS |
| USSD | Session-based menu service dialled with a code like `*XXX#`; works on any phone, no data |
| `mo-init`, `mo-cont`, `mt-cont`, `mt-fin` | USSD operations: session start, user reply, app's next screen (keep open), app's final screen (close) |
| Encoding `440` | Applink USSD plain-ASCII encoding |
| UCS-2 / GSM-7 | SMS encodings: Bangla uses UCS-2 (70 chars per part); Latin GSM-7 (160) |
| CaaS | Charging as a Service: one-off charges to a mobile account, via a two-step OTP flow |
| `P1003` | CaaS OTP-generation response: Partial, OTP sent, **not paid** |
| `requestCorrelator` | CaaS reference returned by `/caas/direct/debit`, used in `/caas/otp/verify` |
| `externalTrxId` | Our unique ID for a CaaS charge, persisted before calling Applink; dedupe key |
| Charging notification | Applink callback that settles a CaaS charge (source of truth) |
| Subscription notification | Applink callback when a subscription changes (incl. STOP, failed renewal) |
| `S1000` | Applink success status; also the required callback acknowledgement |
| `E1303` | Request from an IP not provisioned for the app |
| `E1343` | Number not whitelisted (Limited Production) |
| Static egress IP | Fixed outbound IP registered with Applink |
| bdapps | Robi's developer platform (Robi/Airtel numbers) |
| Bulk SMS | Aggregator SMS (e.g. Alpha SMS) across operators |
| Tender / RFQ | A buyer's request for bids (UI avoids the word "RFQ") |
| Short ID | Human tender ID like T104, fits SMS and USSD |
| Sealed bid | A bid nobody can see until the deadline |
| OTP-signed | Confirmed with a one-time password, timestamped for non-repudiation |
| Unseal / opening snapshot | Automatic reveal at deadline; stored copy of all bids at that moment |
| Best overall | Weighted ranking (price first, then delivery, rating, verification, completed jobs) |
| Comparative statement | Printable table of all bids, the document committees require |
| Work order | Award document with reference number |
| Joint bid | A bid by a lead unit with 2–5 partner units confirmed by OTP |
| Vendor invite | Buyer-sent SMS inviting an existing vendor to bid |
| Join-from-invite | First USSD session joins the invitee and opens the invited tender |
| Bring-your-client waiver | Quota benefit for sellers who refer a buyer |
| Category × district | The matching key sellers follow |
| Free / Pro / Pro+ | Seller plans (pilot prices ৳0 / ~৳30 / ~৳99 a month equivalent) |
| Basic / Verified / Verified+ | Verification levels (OTP / licence reviewed / + official lookup, paid) |
| Featured boost | Buyer CaaS purchase: neighbouring districts + pinned |
| Verified-reach package | Alert every Verified seller in a category within 24 h (৳1,500–3,000 pilot after 3 free tenders) |
| Anchor buyer | Early hand-onboarded buyer receiving free verified-reach tenders |
| Alert-channel layer | Internal send service with adapters and operator-prefix routing |
| Stub adapter | Adapter that logs "would send via …" and sends nothing |
| e-GP / BPPA | Bangladesh government e-procurement system / its authority |
| e-Trade License lookup | Official licence verification page used manually for Verified+ |
| PPR 2025 | Public Procurement Rules 2025 (e-GP mandatory from 28 Sep 2025) |
| BKMEA / BGMEA | Knitwear / garment manufacturers' associations |
| WTP | Willingness to pay |
| Poisha | 1/100 of a taka; money stored as integer poisha or Decimal |
| DRF | Django REST Framework |
| OpenAPI | Shared API schema between web and backend |
| Opt-in skills | AI-agent skills loaded only when a task matches their trigger |

---

## 29. Final Project Summary

**What we are building.** Kajer Dak, a sealed-bid B2B tender marketplace for Bangladesh that pushes private tenders to small suppliers by Bangla SMS and lets them bid from any phone over USSD (or on the web), while buyers invite their existing vendors and award from a documented, fair comparison. Working name Kajer Dak; Tendaak proposed, not adopted.

**Who it is for.** Small and micro suppliers (tailoring, printing, signage, packaging; Dhaka and Narayanganj first), many without smartphones or data (hero: Rafiq); buyers such as schools, NGOs, clinics, event companies and RMG factories (Nasrin); a small admin team.

**Core functionality.** Phone + OTP accounts that can buy and sell; category × district matching with quota-based SMS alerts; buyer vendor invites with join-from-invite; sealed, OTP-signed bids by USSD or web; automatic unsealing, price sort and Best-overall ranking; comparative statement and work-order PDFs; award and not-selected SMS; OTP completion and two-way ratings; Basic/Verified/Verified+ trust levels; Free/Pro/Pro+ plans via Applink Subscription; Verified+ and featured boost via Applink CaaS; verified-reach package (free for anchors); seeded public notices; admin queue and logs.

**Main technical architecture.** React (Vite) web + Django/DRF + PostgreSQL on a VPS with a static, Applink-provisioned IP; Django apps `accounts`, `tenders`, `bids`, `telco`, `notifications`, `ratings`; all Applink traffic in `telco` with fast-ack, deduplicated callbacks, server-side USSD sessions and consent-first, notification-settled charging; a pluggable alert-channel layer (Applink live, bdapps and bulk SMS stubbed); cron first, Celery + Redis later; pytest + Playwright with Applink mocked.

**Most important design principles.** Bangla first on web and SMS, ASCII on USSD; weak-data, three-tap screens; trust signals beside every name; honesty labels for stubs, sandbox and pilot prices; the deck's forest/teal/marigold palette with Hind Siliguri.

**MVP scope.** Everything in §24.1, with joint bid as MVP-lite. Never cut: SMS, USSD and OTP end to end; the invite loop; the sealed bid; award with work order. Cut order: joint bid → boost → Pro+ → public notices to 10 → statement styling.

**Development priorities.** Foundations and Applink approvals → accounts and telco core → tenders, matching and alert layer → USSD and bidding → unseal, compare, award, documents → completion → growth loops and monetisation → demo hardening → finalist sprint with live APIs. No dated schedule by design.

**Major unresolved decisions.** Whether Applink OTP can sign every action (Q1); how non-Banglalink users sign and pay (Q2); whether Applink SMS reaches non-subscribers (Q3); mapping Pro/Pro+ onto Applink Subscription (Q4); bid price unit (Q6); what the bring-your-client waiver actually waives (Q8); scoring weights (Q9); quota numbers (Q10); which document is canonical now that the masterplan lags the PRD (Q15); the product name is VendorNest (Q16, resolved).

---

## Appendix A. Sources

**Internal:** `masterplan.md` (v2, 22 Nov 2026); `masterplan-v1.md`; `PRD.md` (fact-checked 22 Nov 2026); `competitive-strategy.xml` (55 numbered sources); `AGENTS.md`; `.agents/SKILLS.md`; `.agents/skills.lock.md`; pitch deck `/workspace/kajer-dak-deck/` (`index.html`, `mobile.html`, `src/style.css`, `src/slides*.html`); AppQuest 2.0 delegate booklet text (`/workspace/comp.txt`); recorded owner decisions t10u–t17u.

**Applink technical:** official portal [docs](https://dev.applink.com.bd/docs), [APIs overview](https://dev.applink.com.bd/apis), [SMS](https://dev.applink.com.bd/docs/sms), [CaaS](https://dev.applink.com.bd/docs/caas), [status codes](https://dev.applink.com.bd/docs/status-codes), [pricing](https://dev.applink.com.bd/pricing); pinned Applink-as-a-Skill repo commit `3f3a672f` ([GitHub](https://github.com/hSenidMobileCPaaS/Applink-as-a-Skill)): `SKILL.md`, `catalog/applink-api.json`, `references/02-sms.md`, `03-ussd.md`, `04-subscription.md`, `05-caas.md`, `07-callbacks.md`, `08-status-codes.md`, `10-production-checklist.md`, `12-implementation-playbook.md`. Support: support@applink.com.bd.

**Market and competitor pricing (as listed in the PRD):** Banglalink 38.07M / 19.9% ([BSS, 12 Nov 2026](https://www.bssnews.net/special-stories/445124); [telecom.imtiazkarim.com](https://telecom.imtiazkarim.com/operators/banglalink/)); Economic Census 2024 ([TBS, 7 Apr 2026](https://www.tbsnews.net/economy/micro-cottage-industries-lead-50-surge-economic-units-bbs-1404846)); household mobile/smartphone ([TBS, 18 Dec 2025](https://www.tbsnews.net/bangladesh/989-households-now-use-mobile-phones-bbs-1312771)); e-GP ([TBS, 9 Dec 2025](https://www.tbsnews.net/bangladesh/e-gp-system-sees-record-surge-tenders-registrations-bppa-1305721); [RegistrationDetails](https://eprocure.gov.bd/RegistrationDetails.jsp); [FAQ](https://eprocure.gov.bd/FAQ.jsp); [RegistrationSteps](https://eprocure.gov.bd/RegistrationSteps.jsp)); [TenderBazar](https://www.tenderbazar.com/) and [Tariff](https://www.tenderbazar.com/Tariff/); [Tender Bangladesh](https://www.tenderbangladesh.com/price-page); Alltender [price_and_payment](https://alltender.com/price_and_payment) and [tender_publishing](https://alltender.com/tender_publishing); [Robi bdapps pricing](https://dev.bdapps.com/pricing.php); bulk SMS [sms.bd](https://sms.bd/Pricing/), [alpha.net.bd](https://www.alpha.net.bd/SMS/); Facebook pages ([TBS, 29 Jul 2024](https://www.tbsnews.net/economy/facebook-restriction-keeps-f-commerce-entrepreneurs-bay-905416)); RMG subcontract share ([TBS, 27 Aug 2025](https://www.tbsnews.net/economy/rmg/apparel-sub-contractors-now-get-pie-export-incentives-1221556)); [e-Trade License lookup](https://www.etradelicense.gov.bd/ULicVerify). Other competitor sources (iVendorz, Threadwel, Sopra, IndiaMART, Upwork and more) are in `competitive-strategy.xml` and were not all re-opened.

**Unverified items carried from the PRD:** Applink CaaS amount ceiling; trademarks for the proposed names; current domain availability; Alltender's single current price; iVendorz terms date (not re-opened); competitor pricing marked n/p.

---

## Appendix B. Demo-day script and 2-minute video cut

**Props:** a Banglalink button phone (seller), a laptop with the buyer dashboard projected, a second phone/screen showing the SMS inbox and admin routing log. **Backup:** pre-recorded clip of every step; hotspot on a second operator.

| Time | Beat | What the jury sees |
|---|---|---|
| 0:00–0:30 | The problem | Rafiq, 6 machines in Narayanganj, no data; ~a quarter of households have no smartphone; tender sites push notices one way |
| 0:30–1:15 | Buyer posts and invites | Nasrin posts **T104: 2,000 school shirts**; SMS preview fits 70 Bangla characters; pastes 3 vendor numbers; routing log shows Banglalink → Applink (live) and a GP number → bulk SMS (stub, labelled) |
| 1:15–2:15 | Button phone: join and sealed bid | Invite SMS arrives; Rafiq dials USSD; joined in 4 steps and dropped into T104; enters price, days, quantity; "Joint bid" with 1 partner; OTP; "Sealed until 4:00 PM" |
| 2:15–2:45 | Monetisation in 30 seconds | USSD My plan → Upgrade to Pro (Subscription); web Verified+ (CaaS); pilot prices labelled "to be validated"; bidding stays free |
| 2:45–3:30 | Unseal and compare | Admin fast-forwards the demo clock; bids unlock; price sort → Best overall with reasons; tags Invited, Joint bid: 2 units, Verified+; download comparative statement |
| 3:30–4:00 | Award and paper trail | Award with OTP; work-order PDF; award SMS on the button phone; others get not-selected |
| 4:00–4:20 | Completion and rating | Both confirm by OTP and rate; profile shows 1 completed job, 5★ |
| 4:20–5:00 | Why we win, what's next | Five Applink APIs; no BD competitor found offers USSD bidding; roadmap: multi-operator, e-GP on-ramp, BKMEA exchange; tagline |

**2-minute video (submission):** problem 10s; post and invite 20s; USSD join and bid with OTP 35s; unseal, compare and statement 25s; award, work order and SMS 20s; plans, Verified+ and why we win 10s. Must visibly show Applink SMS, USSD and OTP working. English voice-over with burned-in English subtitles for Bangla screens (deck appendix). Note: the USSD scenes must use ASCII menus (§11.5), not the deck's Bangla mockups.

---

## Appendix C. Naming shortlist

**Status: PROPOSED.** Checks were run on 22 Nov 2026.

Brief: a coined name (not a real English or Bangla word), short, easy in Bangla and English, unique enough to rank in search. `.com` checked via Verisign RDAP; `.com.bd`/`.bd` via DNS (NXDOMAIN ≠ guaranteed available; confirm on BTCL); trademarks **not verified** (DPDT not checkable online).

| Name | Say it | Origin | Notes |
|---|---|---|---|
| **Tendaak** ⭐ top pick | TEN-daak (টেনডাক) | tender + daak: "the tender calls you" | 7 letters; .com not registered (RDAP 404); no .bd delegation; no brand found |
| Kajodaak (runner-up) | KA-jo-daak | contraction of kajer daak | Keeps heritage; 8 letters |
| Bidaak | bi-DAAK | bid + daak | Minor unrelated hits abroad |
| Dakbid | DAAK-bid | daak + bid | Defunct DakBid.com history |
| Kajeeo | ka-JEE-o | from kaj (work) | Meaning less obvious |
| Tendoka | ten-DO-ka | tender + Bangla-sounding ending | Fictional character surname only |
| Bidraa | BID-raa | bid + -ra (plural: "the bidders") | Easy to mistype |

**Next steps before adopting (owner's call):** register `tendaak.com` and `tendaak.com.bd` the same day; grab social handles; search the DPDT trademark journal; use "Tendaak (formerly Kajer Dak)" in the proposal only if the team agrees before 30 Nov, otherwise keep Kajer Dak for the competition and rebrand afterwards.

---

*End of MASTER_PROJECT_CONTEXT.md. Prepared 22 Nov 2026 (Asia/Dhaka) for Team [Name], AppQuest 2.0. This document contains no day-by-day build plan and no application source code.*
