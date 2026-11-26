# Kajer Dak (কাজের ডাক): Product Requirements Document

> **Tenders that find you, even on a button phone.**
> টেন্ডার আসবে আপনার কাছে, বাটন ফোনেও।

**Product:** a B2B tender and bidding platform for Bangladesh SMEs, entered in AppQuest 2.0 (Applink by hSenid Mobile / Banglalink). **Submission:** 30 Nov 2026, 11:59 PM BST. Round 1 is 1 to 4 Dec; the finale (live demo) is in Dec 2026.

**Competition fit:** Theme 3, Next-Gen Commerce & Industrial Automation, in Category 09, Industry 4.0 & Supply Chain Logistics.

**Working name:** Kajer Dak. **Proposed brand name:** *Tendaak* (top pick). Other coined candidates with a free `.com` on the 22 Nov 2026 masterplan check: Kajodaak (runner-up), Kajeeo, Bidaak, Dakbid, Tendoka, Bidraa. Trademarks were not checked (**unverified**); the team should confirm on BTCL and in the DPDT journal before adopting a name. Domain availability was not re-checked on this pass. Nothing has been renamed yet. Use "Tendaak (formerly Kajer Dak)" in the proposal only if the team agrees before 30 Nov; otherwise keep Kajer Dak for the competition.

This document is a product-facing restatement of `masterplan.md` (v2, 22 Nov 2026), checked against `competitive-strategy.xml` and `AGENTS.md`. Features, pilot prices and product rules come from the masterplan and are not new inventions. **Facts, figures and Applink technical rules were re-checked on 22 Nov 2026 (Asia/Dhaka)** against the official AppLink developer portal, the pinned Applink-as-a-Skill repo (commit `3f3a672f`), and the live pages listed in [section 8](#8-sources). Mocked or stubbed parts are labelled honestly. All product prices are **pilot prices, to be validated**. Where a live page now differs, or a claim could not be confirmed, that is marked below.

---

## 1. Short description

Kajer Dak is a B2B tender and bidding marketplace for Bangladesh. Businesses post private contracts — for example 5,000 custom shirts, district signboards or event printing — and matching small suppliers get an SMS alert and can bid from any phone: through a USSD menu on a button phone, or on the website. Buyers can also invite the vendors they already use by SMS, so every tender can start with real supply. Bids stay sealed until the deadline, are OTP-signed, and open into a comparative statement and a work-order PDF the buyer can award from. Contract payments stay off-platform; the product earns from seller alert-quota tiers, a paid Verified+ badge and buyer reach packages, billed (where live) through Applink Subscription and CaaS (Charging as a Service).

---

## 2. Problem it solves

Private, small and local B2B work in Bangladesh is scattered across newspaper ads, Facebook groups, WhatsApp and personal contacts. Small suppliers — especially Bangla-first ones with little or no data — miss the work. Buyers get too few bids and cannot easily judge who is trustworthy. Existing tender sites mostly push public notices one way. Newer sourcing platforms are web or smartphone only.

**Market facts** (originally compiled in `competitive-strategy.xml` on 22 Nov 2026; re-checked the same day against the live or published sources in section 8):

| Fact | Figure | Why it matters | Verification (22 Nov 2026, Asia/Dhaka) |
|---|---|---|---|
| Economic units in Bangladesh (Economic Census 2024) | 1.17 crore units: 56.67% micro, 38.74% cottage, 4.20% small. Dhaka division holds 27.08% | The addressable base is micro and cottage suppliers, not only formal factories | **Re-verified** via The Business Standard (7 Apr 2026), citing the BBS Economic Census 2024 final report |
| Household connectivity (BBS, Jul–Sep 2025) | 98.9% of households have a mobile phone; 72.4% have a smartphone | Roughly a quarter of households have no smartphone — the USSD/SMS audience, and the hero path for Rafiq | **Re-verified** via The Business Standard (18 Dec 2025), citing the BBS ICT Access and Use Survey 2025–26, 1st quarter (Jul–Sep 2025) |
| Applink SMS reach | Banglalink had 38.07M active subscriptions, a **19.9% share** of 191.39M (Sep 2026). The AppLink SMS API is two-way messaging to **Banglalink subscribers** on Banglalink's network | Alerts sent through Applink alone would miss about 80% of mobile subscriptions. This is a stated product constraint, not a hidden gap | **Re-verified:** 38.07M and the 19.9% share from BTRC figures reported by BSS (12 Nov 2026) and telecom.imtiazkarim.com (BTRC tables published 10 Nov 2026). Banglalink-only reach from the official AppLink portal ("Two-way messaging to every Banglalink subscriber") |
| Public demand in the launch verticals | TenderBazar's live counter on 22 Nov 2026: **266** live "Office Stationeries/Printing Materials" tenders, **115** "Printing/Packaging/Publication Works", and **2** "Tailoring/Dress Making/Sewing Works". Site totals: 3,568 new live tenders and 5,495 total published | There is already public demand to seed the feed on day one, especially in printing and stationery | **Re-verified** on https://www.tenderbazar.com/ (page last updated 22 Nov 2026, 12:08 pm BST). The same category totals were still showing |
| Incumbent paid-alert habit | Tender aggregators charge around **৳1,000/month**. TenderBazar: ৳1,000 + 5% VAT/month, plus a **৳200/month** SMS add-on per number. Tender Bangladesh runs from ৳99 for 7 days up to ৳12,000 for 730 days. Alltender's price-and-payment page lists buyer publishing at **৳6,000 per tender notice**; its dedicated publishing page lists **৳10,000** for a single tender (see note) | People already pay for alerts and for publishing notices, but none of these sites lets users bid on the platform, offers USSD, carries private B2B tenders, or has ratings or verification | **Re-verified** on each site's pricing page, 22 Nov 2026. **Alltender publishes two prices:** ৳6,000 on [price_and_payment](https://alltender.com/price_and_payment) (the source the competitive analysis used) and ৳10,000 on [tender_publishing](https://alltender.com/tender_publishing). The plan's buyer-reach anchor used ৳6,000; treat the single current price as **unresolved on Alltender's own site** |
| Closest web analogue | **iVendorz.com** (Dhaka; terms effective 15 Oct 2026): structured RFQs to licence-verified vendors and a side-by-side comparative statement; free for buyers; web-only | A serious buyer-side rival, but its site mentions nothing about SMS, USSD, Bangla or micro-units | Taken from `competitive-strategy.xml` (sites [1]–[3]). Terms date was not re-opened on this pass |
| Informal incumbent | Over **5 lakh** Bangladeshi business pages on Facebook; Narayanganj knit units still post "looking for sub-contract order"; construction procurement still runs on phone calls and WhatsApp | The real competitor is free and habitual. Kajer Dak has to be easier than a Facebook post for people without data | **5 lakh re-verified** in The Business Standard (29 Jul 2024), citing e-CAB estimates (2–2.5 lakh F-commerce pages; about 60,000 with regular sales). That source is from 2024; no newer official count was found on this pass. The LinkedIn subcontract posts and ProQ/Daily Star construction quote are from the competitive analysis and were not re-opened |
| Public e-GP | **143,374** registered tenderers as of November 2025 (BPPA). Registration costs Tk 5,000 (annual renewal Tk 2,000) for national tenderers, needs documents attested by a Class-I government official and sent to BPPA by post or courier, and was adding 200 to 300 new registrations a day after PPR 2025 (in force 28 Sep 2025) | e-GP is a habit-former for sealed bidding, but it only carries public tenders. It is a later on-ramp opportunity, not a direct rival for private SME work | **Nov 2025 count re-verified** via The Business Standard (9 Dec 2025), citing BPPA. **Fees and the Class-I / post-or-courier step re-verified** on the official e-GP FAQ and RegistrationSteps pages. **Live update (this check):** e-GP RegistrationDetails showed **166,549** registered tenderers/consultants (166,202 national + 347 international) on 22 Nov 2026, plus 3,698 individual consultants |
| RMG overflow | Subcontracted factories make roughly **10%** of RMG exports (BGMEA, Aug 2025) | A later vertical (BKMEA partnership), not the demo's first focus | **Re-verified** via The Business Standard (27 Aug 2025), citing BGMEA |

**One-line position:** the only sealed-bid B2B tender marketplace in Bangladesh that works on a button phone, and buyers bring their own vendors. No Bangladeshi competitor found in the 22 Nov 2026 research offers USSD bidding.

---

## 3. How it solves it

Kajer Dak puts the tender on the supplier's phone and gives the buyer a fair, documentable way to choose.

1. **SMS + USSD + web, with Applink at the centre.** Matching sellers get a short Bangla SMS (tender ID plus the USSD code; Bangla is UCS-2, so budget **70 characters per SMS part**). A button-phone seller dials USSD, joins in about 30 seconds, and places a sealed, OTP-signed bid. **USSD menus are plain ASCII only** (Applink encoding `440`): no Bangla script, no emoji. Bangla on USSD has to be written in English letters. Buyers and sellers who have data use the website for posting, comparison, profiles and documents. Five Applink APIs do jobs the product cannot work without: **SMS**, **USSD**, **OTP**, **Subscription** and **CaaS** (Charging as a Service).
2. **The buyer-invites-vendors loop.** On the post form, a buyer pastes or uploads the phone numbers of vendors they already use. Each one gets a short Bangla SMS invite. An invited vendor's first USSD session joins them *and* opens that tender's bid flow, so their first contact is a real job. Invited vendors are tagged "Invited by buyer" in the comparison. This is how the product recruits supply instead of waiting for a cold marketplace to fill.
3. **Bring-your-client waiver.** If a seller brings a buyer (the buyer signs up through the seller's referral link or code), that seller's bids on that buyer's tenders do not use up their monthly quota. The idea follows Upwork's reduced fee on Direct Contracts.
4. **Sealed, comparable, documentable awards.** Nobody, including the buyer, sees any bid until the deadline. Bids unlock automatically, sort by price (or a "Best overall" weighted score), and export as a comparative-statement PDF. Awarding generates a work-order PDF and sends an award SMS to the winner and a polite "not selected" SMS to the others. After delivery, both sides confirm completion by OTP and rate each other.
5. **Trust and reach without taxing liquidity.** Bidding itself is always free. Sellers buy alert quotas and earlier alerts (Free / Pro / Pro+). A Verified+ badge is a paid trust signal. Buyers can buy a featured boost or a verified-reach package. Contract money never sits on the platform.
6. **Honest about reach.** In the demo, live SMS goes out through Applink to Banglalink numbers only. Robi/Airtel (bdapps) and Grameenphone/Teletalk/fallback (bulk SMS) are **stubbed**: the routing layer logs "would send via …" and sends nothing. Switching them on later is a configuration change, not a rewrite.

**Hero persona:** Rafiq runs a 6-machine tailoring unit in Narayanganj. He has a cheap phone and patchy data, and thinks in Bangla. If it doesn't work on his phone in under a minute, it doesn't work.

**Second persona:** Nasrin buys uniforms and printed material for a school group in Dhaka. She already has 6 vendors she trusts but wants more quotes and a comparative statement her board will accept.

**First geographic and category focus:** Dhaka and Narayanganj; office stationery and printing, printing and packaging, and tailoring.

---

## 4. Features

Every feature is tagged **[MVP]** (in the 30 Nov demo), **[MVP-lite]** (in the demo, deliberately minimal) or **[Later]**. Feature scope is from `masterplan.md` v2; it was not enlarged here.

### 4.1 Demo scope (AppQuest MVP)

| Area | What ships in the demo | Honest labels |
|---|---|---|
| Accounts and verification | One business account can both post and bid. USSD-created accounts start in seller mode; posting is switched on from the website. Levels: **Basic** (phone confirmed by OTP), **Verified** (trade licence uploaded and reviewed by the team), **Verified+ (paid)** (licence also checked against the official e-Trade License lookup, plus a phone or field check later). Badge text says exactly what was checked. Verified+ is paid through CaaS in the demo. | The official lookup is a **manual admin step** (the reviewer opens the official page). It is not automated. |
| Seller onboarding | Quick USSD join (~30 seconds): dial the code, pick category, district and business name, confirm with OTP. Optional web profile: photos, portfolio, capacity, address, trade licence, bid history. **Join from an invite:** SMS carries the tender ID and USSD code; the first session joins *and* opens that tender. USSD copy is plain ASCII (romanized Bangla if needed). | Demo sellers and buyers are labelled as demo data. |
| Tenders (buyer) | Post with title, category, district, quantity, specs or attachments, deadline, delivery window and an optional budget range. Short ID such as **T104**. Status: Draft → Open → Closed (bids revealed) → Awarded → Completed (or Cancelled). | |
| Invite your vendors | Buyer pastes or uploads existing vendors' numbers; each gets a short Bangla SMS (one UCS-2 part, 70 characters). Invited vendors show an "Invited by buyer" tag. | Non-Banglalink numbers hit stubbed adapters (see matching). |
| Bring-your-client waiver | Seller referral link or code; that seller's bids on that buyer's tenders do not use up quota. | |
| Featured boost and verified-reach | Featured boost: alerts neighbouring districts and pins the tender; a small CaaS charge. Verified-reach package: alert every Verified seller in a category within 24 hours; pilot price shown; free for the first anchor buyers (3 free tenders). | Verified-reach **payment is not live** (invoice or bKash later). CaaS cannot be completed inside a USSD session (see Flow F). |
| Public tender seeding | Public notices in the launch categories are seeded by hand. Each carries a "Public notice, source: …" label, a link to the original, and **no on-platform bidding**. About 20 to 40 curated notices. | |
| Matching and alerts | Sellers follow one or more **category × district** combinations. On open, matching sellers get a short, throttled Bangla SMS with the tender ID and USSD code. **Quota by tier:** Free sellers get a limited number of matched-tender alerts a week (up to 2). Pro and Pro+ get a larger guaranteed quota and alerts **30 minutes earlier**. Bidding is always free. | |
| Alert-channel layer (partly stubbed) | One routing step picks a channel from the number's operator prefix. **Banglalink → Applink SMS (live).** **Robi and Airtel → Robi bdapps (stub).** **Grameenphone, Teletalk and failures → bulk-SMS (stub).** Stubs record "would send via …" in the admin routing log and send nothing. | Stubbed adapters are labelled as such in the UI and admin. |
| Bidding | USSD: enter tender ID, see a short summary, enter price, delivery days and quantity, confirm with OTP. Web: the same fields, plus a note and attachments. **Sealed bids:** nobody, including the buyer, sees any bid until the deadline. Every bid is OTP-signed and timestamped. A seller can revise before the deadline; every revision is logged. | |
| Joint bid (MVP-lite) | On the web, and as a USSD yes/no question, the lead bidder marks a bid as joint and lists partner units by phone. Partners get an SMS and confirm by OTP. The comparison shows e.g. "Joint bid: 3 units, lead: Rafiq Tailors." | No revenue splitting or partner workflow beyond the flag and OTP confirmation. |
| Review, award, documents | At the deadline, bids unlock automatically. Default sort is **by price**, lowest first. One tap switches to **"Best overall"** (weighted score: price weighs most, then delivery time, rating, verification level and completed jobs), with the reason in plain words. One click produces a **comparative statement PDF**. On award, the buyer confirms by OTP; a **work-order PDF** is generated (tender, winner, price, quantity, delivery date, both parties' details, award reference). Winner gets an award SMS; others get "not selected." | |
| Completion and reputation | After delivery, both sides confirm completion by OTP and rate each other. Ratings and completed-job counts feed reputation and the weighted score. Completed awards keep a signed record (award, completion and both OTP confirmations). | |
| Monetization | See the pilot price table below. No contract money on the platform. The v1 per-bid fee is dropped. | All prices are **pilot prices, to be validated** with a willingness-to-pay test with about 30 Narayanganj suppliers in December. Subscription and CaaS billing are live only if Applink approves in time; otherwise sandbox or mock, labelled honestly. The Applink **CaaS amount ceiling is unpublished** in the public docs (**unverified**; confirm at the 24–30 Nov mentoring sessions). |
| Admin | Verification queue (Verified and Verified+), tender moderation including public-notice seeding, user suspension, fraud flags, alert-routing log (channel chosen, live or stubbed, delivery status) and basic stats (alerts sent, invites converted, bids per tender). | |

**Seller and buyer products (pilot prices, to be validated):**

| Product | Who pays | How it's charged | Pilot price (to be validated) | In demo? |
|---|---|---|---|---|
| **Free** seller tier | n/a | n/a | ৳0: bidding always free, up to 2 matched-tender alerts a week | [MVP] |
| **Pro** seller tier | Seller | Applink **Subscription** (airtime) | about ৳30/month equivalent (Applink subscription frequency can be daily, weekly, monthly or yearly): a guaranteed weekly alert quota and early alerts | [MVP] (sandbox or live) |
| **Pro+** seller tier | Seller | Applink **Subscription** | about ৳99/month equivalent: bigger quota, neighbouring districts, priority listing | [MVP] (same plan engine) |
| **Verified+** badge | Seller | Applink **CaaS** (one-off) | about ৳49 to ৳199 one-off, **depending on the CaaS ceiling Applink allows** (ceiling **unverified** in public docs) | [MVP] |
| **Featured boost** | Buyer | Applink **CaaS** | a small one-off charge per tender | [MVP] |
| **Verified-reach package** | Buyer | Invoice or bKash (later); free for anchor buyers | ৳1,500 to ৳3,000 per tender after 3 free tenders | [MVP] price shown and free-tier logic working; payment [Later] |
| Buyer team SaaS | Buyer | Monthly plan | to be decided | [Later] |

**Why these anchors:** Robi bdapps' Alert template is ৳30 a month or ৳2 per SMS (re-verified on dev.bdapps.com/pricing.php; stated developer share 50% to 90% after monthly reconciliation). TenderBazar's SMS add-on is ৳200 a month (re-verified). Alltender's price-and-payment page still lists ৳6,000 per tender notice; its publishing page lists ৳10,000 (see section 2). IndiaMART earns from lead quotas and a paid verification badge (TrustSEAL), not per action. Applink is free to build; Banglalink bills subscribers and the developer share "follows the revenue-share model in your agreement" (official pricing page). The public calculator example is 5,000 subscribers × ৳2/day → ৳150,000/month at a 50% share. Revenue projections in the proposal must say the share is set by agreement.

**Explicitly out of the MVP:** e-GP services, WhatsApp, bKash billing, buyer team SaaS, price index, IVR, native apps and automated KYC.

### 4.2 Later: 0 to 3 months (pilot and prove the loop)

- **Turn on multi-operator reach:** register on Robi bdapps (Alert template ৳30/month or ৳2/SMS, 50 to 90% developer share as stated on the pricing page), open a bulk-SMS account (Alpha SMS / sms.bd: **৳0.31 to ৳0.40** per non-masking SMS, **৳0.55 to ৳0.64** masked, depending on recharge slab; re-verified 22 Nov 2026), and switch the stubbed adapters to live.
- **Pilot:** about 20 hand-onboarded buyers and the first 100 to 300 sellers in apparel, printing and signage in Dhaka and Narayanganj. Track the invite → join → bid conversion.
- **Validate prices:** a 2-week willingness-to-pay test with about 30 suppliers at ৳30, ৳99 and ৳199. Convert anchor buyers to the paid verified-reach package after 3 free tenders.
- **bKash payment** for higher-value products that airtime can't carry (verified-reach package, Pro+ annual).
- **e-GP on-ramp service:** Bangla alerts for public printing and stationery tenders, plus a fixed-fee "we help you register on e-GP" service.
- **WhatsApp channel** as another adapter for smartphone users.

### 4.3 Later: 3 to 12 months (deepen and defend)

- **RMG subcontract capacity exchange** with a **BKMEA partnership.** OTP-signed award and completion records become subcontract documentation.
- **Buyer workflow SaaS:** purchase-order and proforma templates, a vendor register, team approvals, and a monthly plan for schools, NGOs and factories.
- **Working-capital referrals (partner, never lend):** with consent, share completed-job history with banks or MFS lenders (the PriyoShop and BRAC Bank model) for a referral fee.
- **Price-benchmark data:** a fair-price index by category and district from sealed bids, published free first (after about 200 bids) as SEO and PR bait, then sold to buyers and NGOs.
- **Full joint bidding:** quantity shares, partner ratings and a lead-bidder workflow.
- **Real KYC** (NID and TIN), **IVR voice alerts**, smarter matching and fair-price suggestions.
- **Native Android app** only once the web version proves demand. **More categories** (packaging, events) and **districts** (Chattogram, Gazipur).

**Beyond 12 months** (kept as room to grow, not demo work): escrow and milestone payments through a licensed bKash, Nagad or bank partner only if users ask (off-platform stays the default); a government partnership for small-value public RFQs through the e-GP on-ramp; regional expansion; a public "trusted supplier" index; an open API so buyers' ERP systems can post tenders.

---

## 5. User roles

One business account can both post tenders and bid. Accounts created over USSD start in seller mode; posting is switched on from the website. A User is a person acting for a Business.

| Role | Who | What they can do | Channels |
|---|---|---|---|
| **Small seller** | Tailoring units, printers, sign makers, packaging shops (first focus: Dhaka and Narayanganj). Hero: Rafiq. | Join (USSD or web, including join-from-invite). Follow category × district combinations. Receive tender alerts and buyer invites. Browse open tenders, bid (sealed, revisable until the deadline), mark a joint bid and list partners. View "My bids" and "My plan," upgrade to Pro or Pro+ (airtime), unsubscribe. Upload a web profile and trade licence; request Verified or buy Verified+. Share a referral link to bring a buyer (quota waiver on that buyer's tenders). Confirm completion by OTP and rate the buyer. | **SMS** (alerts, invites, partner confirmations, award / not-selected, reminders; Bangla UCS-2, 70 characters per part). **USSD** (join, browse, bid, joint-bid flag, my bids, my plan / start upgrade / stop; **plain ASCII screens**). **Web** (optional: feed, tender detail, bid with note and attachments, profile, plan comparison, referral link, completion). CaaS payments (Verified+) are not completed inside a USSD session. |
| **Buyer** | Schools, NGOs, clinics, event companies, RMG factories outsourcing overflow, real estate developers. Second persona: Nasrin. | Post and manage tenders. Invite existing vendors by phone number. Optionally boost a tender or (later, paid) use verified-reach; in the demo the package is shown and is free for anchor buyers. Compare unlocked bids (price or Best overall), download the comparative statement, award with OTP, download the work order. Confirm completion by OTP and rate the seller. See the invite funnel (invited, joined, bid). | **Web** is the primary channel (dashboard, post form with SMS preview and invite box, comparison, award, completion). **SMS** goes out to their vendors and, on award, to bidders. **OTP** (via Applink) signs awards and completion. Buyers do not bid over USSD. |
| **Joint-bid group** (MVP-lite) | 2 to 5 micro-units pooling capacity. | The lead bidder submits one bid and lists partner units by phone. Partners confirm by OTP. The comparison shows the joint tag. No revenue splitting or further partner workflow in the MVP. | Lead: **USSD or web**. Partners: **SMS** invite to confirm, **OTP** to confirm. |
| **Admin** (the Kajer Dak team) | Internal operators. | Keep the marketplace honest: verification queue (Verified and Verified+, with a link to the official lookup), tender moderation and public-notice seeding, user suspension, fraud flags, Applink event log, alert-routing log, plans and charges view, basic stats. | **Django Admin** (web). The browser never calls Applink; only the backend does, from the provisioned static IP. |

---

## 6. PRD

### 6.1 Goals and non-goals

**Goals**

1. **Hackathon:** a working live demo in which Applink does the core work. Nearly half the score (45%) comes from innovation (25%) and Applink integration (20%). SMS, USSD and OTP must work end to end for the 30 Nov video.
2. **Business:** a revenue model judges can believe — free bidding, paid seller quotas and badges, and buyer-paid reach — with foundations (accounts, data model, a pluggable alert layer) that can go live after the finale without a rewrite.
3. **Impact:** give SMEs with only a basic phone a fair shot at contracts (SDG 9 and 12).

**Non-goals (not in the demo; several are on the post-hackathon roadmap)**

- Putting contract money on the platform (no escrow or in-platform payment in the default model).
- Charging a per-bid fee (dropped in v2 because it taxed liquidity).
- Live multi-operator SMS in the demo (bdapps and bulk-SMS adapters are stubbed).
- Taking payment for the verified-reach package in the demo (shown, free for anchor buyers).
- Automated official-registry KYC or an automated e-Trade License API (Verified+ lookup is manual).
- Full joint-bid commercial workflow (shares, splitting, partner ratings) — only the flag and partner OTP in the MVP.
- e-GP filing or registration services, WhatsApp, bKash billing, buyer team SaaS, a price index, IVR, or a native Android app.
- Bangla *script* on USSD (the platform allows plain ASCII only).

### 6.2 Success metrics

No conversion-rate targets were set in the masterplan. Success is measured with the metrics the plan already names.

**For the competition**

- A deployed demo in which Applink SMS, USSD and OTP visibly work (or the Applink mock server if approval is late, labelled honestly).
- Five Applink APIs each doing a job the product cannot work without, listed in the proposal (P6).
- Submission package complete: 8-page proposal, GitHub repo, demo video of up to 2 minutes in English showing Applink working, portal form, and a deployed URL (encouraged). Repo, URL and video stay accessible until the finale ends.

**For the product (tracked in admin from day one)**

- Alerts sent (by channel, live vs stubbed, delivery status).
- Invite funnel: invited → joined → bid placed (the invite-to-bid conversion).
- Bids per tender.
- Plan and charge status (active, pending, cancelled), with pending charges not treated as paid.

**For the 0–3 month pilot (after the hackathon)**

- About 20 hand-onboarded buyers and the first 100 to 300 sellers in apparel, printing and signage in Dhaka and Narayanganj.
- Invite → join → bid conversion on those tenders.
- A 2-week willingness-to-pay test with about 30 suppliers at ৳30, ৳99 and ৳199.
- Anchor buyers converted to the paid verified-reach package after 3 free tenders.

### 6.3 Key flows

These are the paths the demo and the tests must cover. Bangla script is the default for **SMS**. USSD screens are plain ASCII (romanized Bangla if needed).

**Flow A — Buyer posts a tender**

1. Nasrin opens the web dashboard and starts a tender (title, category, district, quantity, specs or attachments, deadline, delivery window, optional budget range).
2. The form shows a live preview of the Bangla SMS alert (must fit **70 UCS-2 characters** in one part) and a short ID such as T104.
3. She may add a featured boost (CaaS, if used) or select verified-reach (pilot price shown; free for anchor buyers in the demo).
4. On publish, status becomes Open. Matching sellers (category × district, within their weekly quota; Pro/Pro+ get the alert 30 minutes earlier) are queued for SMS fan-out.

**Flow B — Buyer invites vendors by SMS**

1. On the same post form, Nasrin pastes or uploads existing vendors' phone numbers and previews the fixed, pre-approved invite SMS.
2. Invites are capped per tender and per day; only OTP-confirmed buyers can invite; each number is logged; recipients can reply STOP.
3. Each invite is routed by operator prefix: Banglalink via live Applink SMS; others via stubbed adapters in the demo, visible in the admin routing log.
4. The buyer dashboard shows the invite funnel: invited, joined, bid.

**Flow C — Seller joins and bids by USSD (including join-from-invite)**

1. Rafiq's phone receives the invite (or a matched-tender alert) with the tender ID and USSD code.
2. He dials the code. If the number was invited, the session skips ahead: join (category, district, business name, OTP) and then "T104 is waiting for your bid. 1. Bid now." A fresh seller can also join from the main menu without an invite (~30 seconds).
3. Tender summary, e.g. "T104: 5,000 shirts, Dhaka, deadline 28 Nov. 1. Bid 0. Back." (ASCII / romanized copy on USSD.)
4. He enters price, delivery days and quantity, optionally answers "Joint bid?", confirms the totals, and signs with OTP. The bid is sealed and timestamped. He may revise until the deadline; revisions are logged.
5. "My bids" shows tender ID and status (sealed, won, lost). **The live USSD session times out in seconds (tens of seconds),** so every callback must be answered fast and flows must stay short. Partial answers are saved in the server-side session store (recommended TTL about 2 minutes) and can be resumed by tender ID.

**Flow D — Comparative statement**

1. At the deadline, bids unlock automatically. A snapshot of all bids at opening is stored.
2. The buyer sees rows sorted by price (lowest first), with a toggle to "Best overall" and a plain-words reason. Rows show price, delivery, quantity, verification level, rating, invited and joint tags, and the weighted score.
3. One click downloads a printable comparative-statement PDF: every bid with price, delivery, quantity, verification level, rating, joint and invited flags, sealed-at and opened-at timestamps, and OTP signature references.

**Flow E — Award and work order**

1. Nasrin chooses a winner and confirms the award with OTP.
2. The platform generates a work-order PDF (tender, winner, price, quantity, delivery date, both parties' details, award reference) and an award reference number.
3. The winner receives an award SMS with the reference; other bidders receive a polite "not selected" SMS.
4. After delivery, both sides confirm completion by OTP and rate each other. The signed record (award, completion, both OTP confirmations) is kept.

**Flow F — Subscription and charging with consent**

1. On USSD "My plan" or the web plan screen, Rafiq sees his tier, alerts left this week, and pilot prices labelled "to be validated." Bidding stays free.
2. He chooses Upgrade to Pro or Pro+ (Applink **Subscription**, airtime) or, on the web, Verified+ (**CaaS**) or a buyer featured boost.
3. The product stores **explicit consent** (amount and, for subscriptions, frequency, with a timestamp) before any charge or subscribe call. For CaaS, a unique `externalTrxId` is persisted **before** `POST /caas/direct/debit`.
4. **CaaS is two steps, and `P1003` is not paid.** `POST /caas/direct/debit` returns `P1003` (official class: **Partial**) with a `requestCorrelator`: the OTP has been (or will be) sent and **nobody has been charged yet**. The money moves at `POST /caas/otp/verify` using that correlator. The **charging-notification callback** is the authoritative settlement. Plan or badge status must not flip to paid on `P1003`. Do not start a new debit or a new `externalTrxId` to retry (that can double-charge). An invalid OTP (`E1850`) is re-entered against the same reference; an expired OTP (`E1851`) is abandoned and a new charge starts only if the user asks again.
5. **CaaS cannot be completed inside a USSD session.** If an upgrade starts on USSD, end the session with `mt-fin`, run the charge asynchronously, and SMS the result. Recurring billing is a Subscription property (frequency `daily` / `weekly` / `monthly` / `yearly`), not a cron job hitting CaaS.
6. He can stop the plan by USSD or SMS (Subscription unregister). If Subscription or CaaS is not approved in time, the same screens run against sandbox or mock and are labelled "sandbox" in the UI and the video.

### 6.4 Functional requirements

| ID | Requirement |
|---|---|
| FR-1 | A business is identified primarily by phone. Sign-up and sensitive actions (bid, award, completion, joint-bid partner confirmation, posting where required) are OTP-signed. One account per phone number. |
| FR-2 | One business can post and bid. USSD-origin accounts start in seller mode; posting is enabled on the web. |
| FR-3 | Verification levels Basic, Verified and Verified+ exist, with badge text that states exactly what was checked. Verified is a manual trade-licence review. Verified+ adds a manual official-lookup result and is paid by CaaS in the demo. |
| FR-4 | Sellers can join over USSD or the web, and can join-from-invite into a specific tender's bid flow. |
| FR-5 | Buyers can post tenders with the fields in section 4.1; each tender gets a short ID and follows the Draft → Open → Closed → Awarded → Completed (or Cancelled) lifecycle. |
| FR-6 | Buyers can invite vendors by phone number; invites are templated, capped, logged, opt-out capable, and tagged in comparison once a bid is placed. |
| FR-7 | A seller referral creates a waiver so that seller's bids on that buyer's tenders do not consume quota. |
| FR-8 | Matching alerts go to sellers who follow the tender's category × district, are throttled, respect weekly quotas, and (for Pro / Pro+) go out 30 minutes earlier. Bidding does not consume quota and is always free. |
| FR-9 | All outbound messages pass through one alert-channel layer routed by operator prefix. Applink SMS is live for Banglalink. bdapps and bulk-SMS adapters are stubbed in the demo and must log "would send via …" rather than failing silently or sending. |
| FR-10 | USSD and web bids capture price, delivery days and quantity (web also note and attachments). Bids are sealed until the deadline, OTP-signed, timestamped, revisable before close, and versioned. |
| FR-11 | A bid may be marked joint, with partners listed by phone and confirmed by OTP, before it counts as joint. No share-splitting in the MVP. |
| FR-12 | At deadline, bids unseal automatically. Default sort is lowest price; a "Best overall" toggle applies the documented weighted score (price first, then delivery time, rating, verification level, completed jobs) and shows a plain-words reason. |
| FR-13 | The buyer can generate a comparative-statement PDF from the opening snapshot, award with OTP, and generate a work-order PDF. Winner and non-winners are notified by SMS. |
| FR-14 | Both parties confirm completion by OTP and rate each other. Ratings and completed-job counts feed the weighted score and the seller profile. |
| FR-15 | Seller plans Free, Pro and Pro+ exist with the quota and early-alert rules above. Plan screens show **pilot prices**. Unsubscribe is available on USSD and SMS. |
| FR-16 | Featured boost is a CaaS one-off. Verified-reach shows its pilot price and honours 3 free tenders for anchor buyers; payment collection is later. |
| FR-17 | Public seeded tenders are labelled with source, link to the original, and cannot be bid on. About 20 to 40 in the demo (reducible to 10 if time is short). |
| FR-18 | Admin can review verification, moderate tenders, seed public notices, suspend users, flag fraud, and inspect Applink events, alert routing (channel, live or stub, status, cost) and charges. |
| FR-19 | Seller numbers are hidden from buyers until award. Invited numbers are stored only for that invite. |
| FR-20 | UI is Bangla-first, English second (Django and React i18n) on the web and in SMS. USSD screens are plain ASCII (encoding `440`). Amounts are in ৳ as BDT integer poisha or Decimal, never float. Times are stored UTC and shown in Asia/Dhaka. Stubbed channels and pilot prices are labelled as such in the UI and admin. |

### 6.5 Non-functional requirements

These are non-negotiable whenever the `telco` layer or Applink is involved. They were checked against the official AppLink docs, the pinned Applink-as-a-Skill repo, the masterplan stack debate, and `AGENTS.md`.

| ID | Requirement |
|---|---|
| NFR-1 | **Static, provisioned egress IP.** Host on a VPS with a static egress IP (Dhaka, Singapore or Mumbai) registered with Applink. If the calling IP is not provisioned for the application, Applink returns **`E1303`**: "IP address from which this request originated is not provisioned to send requests to application." Not Vercel or serverless. The browser never calls Applink; only the backend does, from that IP. (Official status-codes page and Applink skill.) |
| NFR-2 | **USSD session state lives on the server**, in PostgreSQL or Redis, keyed by the platform's `sessionId` — never in process memory, and never a session ID the app invented for a platform-started session. Store menu step, partial answers, expiry and entry context (for example "came from invite T104"). **The live session times out in seconds**; reply to callbacks immediately and defer slow work. The skill recommends a session-store **TTL of about 2 minutes** so abandoned sessions are evicted. |
| NFR-3 | **Fast callback acknowledgements.** Validate, persist, return success (`S1000`) immediately; do slow work (alert fan-out, charging follow-up) in a queue or cron. Applink often returns **HTTP 200 even for application-level failures** — branch on `statusCode` in the body, not on the HTTP status alone. |
| NFR-4 | **Dedupe by platform identifiers.** Record SMS/USSD `requestId` and CaaS `externalTrxId` (unique constraint) and ignore repeats. Persist `externalTrxId` *before* the CaaS call. This matters most for Subscription and CaaS. |
| NFR-5 | **Bangla SMS is 70 characters per part** because Bangla is **UCS-2**; GSM-7 is 160 characters per part (pinned Applink skill, `references/02-sms.md`). The public AppLink SMS reference documents encodings and `E1334` (message too long) but does not itself print the 70/160 figures. Keep alerts to one part; use short tender IDs and a short code or link. Invites use one fixed, pre-approved template. Fallback: Bangla written in English letters. |
| NFR-6 | **Stored consent for charging and subscription.** Never charge or subscribe without explicit consent, and never without telling the user the amount and frequency first. Store consent with a timestamp. |
| NFR-7 | **`P1003` is Partial / not settled, not paid.** It is the documented response to CaaS OTP generation (`POST /caas/direct/debit`): "Request processed, OTP will be sent to the user." The charging-notification callback is the source of truth for settlement. Never treat `P1003` as a completed charge. Never restart with a fresh `externalTrxId` or re-run OTP generation to retry a failed verification. |
| NFR-8 | **Banglalink-only live SMS reach (19.9% of active mobile subscriptions, Sep 2026)** is a stated constraint of the AppLink SMS API. The website works for everyone. The alert-channel layer is the path to the rest of the market after the hackathon. |
| NFR-9 | Credentials (`APPLINK_APP_ID` / `applicationId`, `APPLINK_PASSWORD`) come only from the environment via one settings module — never in code, logs, the frontend or git. Treat `subscriberId` / MSISDN as opaque (mask in logs); send back exactly what was received. Accept callbacks only from Applink IPs, and validate app ID and password. |
| NFR-10 | HTTPS; hashed secrets; minimal personal data. USSD flows must fit in a session that times out in seconds, with saved partial answers and resume by tender ID. |
| NFR-11 | Tests: pytest + pytest-django for scoring, award, deadlines, callback dedupe, USSD state and charging idempotency, against the Applink mock server or recorded fixtures — never live Applink in tests. Playwright E2E for the demo path: post tender → SMS alert → bid (web + USSD) → compare → award. |

### 6.6 Data model summary

Django apps stay thin: `accounts`, `tenders`, `bids`, `telco`, `notifications`, `ratings`.

**Main entities**

| Entity | Role | Key fields (summary) |
|---|---|---|
| **Business** | The company on the platform | Name, phone (main identity), district, categories, current verification level, rating, completed-job count, account modes, operator (from number prefix), referral code |
| **User** | A person acting for a business | Phone, role |
| **Subscription preference** | What a seller follows | Category × district |
| **Plan** | Free, Pro or Pro+ | Weekly alert quota, early-alert minutes, extra districts, pilot price, Applink subscription product reference |
| **Seller subscription** | A business's plan | Status (active, pending, cancelled), Applink subscription reference, start and renewal dates, quota used this week |
| **Verification level** | Basic, Verified or Verified+ | Plain-language badge text; what was checked |
| **Verification** | A review case | Level requested, trade licence file, official-lookup result recorded by the reviewer, reviewer, decision, CaaS charge reference (for Verified+) |
| **Tender** | A posted (or seeded) request | Short ID, buyer, category, district, quantity, specs, attachments, deadline, delivery window, budget range, status, origin (private, or public notice with source name and link), boosted flag |
| **Vendor invite** | Buyer-brought supply | Tender, inviting buyer, invited phone, SMS status, joined business (once they sign up), bid placed (yes or no) |
| **Referral** | Bring-your-client | Referring seller, referred buyer, date |
| **Bid** | A sealed offer | Tender, seller, price, delivery days, quantity, note, OTP signature reference, timestamp, version history, invited flag, quota-waived flag |
| **Joint bid / Joint bid partner** | MVP-lite pooling | Lead bid, partner phone or business, share of quantity (optional), OTP confirmation status |
| **Comparative statement** | Opening snapshot + PDF | Tender, generated-at time, snapshot of all bids at opening, PDF file |
| **Award** | The chosen bid | Tender, winning bid, OTP confirmations, completion status |
| **Work order** | Award document | Award, reference number, PDF file, issued-at time |
| **Rating** | Two-way reputation | From, to, award, stars, comment |
| **Boost** | Paid or free-anchor reach | Tender, type (featured, or verified-reach), price, status, CaaS charge reference or "free anchor" |
| **Alert channel** | Transport | Applink SMS, bdapps, bulk SMS or WhatsApp (later); live or stub flag; cost per message |
| **Alert route** | Operator routing | Operator prefix to channel, plus a fallback channel |
| **Message** | An outbound alert or invite | Recipient, template, text, channel used, live or stubbed, delivery status, cost |
| **Charge** | A billable event | Business, product (subscription renewal, Verified+ or boost), amount, Applink reference (`externalTrxId`, correlator, status). `P1003` stays pending until the charging notification |
| **USSD session** | Menu state | Platform `sessionId`, phone, menu step, partial answers, expiry (~2 minute store TTL), entry context |
| **Applink event log** | Audit and dedupe | Every SMS, USSD, OTP, subscription and charge request and callback, with request ID / `externalTrxId` |

Relationships in brief: a Business has Users, subscription preferences, at most one Seller subscription, Verifications, posted Tenders, placed Bids, received Messages, Applink events and Charges; it may bring a buyer via Referral and receive a Vendor invite once joined. A Tender receives Vendor invites, Bids and optional Boosts, and may produce a Comparative statement and an Award, which produces a Work order and Ratings. A Bid may be a Joint bid with partners. Alert routes point at Alert channels and are used to send Messages.

### 6.7 Applink API usage (with demo status)

The five official AppLink APIs (developer portal, 22 Nov 2026): **SMS**, **USSD**, **Charging as a Service (CaaS)**, **Subscription**, and **OTP**. Build priority: SMS, then USSD, then OTP (all three must work end to end for the 30 Nov video), then Subscription, then CaaS.

| API | Job in Kajer Dak | What breaks without it | Demo status |
|---|---|---|---|
| **SMS** | Tender alerts, vendor invites, joint-bid partner confirmations, award and not-selected messages, deadline reminders | Sellers never hear about tenders, and buyers can't bring their vendors | **Live** (or the Applink mock server if approval is late). Reach: Banglalink subscribers only |
| **USSD** | Seller join (including join-from-invite), browsing open tenders, bidding, joint-bid flag, "My bids" | Button-phone sellers are locked out | **Live** (same caveat). Screens are plain ASCII |
| **OTP** | Sign-up, plus signing every bid, award, completion and joint-bid partner confirmation | Bids can be faked or denied | **Live** (same caveat) |
| **Subscription** | Pro and Pro+ seller quota tiers billed to airtime; unregister / unsubscribe by SMS or USSD | No recurring seller revenue | **Live if approval allows, else sandbox or mock**, labelled honestly in the video |
| **CaaS** | Verified+ badge fee and buyer featured boost | No one-off revenue, and no paid trust signal | **Live if approval allows, else sandbox or mock**. Two-step OTP charge; `P1003` is not paid |

**Not Applink (honest labelling):**

- The Robi bdapps and bulk-SMS adapters are **stubbed** in the demo; the routing log shows "would send via …".
- The verified-reach package payment is **not live** (free for anchor buyers; bKash or invoice later).
- The e-Trade License check for Verified+ is a **manual admin step**.

**Admin reminder from the masterplan:** the SP account and app approval emails to support@applink.com.bd were due by 22 Nov. If they have not gone out, send them immediately. Build against the Applink-as-a-Skill mock server until approval lands. Confirm Subscription and CaaS sandbox availability, and the **CaaS amount ceiling** (unpublished in the public docs, **unverified**), at the 24 to 30 Nov mentoring sessions.

### 6.8 Risks and mitigations

| Risk or challenge | Mitigation |
|---|---|
| About 8 days to build | Strict MVP table and cut order (section 6.9). Mock server from day one. Reuse Django Admin. |
| Applink approval delays | Build against the mock server; label anything not live as "sandbox" in the video. |
| Subscription or CaaS not available in time | Plan and badge logic works without billing. Show the sandbox, and say so honestly. |
| Applink SMS reaches only Banglalink (19.9% of subscriptions, Sep 2026) | The website works for everyone. The pluggable alert layer, with bdapps and bulk-SMS adapters designed and stubbed, is switched on after the hackathon. |
| USSD sessions time out in seconds | Short flows, reply to callbacks immediately, defer slow work (including CaaS). Save partial answers in a server-side store with a ~2 minute TTL; resume by tender ID. The join-from-invite path skips steps. |
| USSD cannot render Bangla script | ASCII / romanized copy on USSD; Bangla script stays on SMS (70 UCS-2 characters) and the web. |
| Bangla SMS fits only 70 characters per part | Short templates with tender IDs. Fallback in Bangla written in English letters. |
| CaaS cannot finish inside USSD | Close the USSD session (`mt-fin`), charge asynchronously, SMS the result. |
| Cold start | The vendor-invite loop (buyers bring supply), seeded public notices, and anchor buyers onboarded by hand. |
| Willingness to pay unknown | Free bidding. All prices labelled pilot. A WTP test in December. Applink CaaS ceiling still **unverified**. |
| Fake accounts | Phone plus OTP at sign-up; one account per phone number. |
| Fake tenders or harvesting phone numbers | Posting needs an OTP-confirmed or Verified business. Tenders are moderated. Seller numbers are hidden from buyers until award. |
| Invite abuse (spamming numbers) | Cap on invites per tender and per day. Fixed invite template. Opt-out reply ("STOP"). Only OTP-passed buyers can invite. Invites logged per number. |
| Spam bids | Rate limits, one active bid per seller per tender, and weekly quotas for Free-tier alerts. (The dropped per-bid fee's anti-spam role is taken by quotas and moderation.) |
| Bid leaking or rigging | Sealed until the deadline, OTP-signed timestamps, an audit log of every view and edit, and the comparative statement snapshot taken at opening. **Not fully solvable, and we say so.** |
| Fake joint bids | Every partner must confirm by OTP before the bid counts as joint. |
| Faked trade licences | Manual review. Verified+ adds a check against the official e-Trade License lookup. Badge text says exactly what was checked. |
| Public-notice accuracy | Every seeded notice links to its source, shows "Public notice," and can't be bid on. |
| Payment disputes | No contract money on the platform. OTP-confirmed completion and two-way ratings. |
| Billing errors (Subscription and CaaS) | Idempotent charge handling by `externalTrxId` / request ID. Plan status only changes on Applink's charging-notification callback, not on `P1003`. A clear unsubscribe path on USSD and SMS. |
| Callback spoofing | Accept only Applink IPs, validate the app ID and password, deduplicate. Branch on `statusCode`, not HTTP status alone. |
| Data protection | HTTPS, hashed secrets, credentials in environment variables (never in the repo), minimal personal data. Invited numbers are stored only for that invite. |
| Admin abuse | Separate admin roles, audit log of admin actions. |
| Live-demo network failure | Pre-recorded backup clip for every beat, and a hotspot on a second operator. |
| Two codebases (React + Django) | Shared OpenAPI schema, and one owner per side. |

### 6.9 Cut order if time runs short

Cut from the top first:

1. Joint bid
2. Featured boost
3. Pro+ tier (keep Free and Pro)
4. Public-notice count reduced to 10
5. Comparative statement styling

**Never cut:** SMS, USSD and OTP end to end; the invite loop; the sealed bid; and the award with work order.

### 6.10 Mapping to the judging criteria

| Criterion (weight) | What in this product earns it |
|---|---|
| Innovation & originality (25%) | Sealed, OTP-signed bids from a **button phone over USSD**. A **buyer-invites-vendors SMS loop** that makes demand recruit its own supply. **Joint bids** for micro-units. No Bangladeshi competitor found in the research combines these. |
| Applink integration (20%) | Five Applink APIs, each doing a job the product can't work without: SMS (alerts and invites), USSD (join and bid), OTP (signing bids and awards), Subscription (seller quota tiers billed to airtime) and CaaS (Verified+ badge and featured boost). |
| Technical implementation (20%) | A static-IP VPS (`E1303` otherwise), USSD sessions stored in the database, idempotent callbacks, background fan-out, **a pluggable alert-channel layer** with operator routing, and generated PDFs. |
| Business viability (20%) | Re-pricing backed by evidence: free bidding (liquidity), seller tiers anchored on prices people already pay (৳30 airtime alert plans, ৳200/month SMS add-ons) and a buyer reach package anchored on Alltender's **৳6,000** per-notice figure on its price-and-payment page (its publishing page also lists ৳10,000; see section 2). All product prices are labelled *pilot prices, to be validated*. |
| Problem-solution fit & impact (10%) | Rafiq's story: about a quarter of households have no smartphone, and the USSD/SMS path reaches them. Public printing and stationery tenders are seeded so the feed is real on day one. |
| Presentation & Blank Page (5%) | Demo-day script in the masterplan (section 13). Page 8 of the proposal shows the competitive map plus the "button phone to work order" flow. |

---

## 7. Tech stack

The stack is the one agreed in the masterplan and `AGENTS.md`. The alert-channel layer, plan engine and document generator are the main additions in v2.

| Layer | Choice | Why |
|---|---|---|
| Website (buyers and sellers) | **React** (a Vite app) in `web/`, mobile-first, Bangla and English | Fast, modern UI, looks good to judges. Built for a phone with weak data: small pages, few images, large tap targets. Three taps or fewer for the most common actions. |
| Backend API | **Django + Django REST Framework** in `backend/` | The team knows Python, and Applink's Python handlers port directly. |
| Admin | **Django Admin** | Verification queue, moderation and routing log without a custom back office. |
| Database | **PostgreSQL** | Relational data (tenders, bids, invites, awards); keeps structured bid prices from day one for later benchmarks. |
| Background jobs | **Hackathon:** Django management commands plus cron (bid unsealing, alert and invite fan-out, quota reset). **Sprint (after 30 Nov / before the finale):** Celery + Redis with celery-beat. | Start simple; add a broker when fan-out and billing need it. |
| Alert-channel layer | One internal "send message" service with interchangeable adapters (Applink SMS live; bdapps and bulk SMS stubbed; WhatsApp later) and a routing table by operator prefix | Fixes the Banglalink-only reach gap without touching feature code. |
| Document generation | A server-side HTML-to-PDF library for the comparative statement and work order | Gives buyers a paper trail, which matches iVendorz and Threadwel. |
| USSD session store | A Postgres table, then Redis, keyed by platform `sessionId`, TTL ~2 minutes | Survives restarts; never in process memory. The *live* session still times out in seconds. |
| File storage | Server disk, then S3-compatible storage | Licences, attachments, generated PDFs. |
| Hosting | VPS with a **static IP** in Dhaka, Singapore or Mumbai, provisioned with Applink | Required by Applink (error `E1303` otherwise). |
| Languages | Django i18n (`bn`, `en`) plus React i18n | Bangla first on web and SMS; USSD is ASCII. Copy lives in i18n files, not hard-coded strings. |
| Testing | **pytest + pytest-django** on the backend; **Playwright** E2E on the demo path | Scoring, award, deadlines, callback dedupe, USSD state and charging idempotency are unit-tested against the Applink mock / fixtures. The happy path (post → alert → bid on web and USSD → compare → award) is covered in the browser. |

**Room to grow:** the alert layer, plan engine and document generator are separate modules with clear boundaries. WhatsApp, bKash billing, buyer SaaS templates and the price index plug into them later without changes to the core tender and bid flow.

**Conventions that affect implementation:** commit small, one concern per pull request, no secrets in git. Revenue in the demo is Applink Subscription plus CaaS fees; contract payments stay off-platform.

---

## 8. Sources

Checked or re-opened 22 Nov 2026 (Asia/Dhaka), unless a source date is given.

### Product and internal

- `/workspace/kajer-dak/masterplan.md` — Masterplan v2, 22 Nov 2026 (source of truth for features, pilot prices, scope, cut order and judging map)
- `/workspace/kajer-dak/competitive-strategy.xml` — Competitive analysis, 22 Nov 2026, with its 55 numbered sources
- `/workspace/kajer-dak/AGENTS.md` — Stack, Applink implementation rules, testing

### Applink technical

- Official AppLink developer portal: [docs home](https://dev.applink.com.bd/docs), [APIs overview](https://dev.applink.com.bd/apis) (Banglalink-only SMS; five APIs; USSD plain ASCII, encoding 440), [SMS reference](https://dev.applink.com.bd/docs/sms), [CaaS reference](https://dev.applink.com.bd/docs/caas) (`P1003` example on `/caas/direct/debit`), [status codes](https://dev.applink.com.bd/docs/status-codes) (`E1303`, `S`/`E`/`P` classes), [pricing](https://dev.applink.com.bd/pricing) (free to build; revenue share by agreement; calculator example at 50%)
- Pinned Applink-as-a-Skill repo: `/workspace/kajer-dak/.agents/vendor/applink-as-a-skill` at commit `3f3a672f` ([GitHub](https://github.com/hSenidMobileCPaaS/Applink-as-a-Skill)). Especially `SKILL.md`, `references/02-sms.md` (UCS-2 = 70 characters per part; GSM-7 = 160), `references/03-ussd.md` (sessions time out in seconds; store TTL ~2 minutes; ASCII only), `references/05-caas.md` (`P1003` is not success; charging cannot finish inside USSD), `references/08-status-codes.md`, `references/12-implementation-playbook.md`
- AppLink support listed on the portal: support@applink.com.bd

### Market figures and competitor pricing

- Banglalink 38.07M / 19.9% (Sep 2026, BTRC): [BSS, 12 Nov 2026](https://www.bssnews.net/special-stories/445124), [telecom.imtiazkarim.com Banglalink page](https://telecom.imtiazkarim.com/operators/banglalink/) (BTRC tables published 10 Nov 2026)
- Economic Census 2024: [The Business Standard, 7 Apr 2026](https://www.tbsnews.net/economy/micro-cottage-industries-lead-50-surge-economic-units-bbs-1404846)
- Household mobile / smartphone: [The Business Standard, 18 Dec 2025](https://www.tbsnews.net/bangladesh/989-households-now-use-mobile-phones-bbs-1312771)
- e-GP 143,374 tenderers (Nov 2025): [The Business Standard, 9 Dec 2025](https://www.tbsnews.net/bangladesh/e-gp-system-sees-record-surge-tenders-registrations-bppa-1305721). Live count and fees: [RegistrationDetails.jsp](https://eprocure.gov.bd/RegistrationDetails.jsp), [FAQ.jsp](https://eprocure.gov.bd/FAQ.jsp) (Tk 5,000 registration / Tk 2,000 renewal), [RegistrationSteps.jsp](https://eprocure.gov.bd/RegistrationSteps.jsp) (Class-I attested copies posted or couriered to BPPA)
- TenderBazar live counters and tariff: [tenderbazar.com](https://www.tenderbazar.com/), [Tariff](https://www.tenderbazar.com/Tariff/)
- Tender Bangladesh packages: [price-page](https://www.tenderbangladesh.com/price-page)
- Alltender: [price_and_payment](https://alltender.com/price_and_payment) (৳6,000 per notice), [tender_publishing](https://alltender.com/tender_publishing) (৳10,000 single tender)
- Robi bdapps pricing: [dev.bdapps.com/pricing.php](https://dev.bdapps.com/pricing.php)
- Bulk SMS rates: [sms.bd/Pricing](https://sms.bd/Pricing/), also [alpha.net.bd/SMS](https://www.alpha.net.bd/SMS/)
- Facebook business pages: [The Business Standard, 29 Jul 2024](https://www.tbsnews.net/economy/facebook-restriction-keeps-f-commerce-entrepreneurs-bay-905416) (e-CAB estimates)
- RMG subcontract share: [The Business Standard, 27 Aug 2025](https://www.tbsnews.net/economy/rmg/apparel-sub-contractors-now-get-pie-export-incentives-1221556) (BGMEA)
- Official e-Trade License lookup (manual Verified+ step): [etradelicense.gov.bd/ULicVerify](https://www.etradelicense.gov.bd/ULicVerify)

The remaining numbered sources in `competitive-strategy.xml` (iVendorz, Threadwel, Sopra, IndiaMART, Upwork, and others) were used for positioning in the masterplan; they were not all re-opened on this pass.

---

*Derived from `masterplan.md` v2 (22 Nov 2026), `competitive-strategy.xml` and `AGENTS.md`, and re-checked against the live sources above, for Team [Name], AppQuest 2.0 (Community & Industry or Inter-University track). This PRD has no day-by-day build plan.*
