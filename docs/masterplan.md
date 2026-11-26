# Kajer Dak (কাজের ডাক): Masterplan v2, the AppQuest 2.0 demo edition

> **Tenders that find you, even on a button phone.**
> টেন্ডার আসবে আপনার কাছে, বাটন ফোনেও।

This is a high-level blueprint for building Kajer Dak. It has no code, only concepts, decisions and the reasons behind them.

**What's new in v2.** It folds in the fixes for the gaps found in the competitive analysis (`competitive-strategy.xml`) and the features that make the demo strong enough to win. It splits the work into a **Demo scope (AppQuest MVP)** and a **post-hackathon roadmap**. It also adds a competitive positioning section, a demo-day script and a naming shortlist. The previous version is saved as `masterplan-v1.md`.

**Working name:** Kajer Dak. **Proposed brand name:** *Tendaak* (see section 15). Nothing has been renamed yet; that is the team's call.

**Key dates:** submission 30 Nov 2026, 11:59 PM BST. Round 1 is 1 to 4 Dec. The finale (live demo) is in Dec 2026.

---

## 1. App overview and objectives

**What it is.** Kajer Dak is a B2B tender and bidding platform for Bangladesh. Businesses post contracts, such as 5,000 custom shirts, signboards for a district or printing for an event. Matching small businesses get an SMS alert and bid from any phone: through a USSD menu on a button phone, or on the website. Buyers can also **invite the vendors they already use**, so every tender starts with supply.

**Why it exists.** Private, small and local B2B work is scattered across newspaper ads, Facebook groups, WhatsApp and personal contacts. Small suppliers, especially Bangla-first ones with little or no data, miss it. Buyers get too few bids and can't easily judge who is trustworthy. Existing tender sites only push public notices one way. Newer sourcing platforms are web or smartphone only (see section 4).

**Objectives**
1. **Hackathon:** a working live demo in which Applink does the core work. Nearly half the score (45%) comes from innovation (25%) and Applink integration (20%).
2. **Business:** a revenue model judges can believe, with free bidding, paid quotas and badges, and buyer-paid reach. It also needs foundations (accounts, data model, a pluggable alert layer) that go live after the finale without a rewrite.
3. **Impact:** give SMEs with only a basic phone a fair shot at contracts (SDG 9 and 12).

**Competition fit:** Theme 3, Next-Gen Commerce & Industrial Automation, in Category 09, Industry 4.0 & Supply Chain Logistics.

### 1.1 How v2 maps to the judging scorecard

| Criterion (weight) | What in v2 earns it |
|---|---|
| Innovation & originality (25%) | Sealed, OTP-signed bids from a **button phone over USSD**. A **buyer-invites-vendors SMS loop** that makes demand recruit its own supply. **Joint bids** for micro-units. No Bangladeshi competitor found combines these (section 4). |
| Applink integration (20%) | Five Applink APIs, each doing a job the product can't work without: SMS (alerts and invites), USSD (join and bid), OTP (signing bids and awards), Subscription (seller quota tiers billed to airtime) and CaaS (Verified+ badge and featured boost). |
| Technical implementation (20%) | A static-IP VPS, USSD sessions stored in the database, idempotent callbacks, background fan-out, **a pluggable alert-channel layer** with operator routing, and generated PDFs. |
| Business viability (20%) | Re-pricing backed by evidence: free bidding (liquidity), seller tiers anchored on prices people already pay (৳30 airtime alert plans, ৳200/month SMS add-ons) and a buyer reach package anchored on ৳6,000 per notice elsewhere. All are labelled *pilot prices, to be validated*. |
| Problem-solution fit & impact (10%) | Rafiq's story: about a quarter of households have no smartphone, and the USSD/SMS path reaches them. Public printing and stationery tenders are seeded so the feed is real on day one. |
| Presentation & Blank Page (5%) | Demo-day script (section 13). Page 8 shows the competitive map plus the "button phone to work order" flow. |

---

## 2. Target audience

| Who | What they need | How they use Kajer Dak |
|---|---|---|
| **Small sellers**: tailoring units, printers, sign makers, packaging shops (first focus: Dhaka and Narayanganj) | To hear about relevant work quickly and bid without hassle | SMS alerts and invites, USSD join and bid, optional web profile |
| **Buyers**: schools, NGOs, clinics, event companies, RMG factories outsourcing overflow, real estate developers | More, better bids from trustworthy suppliers, a clean paper trail, and the ability to bring their existing vendors along | Web dashboard to post tenders, invite vendors, compare bids, award and download the comparative statement and work order |
| **Joint-bid groups** (MVP-lite): 2 to 5 micro-units pooling capacity | A way to win jobs that are too big for one unit | The lead bidder submits one bid and lists partner units |
| **Admin**: the Kajer Dak team | To keep the marketplace honest | Verification queue (Verified and Verified+), moderation, alert-routing log |

**Hero persona:** Rafiq runs a 6-machine tailoring unit in Narayanganj. He has a cheap phone and patchy data, and thinks in Bangla. If it doesn't work on his phone in under a minute, it doesn't work.

**Second persona (new):** Nasrin buys uniforms and printed material for a school group in Dhaka. She already has 6 vendors she trusts but wants more quotes and a comparative statement her board will accept.

---

## 3. Core features and functionality

Every feature is tagged **[MVP]** (in the 30 Nov demo), **[MVP-lite]** (in the demo, deliberately minimal) or **[Later]** (post-hackathon roadmap, section 12). Items new in v2 are marked 🆕.

### 3.1 Accounts and verification
- **[MVP]** One business account can both post tenders and bid. Accounts created over USSD start in seller mode; posting is switched on from the website.
- **[MVP] 🆕 Verification levels:**
  - **Basic:** phone confirmed by OTP.
  - **Verified:** the trade licence is uploaded and reviewed by our team.
  - **Verified+ (paid):** the trade licence is also checked against the official e-Trade License lookup, plus a phone or field check later.
  - The badge text says exactly what was checked. Verified+ is paid through CaaS in the demo.
- **[Later]** Real KYC (NID and TIN), and an automated lookup through official registries where an API exists.

### 3.2 Seller onboarding (both routes)
- **[MVP]** Quick USSD join (about 30 seconds): dial the code, pick a category, district and business name, then confirm with an OTP.
- **[MVP]** Optional web profile: photos, portfolio, capacity, address, trade licence upload and bid history.
- **[MVP] 🆕 Join from an invite:** a vendor invited by a buyer gets an SMS with the tender ID and the USSD code. Their first USSD session joins them *and* opens that tender's bid flow, so their first contact is a real job.

### 3.3 Tenders (buyer side)
- **[MVP]** Post a tender with a title, category, district, quantity, specs or attachments, deadline, delivery window and an optional budget range. Each tender gets a short ID such as **T104**.
- **[MVP] 🆕 Invite your vendors:** on the post form, the buyer pastes or uploads their existing vendors' phone numbers. Each one gets a short Bangla SMS invite. Invited vendors show an "Invited by buyer" tag in the comparison.
- **[MVP] 🆕 Bring-your-client waiver:** if a seller brings a buyer to the platform (the buyer signs up through the seller's referral link or code), that seller's bids on that buyer's tenders don't use up their monthly quota. The idea follows Upwork's reduced fee on Direct Contracts.
- **[MVP] 🆕 Featured boost and verified-reach package:**
  - A buyer can boost a tender, so it alerts sellers in neighbouring districts too and is pinned in the feed. The boost is a small CaaS charge.
  - The **verified-reach package** (alert every Verified seller in a category within 24 hours) is shown with its pilot price and is free for the first anchor buyers. It would be paid by invoice or bKash later.
- **[MVP] 🆕 Public tender seeding:** public tenders in the launch categories (office stationery and printing, printing and packaging, tailoring) are seeded by hand from public notices. Each carries a "Public notice, source: …" label, a link to the original, and no on-platform bidding. They make the feed and alerts real on day one: TenderBazar alone listed 266 live stationery and printing tenders on 22 Nov 2026.
- **[MVP]** Tender status moves from Draft to Open, then Closed (bids revealed), then Awarded, then Completed (or Cancelled).

### 3.4 Matching and alerts
- **[MVP]** Sellers follow one or more **category × district** combinations. When a tender opens, matching sellers get a short Bangla SMS with the tender ID and the USSD code. Alerts are throttled.
- **[MVP] 🆕 Quota by tier:** Free sellers get a limited number of matched-tender alerts a week. Pro and Pro+ sellers get a larger guaranteed quota and alerts 30 minutes earlier. Bidding itself is always free (section 3.8).
- **[MVP, partly stubbed] 🆕 Pluggable alert-channel layer:** every outgoing message goes through one routing step that picks a channel from the number's operator prefix.
  - Banglalink numbers go to the **Applink SMS** adapter. This is **live**.
  - Robi and Airtel numbers go to a **Robi bdapps** adapter.
  - Grameenphone, Teletalk and anything that fails go to a **bulk-SMS** adapter.
  - In the demo the bdapps and bulk-SMS adapters are **stubs**: they record "would send via …" in the routing log, shown in admin, and send nothing. The design means switching them on later is a configuration change, not a rewrite.
- **[Later]** WhatsApp channel for smartphone users. Voice (IVR) alerts for low-literacy users.

### 3.5 Bidding
- **[MVP]** USSD bid flow: dial the code, enter the tender ID, see a short summary, enter a price, delivery days and the quantity they can supply, then confirm with an OTP.
- **[MVP]** Web bid: the same fields, plus a note and attachments.
- **[MVP]** **Sealed bids:** nobody, including the buyer, sees any bid until the deadline. Every bid is OTP-signed and timestamped. A seller can revise before the deadline, and every revision is logged.
- **[MVP-lite] 🆕 Joint bid flag:** on the web (and as a USSD yes/no question), the lead bidder marks a bid as joint and lists partner units by phone number. Partners get an SMS asking them to confirm by OTP. The comparison shows "Joint bid: 3 units, lead: Rafiq Tailors." There is no revenue splitting or partner workflow beyond that in the MVP.

### 3.6 Bid review, award and documents
- **[MVP]** At the deadline the bids unlock automatically. The default sort is **by price**, lowest first. One tap switches to **"Best overall,"** a weighted score where price weighs most, then delivery time, rating, verification level and completed jobs. The reason is written in plain words.
- **[MVP] 🆕 Comparative statement:** one click produces a clean, printable comparative statement (PDF) listing every bid with price, delivery, quantity, verification level, rating, joint and invited flags, sealed-at and opened-at timestamps and OTP signature references. It is the document a school board, NGO or factory purchase committee asks for.
- **[MVP] 🆕 Work-order PDF:** on award, the buyer confirms by OTP and the platform generates a work order (tender, winner, price, quantity, delivery date, both parties' details and an award reference). The winner gets an award SMS with the reference, and the other bidders get a polite "not selected" SMS.
- **[Later]** Purchase order and proforma templates, a vendor register and team approvals (buyer SaaS).

### 3.7 Completion and reputation
- **[MVP]** After delivery, both sides confirm completion by OTP and rate each other. Ratings and completed-job counts feed reputation and the weighted score.
- **[MVP]** 🆕 Completed awards keep a signed record (award, completion and both OTP confirmations). This is the base for the later subcontract documentation and working-capital referral services.

### 3.8 Monetization: re-priced in v2 (no contract money on the platform)
Contract payments stay **off-platform** (bank, bKash or Nagad, direct between businesses). The v1 per-bid fee is **dropped**, because it taxed the exact behaviour a new marketplace needs.

All prices below are **pilot prices, to be validated** with a willingness-to-pay test with about 30 Narayanganj suppliers in December.

| Product | Who pays | How it's charged | Pilot price (to be validated) | In demo? |
|---|---|---|---|---|
| **Free** seller tier | n/a | n/a | ৳0: bidding always free, up to 2 matched-tender alerts a week | [MVP] |
| **Pro** seller tier | Seller | Applink **Subscription** (airtime) | about ৳30/month equivalent (daily or weekly billing as Applink allows): a guaranteed weekly alert quota and early alerts | [MVP] (sandbox or live, see section 5) |
| **Pro+** seller tier | Seller | Applink **Subscription** | about ৳99/month equivalent: bigger quota, neighbouring districts, priority listing | [MVP] (same plan engine) |
| **Verified+** badge | Seller | Applink **CaaS** (one-off) | about ৳49 to ৳199 one-off, depending on the CaaS ceiling Applink allows | [MVP] |
| **Featured boost** | Buyer | Applink **CaaS** | a small one-off charge per tender | [MVP] |
| **Verified-reach package** | Buyer | Invoice or bKash (later); free for anchor buyers | ৳1,500 to ৳3,000 per tender after 3 free tenders | [MVP] price shown and free-tier logic working; payment [Later] |
| Buyer team SaaS | Buyer | Monthly plan | to be decided | [Later] |

**Why these anchors:** Robi bdapps' Alert template is ৳30 a month. TenderBazar's SMS add-on is ৳200 a month. Alltender charges ৳6,000 per tender notice. IndiaMART earns from lead quotas and a paid verification badge (TrustSEAL), not per action. Applink's actual revenue share is set by agreement and is not public, so revenue projections in the proposal must say so.

### 3.9 Admin
- **[MVP]** Verification queue (Verified and Verified+), tender moderation including public-notice seeding, user suspension, fraud flags, the 🆕 alert-routing log (channel chosen, live or stubbed, delivery status) and basic stats (alerts sent, invites converted, bids per tender).

---

## 4. Competitive positioning (short)

Facts are from `competitive-strategy.xml` (research done 22 Nov 2026); see its sources list.

| Competitor | What they do | Where we win | Where they're ahead (and our answer) |
|---|---|---|---|
| **iVendorz.com** (Dhaka, terms effective 15 Oct 2026) | Structured RFQs to licence-verified vendors, side-by-side comparative statement, "competitive blindness," free for buyers, 17 industrial sectors including printing and packaging | Its site says nothing about SMS, USSD, Bangla or micro-units, and it is web-only. We reach the button-phone long tail and have OTP-signed bids. | It already has a comparative statement and verified vendors, so v2 adds both (comparative statement PDF, Verified and Verified+). |
| **Tender aggregators** (Tender Bangladesh, TenderBazar, Alltender, bdtender, Bidorix) | Paid one-way public-notice alerts, for example TenderBazar at ৳1,000/month plus a ৳200/month SMS add-on, and Tender Bangladesh at ৳99/7 days up to ৳12,000/730 days. Alltender sells buyer publishing at ৳6,000 per notice. | None of them lets users bid on the platform, offers USSD, carries private B2B tenders, or has ratings or verification. | They own the paid-alert habit. We seed public notices too, but as a hook, and monetise private tenders and quotas. |
| **Threadwel / Sopra** (RMG vertical) | Threadwel: RFQ to quotes to automatic comparison to auto-generated PO, PI and bank documents, with a buyer/seller toggle. Sopra: factory-to-factory subcontracting, 33 factories (around Jan 2026). | Both are smartphone or web only, with no SMS or USSD, and we cover non-RMG categories (printing, signage). | They have deeper RMG paperwork. Our answer: a work-order PDF now, and a subcontract exchange in the roadmap. |
| **Informal: Facebook, WhatsApp, LinkedIn, phone calls** | Free, everywhere. Over 5 lakh BD business pages on Facebook, and Narayanganj knit units post "looking for sub-contract order." | Sealed and fair bids, a paper trail, reputation, and alerts without data. | It's free and habitual. Our answer: free bidding, plus the vendor-invite loop that brings their existing WhatsApp vendors onto the platform in one SMS. |

**One-line position:** *The only sealed-bid B2B tender marketplace in Bangladesh that works on a button phone, and buyers bring their own vendors.* No Bangladeshi competitor found in the research offers USSD bidding.

**Reach caveat we state openly:** Applink SMS reaches only Banglalink subscribers (19.9% share, Sep 2026). The website works for everyone, and the alert-channel layer is built to add Robi bdapps and a bulk-SMS fallback (about ৳0.31 to ৳0.40 per non-masked SMS) after the hackathon.

---

## 5. Applink integration (central, not decorative)

| API | Job in Kajer Dak | What breaks without it | Demo status |
|---|---|---|---|
| **SMS** | Tender alerts, 🆕 vendor invites, 🆕 joint-bid partner confirmations, award and not-selected messages, deadline reminders | Sellers never hear about tenders, and buyers can't bring their vendors | **Live** (or the Applink mock server if approval is late) |
| **USSD** | Seller join (including 🆕 join-from-invite), browsing open tenders, bidding, 🆕 joint-bid flag, "My bids" | Button-phone sellers are locked out | **Live** (same caveat) |
| **OTP** | Sign-up, plus signing every bid, award, completion and 🆕 joint-bid partner confirmation | Bids can be faked or denied | **Live** (same caveat) |
| **Subscription** | 🆕 Pro and Pro+ seller quota tiers billed to airtime; unsubscribe by SMS or USSD | No recurring seller revenue | **Live if approval allows, else sandbox or mock**, labelled honestly in the video |
| **CaaS** | 🆕 Verified+ badge fee and buyer featured boost (replacing the v1 per-bid fee) | No one-off revenue, and no paid trust signal | **Live if approval allows, else sandbox or mock** |

**Build priority:** SMS, then USSD, then OTP (all three must work end to end for the 30 Nov video), then Subscription, then CaaS.

**Not Applink (honest labelling):**
- The Robi bdapps and bulk-SMS adapters are **stubbed** in the demo, and the routing log shows "would send via …".
- The verified-reach package payment is **not live** (free for anchor buyers; bKash or invoice later).
- The e-Trade License check for Verified+ is a **manual admin step** in which the reviewer opens the official lookup page. It is not automated.

**Rules everyone agreed on in the stack debate (unchanged)**
1. **A fixed server IP address.** Applink only accepts calls from a provisioned IP; others get error `E1303`. Host on a VPS with a static IP registered with Applink.
2. **USSD sessions live in the database (or Redis), never in server memory.**
3. **Answer fast, then work in the background.** Reply to callbacks immediately, and queue fan-out and charging.
4. **Handle every callback once.** Record each request ID and ignore repeats. This matters most for Subscription and CaaS.
5. **Keep Bangla SMS short.** Unicode fits 70 characters per SMS, so messages rely on short tender IDs. Invites use one fixed, pre-approved template.

**Admin steps:** the SP account and app approval emails to support@applink.com.bd were due by 22 Nov. If they haven't gone out, send them immediately. Build against the Applink-as-a-Skill mock server until approval lands. Confirm the Subscription and CaaS sandbox availability, and the CaaS amount ceiling, at the 24 to 30 Nov mentoring sessions.

---

## 6. High-level technical stack

The stack is unchanged from v1 apart from the 🆕 items.

| Layer | Choice | Why |
|---|---|---|
| Website (buyers and sellers) | **React** (a Vite app), mobile-first, Bangla and English | Fast, modern UI, looks good to judges |
| Backend API | **Django + Django REST Framework** | The team knows Python, and Applink's Python handlers port directly |
| Admin | **Django Admin** | Verification queue, moderation and routing log for free |
| Database | **PostgreSQL** | Relational data (tenders, bids, invites, awards); keeps structured bid prices from day one for later benchmarks |
| Background jobs | **Hackathon:** Django management commands plus cron (bid unsealing, alert and invite fan-out, quota reset). **Sprint:** Celery + Redis with celery-beat. | Start simple |
| 🆕 Alert-channel layer | One internal "send message" service with interchangeable adapters (Applink SMS live; bdapps and bulk SMS stubbed; WhatsApp later) and a routing table by operator prefix | Fixes the Banglalink-only reach gap without touching feature code |
| 🆕 Document generation | A server-side HTML-to-PDF library for the comparative statement and work order | Gives buyers a paper trail, which matches iVendorz and Threadwel |
| USSD session store | A Postgres table, then Redis | Survives restarts |
| File storage | Server disk, then S3-compatible storage | Licences, attachments, generated PDFs |
| Hosting | VPS with a **static IP** in Dhaka, Singapore or Mumbai | Required by Applink |
| Languages | Django i18n (`bn`, `en`) plus React i18n | Bangla first |

**Room to grow:** the alert layer, plan engine and document generator are separate modules with clear boundaries. WhatsApp, bKash billing, buyer SaaS templates and the price index plug into them later without changes to the core tender and bid flow.

---

## 7. Conceptual data model

```mermaid
erDiagram
    BUSINESS ||--o{ USER : "has members"
    BUSINESS ||--o{ SUBSCRIPTION_PREF : "follows category x district"
    BUSINESS ||--o| SELLER_SUBSCRIPTION : "holds"
    PLAN ||--o{ SELLER_SUBSCRIPTION : "defines"
    BUSINESS ||--o{ VERIFICATION : "submits"
    VERIFICATION_LEVEL ||--o{ VERIFICATION : "grants"
    BUSINESS ||--o{ TENDER : posts
    TENDER ||--o{ VENDOR_INVITE : "sends"
    BUSINESS ||--o{ VENDOR_INVITE : "receives (once joined)"
    BUSINESS ||--o{ REFERRAL : "brings buyer"
    TENDER ||--o{ BID : receives
    BUSINESS ||--o{ BID : places
    BID ||--o| JOINT_BID : "may be"
    JOINT_BID ||--o{ JOINT_BID_PARTNER : "lists"
    TENDER ||--o| COMPARATIVE_STATEMENT : "produces"
    TENDER ||--o| AWARD : "ends in"
    AWARD ||--o| WORK_ORDER : "generates"
    AWARD ||--o{ RATING : "produces"
    TENDER ||--o{ BOOST : "may have"
    ALERT_CHANNEL ||--o{ ALERT_ROUTE : "serves"
    ALERT_ROUTE ||--o{ MESSAGE : "routes"
    BUSINESS ||--o{ MESSAGE : "receives"
    BUSINESS ||--o{ APPLINK_EVENT : "triggers"
    BUSINESS ||--o{ CHARGE : "pays"
```

**Kept from v1 (some fields extended)**
- **Business:** name, phone (the main identity), district, categories, current verification level, rating, completed-job count, account modes, 🆕 operator (derived from the number prefix), 🆕 referral code
- **User:** a person acting for a business (phone, role)
- **Subscription preference:** category × district followed
- **Tender:** short ID, buyer, category, district, quantity, specs, attachments, deadline, delivery window, budget range, status, 🆕 origin (private, or public notice with source name and link), 🆕 boosted flag
- **Bid:** tender, seller, price, delivery days, quantity, note, OTP signature reference, timestamp, version history, 🆕 invited flag, 🆕 quota-waived flag
- **Award:** tender, winning bid, OTP confirmations, completion status
- **Rating:** from, to, award, stars, comment
- **USSD session:** session ID, phone, menu step, partial answers, expiry, 🆕 entry context (for example "came from invite T104")
- **Applink event log:** every SMS, USSD, OTP, subscription and charge request and callback, with request ID (for deduplication and audit)

**New in v2**
- **Plan:** Free, Pro or Pro+; weekly alert quota; early-alert minutes; extra districts; pilot price; Applink subscription product reference
- **Seller subscription:** business, plan, status (active, pending, cancelled), Applink subscription reference, start and renewal dates, quota used this week
- **Verification level:** Basic, Verified or Verified+; plain-language badge text; what was checked
- **Verification (extended):** level requested, trade licence file, official-lookup result recorded by the reviewer, reviewer, decision, CaaS charge reference (for Verified+)
- **Vendor invite:** tender, inviting buyer, invited phone, SMS status, joined business (once they sign up), bid placed (yes or no). This drives the invite-to-bid conversion metric.
- **Referral:** referring seller, referred buyer, date. This drives the bring-your-client waiver.
- **Joint bid / Joint bid partner:** lead bid, partner phone or business, share of quantity (optional), OTP confirmation status
- **Comparative statement:** tender, generated-at time, snapshot of all bids at opening, PDF file
- **Work order:** award, reference number, PDF file, issued-at time
- **Boost:** tender, type (featured, or verified-reach), price, status, CaaS charge reference or "free anchor"
- **Alert channel:** Applink SMS, bdapps, bulk SMS or WhatsApp (later); live or stub flag; cost per message
- **Alert route:** operator prefix to channel, plus a fallback channel
- **Message:** recipient, template, text, channel used, live or stubbed, delivery status, cost
- **Charge:** business, product (subscription renewal, Verified+ or boost), amount, Applink reference, status

---

## 8. User interface design principles

1. **Bangla first, English second.** Bangla is the default for SMS and USSD.
2. **Built for a phone with weak data.** Small pages, few images, large tap targets.
3. **Three taps or fewer** for the most common actions.
4. **Use the user's own numbers and words.** Prices in ৳, local date style, no jargon like "RFQ".
5. **Show trust everywhere.** Verification level, rating, completed jobs, and the invited and joint tags appear next to every name.
6. **Say what's real.** Stubbed channels and pilot prices are labelled as such in the UI and the admin.
7. **Same look as the deck:** deep green and teal with a warm orange accent, Hind Siliguri for Bangla.

### Key screens

**On USSD (button phone)**
1. **Main menu:** 1. Open tenders 2. Bid by tender ID 3. My bids 4. My plan and alerts 5. Join or Profile
2. **Join:** category, district, business name, then OTP. 🆕 If the number was invited, the session goes straight on to "T104 is waiting for your bid. 1. Bid now."
3. **Tender summary:** "T104: 5,000 shirts, Dhaka, deadline 28 Nov. 1. Bid 0. Back"
4. **Bid entry:** price, delivery days, quantity, 🆕 "Joint bid? 1. No 2. Yes", then "Confirm ৳X, Y days? 1. Yes 2. Edit", then OTP
5. **My bids:** tender ID and status (sealed, won, lost)
6. 🆕 **My plan:** current tier, alerts left this week, "1. Upgrade to Pro (airtime)", "2. Stop plan"

**On the website (sellers)**
7. **Home feed:** matching open tenders as cards, with private and public-notice cards clearly separated
8. **Tender detail:** specs, attachments, buyer badge and rating, the bid form, 🆕 the joint-bid section
9. **Profile:** photos, portfolio, trade licence, 🆕 verification level and a "Get Verified+" button (CaaS), rating, completed jobs, 🆕 a referral link to bring a buyer
10. **Alerts and plan:** category × district picker, 🆕 the Free, Pro and Pro+ comparison with pilot prices, and Subscribe through Applink

**On the website (buyers)**
11. **Dashboard:** my tenders by status, bid counts, deadlines, 🆕 the invite funnel (invited, joined, bid)
12. **Post a tender:** a single-page form with a live preview of the SMS alert, 🆕 an "Invite your vendors" box (paste numbers or upload a list) with a preview of the invite SMS, and 🆕 Boost and verified-reach options
13. **Bid comparison:** sorted by price by default with a "Best overall" toggle. Rows show price, delivery, quantity, verification level, rating, the invited and joint tags, the weighted score and the plain-words reason. 🆕 There's a "Download comparative statement" button, and an Award button with OTP.
14. 🆕 **Award confirmation:** the work-order PDF preview and download, and the SMS status of the winner and non-winners
15. **Completion:** confirm delivery by OTP, then rate

**Admin (Django Admin)**
16. Verification queue (Verified and Verified+, with a link to the official lookup), tender moderation and public-notice seeding, fraud flags, the Applink event log, 🆕 the alert-routing log (channel, live or stub, status, cost) and 🆕 the plans and charges view

---

## 9. Security and trust

| Risk | Defense |
|---|---|
| Fake accounts | Phone plus OTP at sign-up, one account per phone number |
| Fake tenders or harvesting phone numbers | Posting needs an OTP-confirmed or Verified business. Tenders are moderated. Seller numbers are hidden from buyers until award. |
| 🆕 Invite abuse (spamming numbers) | A cap on invites per tender and per day. A fixed invite template. An opt-out reply ("STOP"). Only buyers who passed OTP can invite. Invites are logged per number. |
| Spam bids | Rate limits, one active bid per seller per tender, and weekly quotas for Free tier alerts. (The per-bid fee is removed; quotas and moderation take over its anti-spam role.) |
| Bid leaking or rigging | Sealed until the deadline, OTP-signed timestamps, an audit log of every view and edit, and the comparative statement snapshot taken at opening. Not fully solvable, and we say so. |
| 🆕 Fake joint bids | Every partner must confirm by OTP before the bid counts as joint |
| Faked trade licences | Manual review. Verified+ adds a check against the official e-Trade License lookup. Badge text says exactly what was checked. |
| 🆕 Public-notice accuracy | Every seeded notice links to its source, shows "Public notice," and can't be bid on |
| Payment disputes | No contract money on the platform. OTP-confirmed completion and two-way ratings. |
| 🆕 Billing errors (Subscription and CaaS) | Idempotent charge handling by request ID. Plan status only changes on Applink's confirmation callback. A clear unsubscribe path on USSD and SMS. |
| Callback spoofing | Accept only Applink IPs, validate the app ID and password, deduplicate |
| Data protection | HTTPS, hashed secrets, credentials in environment variables (never in the repo), minimal personal data. Invited numbers are stored only for that invite. |
| Admin abuse | Separate admin roles, audit log of admin actions |

---

## 10. Demo scope (AppQuest MVP) vs what's mocked

This is the scope "enough to win" with a small team by 30 Nov. Status is what the jury will actually see.

| Feature | Tag | Live in demo | Mocked or stubbed in demo |
|---|---|---|---|
| USSD join (plus join-from-invite) and USSD bid with OTP | MVP | ✅ (Applink, or the mock server if approval is late) | n/a |
| SMS alerts to matching sellers | MVP | ✅ via Applink to Banglalink numbers | Non-Banglalink numbers go to the stubbed adapters, visible in the routing log |
| Buyer invites vendors by SMS | MVP | ✅ | Same as above |
| Bring-your-client waiver | MVP | ✅ (referral code, quota not used up) | n/a |
| Sealed bids, auto-unseal, price sort and Best-overall toggle | MVP | ✅ | n/a |
| Comparative statement PDF | MVP | ✅ | n/a |
| Award with OTP, work-order PDF, award and not-selected SMS | MVP | ✅ | n/a |
| Completion with OTP and two-way rating | MVP | ✅ | n/a |
| Seller tiers (Free, Pro, Pro+) through Applink Subscription | MVP | ✅ quota logic and the plan screens | Billing is live only if Applink approves in time; otherwise it runs in sandbox or mock and is labelled "sandbox" |
| Verified+ badge and featured boost through CaaS | MVP | ✅ flow and admin | Same as above |
| Verified-reach package | MVP | ✅ pilot price shown, 3-free-tenders logic | Payment not live (later bKash or invoice) |
| Multi-operator routing (bdapps, bulk SMS) | MVP (design) | ✅ routing table and log | Adapters stubbed, nothing sent |
| Public tender seeding (printing, stationery, tailoring) | MVP | ✅ about 20 to 40 curated notices with source links | n/a |
| Joint bid flag with partner OTP | MVP-lite | ✅ | No shares or splitting workflow |
| Verification queue (Verified and Verified+) | MVP | ✅ | The official lookup is checked by hand |
| Bangla UI, seeded demo data | MVP | ✅ | Demo sellers and buyers are labelled as demo data |

**Explicitly out of the MVP (to protect the deadline):** e-GP services, WhatsApp, bKash billing, buyer team SaaS, price index, IVR, native apps and automated KYC.

**Cut order if time runs short** (cut from the top first): joint bid → featured boost → Pro+ tier (keep Free and Pro) → public-notice count reduced to 10 → comparative statement styling. **Never cut:** SMS, USSD and OTP end to end, the invite loop, the sealed bid, and the award with work order.

**Submission package (from the booklet):** an 8-page proposal PDF (P1 to P8; P6 lists the five APIs and their flows, P7 has the re-pricing table and the 6-month plan, P8 has the competitive map and the button-phone-to-work-order flow), the GitHub repo, a demo video of up to 2 minutes in English showing Applink working, the portal form, and a deployed URL (encouraged). Disclose open-source libraries and AI tools used. Keep the repo, URL and video accessible until the finale ends.

---

## 11. Development phases and milestones

### Phase 0: Setup (now)
- Make sure both Applink approval emails are sent. Set up the repo, project board, static-IP VPS and the Applink mock server.

### Phase 1: Hackathon MVP (to 30 Nov)
- Build everything in section 10 in the priority order:
  1. the core loop (SMS, USSD and OTP; post, alert, bid, unseal, award)
  2. the invite loop and work order
  3. the comparative statement
  4. the plans and badge
  5. the routing log and public seeding
  6. joint bid
- Lock the 2-minute video and the proposal PDF before the deadline.

### Phase 2: Finalist sprint (Dec, before the finale)
- Switch to live Applink everywhere. Make sure Subscription and CaaS billing are live. Move to Celery and Redis. Harden invite-abuse and fraud checks. Act on Round 1 feedback. Rehearse the live demo (section 13).

### Phase 3 onwards
See the roadmap in section 12.

---

## 12. Post-hackathon roadmap

Tags: **Later**. Ordering follows the impact × feasibility scores in the competitive analysis.

### 0 to 3 months: pilot and prove the loop
- **Turn on multi-operator reach:** register on Robi bdapps (Alert template ৳30/month or ৳2/SMS, 50 to 90% developer share), open a bulk-SMS account (about ৳0.31 to ৳0.40 per non-masked SMS), and switch the stubbed adapters to live.
- **Pilot:** about 20 hand-onboarded buyers and the first 100 to 300 sellers in apparel, printing and signage in Dhaka and Narayanganj. Track the invite → join → bid conversion.
- **Validate prices:** a 2-week willingness-to-pay test with about 30 suppliers at ৳30, ৳99 and ৳199. Convert anchor buyers to the paid verified-reach package after 3 free tenders.
- **bKash payment** for higher-value products that airtime can't carry (verified-reach package, Pro+ annual).
- **e-GP on-ramp service:** Bangla alerts for public printing and stationery tenders, plus a fixed-fee "we help you register on e-GP" service. e-GP registration costs Tk 5,000, needs attested documents posted to BPPA, and adds 200 to 300 new registrations a day since PPR 2025.
- **WhatsApp channel** as another adapter for smartphone users.

### 3 to 12 months: deepen and defend
- **RMG subcontract capacity exchange** with a **BKMEA partnership:** subcontracting is about 10% of RMG exports, and policy is moving toward documented subcontracting. Our OTP-signed award and completion records become that documentation.
- **Buyer workflow SaaS:** PO and proforma templates, a vendor register, team approvals, and a monthly plan for schools, NGOs and factories.
- **Working-capital referrals (partner, never lend):** with consent, share completed-job history with banks or MFS lenders (the PriyoShop and BRAC Bank model) for a referral fee.
- **Price-benchmark data:** a fair-price index by category and district from sealed bids, published free first (after about 200 bids) as SEO and PR bait, then sold to buyers and NGOs.
- **Full joint bidding:** quantity shares, partner ratings and a lead-bidder workflow.
- **Real KYC** (NID and TIN), **IVR voice alerts**, smarter matching and fair-price suggestions.
- **Native Android app** only once the web version proves demand. **More categories** (packaging, events) and **districts** (Chattogram, Gazipur).

---

## 13. Demo-day script outline (3 to 5 minutes, live finale)

**Props:** a button phone on Banglalink (the seller), a laptop on the buyer dashboard projected, and a second phone or screen showing the SMS inbox and admin routing log. **Backup:** a pre-recorded clip of every step in case the network fails.

| Time | Beat | What the jury sees |
|---|---|---|
| 0:00 to 0:30 | **The problem** | "Rafiq runs 6 sewing machines in Narayanganj. He has no data. Today, work reaches him through Facebook posts he never sees." One slide: about a quarter of households have no smartphone, and tender sites only push notices one way. |
| 0:30 to 1:15 | **Buyer posts and invites** | Nasrin (buyer) posts **T104: 2,000 school shirts**. The live SMS preview shows it fits in 70 Bangla characters. She pastes 3 of her own vendors' numbers into **Invite your vendors**. The admin routing log shows Banglalink → Applink (live) and one GP number → bulk SMS (stub, labelled). |
| 1:15 to 2:15 | **Button phone: join and sealed bid** | The button phone buzzes with the invite SMS. On stage, Rafiq dials the USSD code. Because he was invited, it joins him in 4 steps and drops him straight into T104. He enters price, days and quantity, says yes to "Joint bid" with 1 partner, and confirms with **OTP**. The screen shows "Sealed until 4:00 PM." |
| 2:15 to 2:45 | **Monetization in 30 seconds** | On USSD, Rafiq opens "My plan" and taps **Upgrade to Pro (airtime)**: Applink Subscription. On the web, he buys **Verified+** through CaaS. Pilot prices are on screen and labelled "to be validated." Bidding stays free. |
| 2:45 to 3:30 | **Unseal and compare** | The deadline passes (the admin fast-forwards the demo clock). The bids unlock. Sort by price, then toggle **Best overall** with the plain-words reason. Tags show "Invited," "Joint bid: 2 units" and "Verified+." Click **Download comparative statement** to show the PDF. |
| 3:30 to 4:00 | **Award and paper trail** | Nasrin awards Rafiq with OTP. The **work-order PDF** appears. The button phone gets the award SMS, and the others get "not selected." |
| 4:00 to 4:20 | **Completion and rating** | Fast-forward: both confirm completion by OTP and rate each other. Rafiq's profile now shows 1 completed job and 5★. |
| 4:20 to 5:00 | **Why we win and what's next** | "Five Applink APIs, each essential. No Bangladeshi competitor we found offers USSD bidding." Show the roadmap: multi-operator reach, e-GP on-ramp, the BKMEA subcontract exchange. Close on the tagline. |

**2-minute video cut (submission):** problem (10s), post and invite (20s), USSD join and bid with OTP (35s), unseal, compare and statement (25s), award, work order and SMS (20s), plans, Verified+ and why we win (10s). It must visibly show Applink SMS, USSD and OTP working.

---

## 14. Potential challenges and solutions

| Challenge | Solution |
|---|---|
| About 8 days to build | Strict MVP table and cut order (section 10). Mock server from day one. Reuse Django Admin. |
| Applink approval delays | Build against the mock server, and label anything not live as "sandbox" in the video |
| Subscription or CaaS not available in time | The plan and badge logic works without billing. Show the sandbox, and say so honestly. |
| Applink SMS reaches only Banglalink (19.9%) | The website works for everyone. The pluggable alert layer, with bdapps and bulk-SMS adapters designed and stubbed, is switched on after the hackathon. |
| USSD sessions time out (about 2 minutes) | Short flows, saved partial answers, resume by tender ID. The join-from-invite path skips steps. |
| Bangla SMS fits only 70 characters | Short templates with tender IDs. Fallback in Bangla written in English letters. |
| Cold start | The vendor-invite loop (buyers bring supply), seeded public notices, and anchor buyers onboarded by hand |
| Willingness to pay unknown | Free bidding. All prices labelled pilot. A WTP test in December. |
| Fraud and trust | Section 9, and honesty about remaining gaps |
| Live-demo network failure | Pre-recorded backup clip for every beat, and a hotspot on a second operator |
| Two codebases | Shared OpenAPI schema, and one owner per side |

---

## 15. Naming

**Brief:** a coined name (not a real English or Bangla word) that is short, easy to say in Bangla and English, and unique enough to rank on search. **Kajer Dak stays the working name.** The recommendation below is a proposal only.

Checks were run on 22 Nov 2026:
- **.com:** a Verisign RDAP lookup. "Not found" means no registration exists, so the name is very likely available.
- **.com.bd / .bd:** DNS queries to the `.bd` zone. NXDOMAIN means no delegated domain. A name can be registered but not delegated, so confirm on BTCL's domain portal before relying on it. Open `.bd` second-level registration rules vary, so `.com.bd` is the practical target.
- **Web:** an exact-match web search for an existing company or brand.
- **Trademarks:** **not verified.** The Bangladesh DPDT trademark database could not be checked online, so check it before any public launch.

| Name | Say it | Meaning or origin hint | .com | .com.bd / .bd | Exact-name web search |
|---|---|---|---|---|---|
| **Tendaak** ⭐ | TEN-daak (টেনডাক) | *Tender* + *daak* (call): "the tender calls you." It echoes Kajer Dak, so it carries the brand story over. | Not registered (RDAP 404) | No DNS delegation for either | No company or brand found; only scattered slang and unrelated noise. Low competition. |
| **Kajodaak** | KA-jo-daak (কাজোডাক) | A contraction of *kajer daak*: keeps the heritage in one coined word | Not registered | No DNS delegation | No brand found (closest hits are unrelated Sanskrit and Marathi words). Very low competition, but 8 letters long. |
| **Bidaak** | bi-DAAK (বিডাক) | *Bid* + *daak*: "the call to bid" | Not registered | No DNS delegation | A Sudanese-Arabic phrase ("do you want?") and a French travel agency "Bidaïak." No B2B or BD conflict. |
| **Dakbid** | DAAK-bid (ডাকবিড) | *Daak* + *bid* | Not registered | No DNS delegation | A defunct link-bid directory DakBid.com (seen in DNS until 2014) and a street in Samarkand. Weak but existing history. |
| **Kajeeo** | ka-JEE-o (কাজিও) | Playful from *kaj* (work) | Not registered | No DNS delegation | Only an email handle and a novel-character typo. Clean, but the meaning is less obvious. |
| **Tendoka** | ten-DO-ka (টেনডোকা) | *Tender* + a Bangla-sounding ending | Not registered | No DNS delegation | Fictional anime character surname (Ranma ½, Gamers!). No company found. |
| **Bidraa** | BID-raa (বিডরা) | *Bid* + *-ra* (the Bangla plural ending: "the bidders") | Not registered | No DNS delegation | Only a gamer tag. Clean, but the double "a" spelling is easy to mistype. |

**Checked and rejected:**
- **Daakto:** a real Bangla verb form (ডাকতো, "used to call").
- **Kaazly:** too close to **Kaajly** (kaajly.com), an existing Bangladesh local-services marketplace.
- **Kajzo:** a Nufarm insecticide brand.
- **Bidbari:** the Azerbaijani event platform "Bidbary" and Australia's BIDBARI PTY LTD.
- **Daakzo:** a developer's alias with an existing website.
- **Kajbid:** a village in Iran.
- **Already registered as .com:** Daakio, Kajdo, Bidlo, Kajora, Bidoya, Tendro, Bidzo, Quotra, Kajolo, Dakora, Kajoni, Kajmo, Daakly, Biddak, Kajaro, Dakova, Bidaro, Kaajly, Tendaro and Daakon.

**Top pick: Tendaak.**
- **Short:** 7 letters, 2 syllables, and the same pronunciation in Bangla and English.
- **SEO:** it contains the search intent "tender" without being the generic word, which makes it a unique, ownable token with no existing brand. The `.com` and `.com.bd` both appear free.
- **Story:** it keeps the Kajer Dak idea ("the call comes to you"). The tagline transfers directly: *Tendaak: tenders that find you, even on a button phone.*

**Runner-up: Kajodaak**, if the team wants to keep the Bangla heritage front and centre.

**Next steps before adopting:**
1. Register `tendaak.com` and `tendaak.com.bd` (BTCL) the same day.
2. Grab the social handles.
3. Search the DPDT trademark journal.
4. Use "Tendaak (formerly Kajer Dak)" in the proposal only if the team agrees before 30 Nov. Otherwise keep Kajer Dak for the competition and rebrand after it.

---

## 16. Future expansion (beyond the 12-month roadmap)

- Escrow and milestone payments through a licensed bKash, Nagad or bank partner (only if users ask; the off-platform model stays the default)
- Government partnership for small-value public RFQs through the e-GP on-ramp
- Regional expansion to similar markets with button-phone suppliers and carrier billing
- Supplier performance analytics and a public "trusted supplier" index
- An open API for ERP and accounting tools, so buyers' own systems can post tenders

---

*Prepared for Team [Name], AppQuest 2.0 (Community & Industry or Inter-University track). v2, 22 Nov 2026. v1 is kept as `masterplan-v1.md`.*
