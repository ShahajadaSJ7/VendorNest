# Kajer Dak (কাজের ডাক): Masterplan

> **Tenders that find you, even on a button phone.**
> টেন্ডার আসবে আপনার কাছে, বাটন ফোনেও।

A high-level blueprint for the Kajer Dak build. It covers the AppQuest 2.0 hackathon version (submission 30 Nov 2026, production-ready by 16 Dec 2026) and the foundations needed to grow it into a real business afterwards. There is no code here, only the concepts, the decisions and the reasons behind them.

---

## 1. App overview and objectives

**What it is.** Kajer Dak is a B2B tender and bidding platform for Bangladesh. Businesses post contracts, such as 5,000 custom shirts, signboards for a district or printing for an event. Matching small businesses get an SMS alert and bid from any phone: through a USSD menu on a button phone, or on the website.

**Why it exists.** Private, small and local B2B contracts are scattered across newspaper ads, Facebook groups, WhatsApp and personal connections. Small suppliers, especially low-data, Bangla-first ones, miss them. Buyers get too few bids and can't easily judge who is trustworthy.

**Objectives**
1. **Hackathon:** a working, live demo that makes Applink central to the product (Applink integration is worth 20% of the score, and innovation 25%).
2. **Business:** solid foundations (accounts, data model, the Applink layer) so the same codebase can go live after the finale and grow.
3. **Impact:** give SMEs with only a basic phone a fair shot at contracts (SDG 9 and 12).

**Competition fit:** Theme 3, Next-Gen Commerce & Industrial Automation, in Category 09, Industry 4.0 & Supply Chain Logistics.

---

## 2. Target audience

| Who | What they need | How they use Kajer Dak |
|---|---|---|
| **Small sellers**: tailoring units, printers, sign makers, packaging shops (first focus: Dhaka and Narayanganj) | To hear about relevant work quickly and bid without hassle | SMS alerts plus USSD bids; optional web profile |
| **Buyers**: schools, NGOs, clinics, event companies, RMG factories outsourcing overflow, real estate developers | More, better bids from trustworthy suppliers, with less effort | Web dashboard to post tenders, compare bids and award |
| **Admin**: the Kajer Dak team | To keep the marketplace honest | Admin panel to verify businesses and moderate tenders |

**Hero persona:** Rafiq runs a 6-machine tailoring unit in Narayanganj. He has a cheap phone and patchy data, and thinks in Bangla. If it doesn't work on his phone in under a minute, it doesn't work.

---

## 3. Core features and functionality

### 3.1 Accounts
- **One business account can both post tenders and bid.** A printer can sell signage *and* buy fabric.
- Accounts created by USSD start in seller mode by default. Posting is turned on from the website.
- **Verification:** the business uploads a trade license, and an admin reviews it and grants a "Verified" badge. The badge honestly means *"trade license reviewed by our team."*

### 3.2 Seller onboarding (both routes)
- **Quick USSD join (about 30 seconds):** dial the code, then pick a category, a district and a business name, then confirm with an OTP.
- **Optional web profile:** photos, a portfolio, capacity, address, trade license upload and the bid history.

### 3.3 Tenders (buyer side)
- Post a tender with a title, category, district, quantity, specs or attachments, deadline, delivery window and an optional budget range.
- Every tender gets a short ID (for example **T104**) so it fits in an SMS and can be typed into USSD.
- Tender status moves from Draft to Open, then Closed (bids revealed), then Awarded, then Completed (or Cancelled).

### 3.4 Matching and alerts
- Sellers subscribe to one or more **category × district** combinations.
- When a tender opens, every matching seller gets a short Bangla **SMS alert** with the tender ID and the USSD code.
- Alerts are throttled, so nobody gets spammed.
- Subscribers to the paid alert plan get alerts first, or get more of them.

### 3.5 Bidding
- **USSD bid flow:** dial the code, enter the tender ID, see a short summary, then enter a price, delivery days and the quantity they can supply, then confirm with an OTP.
- **Web bid:** the same fields, plus a note and attachments.
- **Sealed bids:** nobody, including the buyer, sees any bid until the deadline. Every bid is **OTP-signed and timestamped**, so it can't be faked or denied later.
- A seller can revise a bid before the deadline. Every revision is logged.

### 3.6 Bid review and award
- At the deadline, the bids unlock automatically.
- **Default sort is by price**, lowest first.
- Each bid also shows a **weighted score**. Price has the biggest weight, then delivery time, rating, verification and completed-job record. One tap switches the sort to **"Best overall."**
- The score is explained in plain words, for example "Best overall: lowest price band, 12-day delivery, 4.8 ★, Verified."
- The buyer awards a bid and confirms with an OTP. The winner gets an **award SMS**, and the other bidders get a polite "not selected" SMS.

### 3.7 Completion and reputation
- After delivery, both sides confirm completion with an OTP, and then rate each other.
- Ratings and the number of completed jobs feed the reputation and the weighted score.

### 3.8 Monetization (no contract money on the platform)
- Contract payments happen **off-platform**, through bank, bKash or Nagad, directly between businesses.
- Kajer Dak earns only through Applink:
  - **Subscription API:** a daily or weekly alert plan billed to airtime.
  - **CaaS:** a small per-bid fee (it also stops spam bids) and a "featured tender" boost for buyers.
- Prices are to be decided after user interviews, and are shown as ৳[TBD] until then.

### 3.9 Admin
- Verification queue (approve or reject a trade license), tender moderation, user suspension, fraud flags and basic stats.

---

## 4. Applink integration (central, not decorative)

| API | Job in Kajer Dak | What breaks without it |
|---|---|---|
| **SMS** | Tender alerts, award and not-selected messages, deadline reminders | Sellers never hear about tenders |
| **USSD** | Seller sign-up, browsing open tenders and bidding from any phone | Button-phone sellers are locked out |
| **OTP** | Sign-up, plus signing every bid, award and completion | Bids can be faked or denied |
| **Subscription** | Paid alert plan billed to airtime | No recurring revenue |
| **CaaS** | Per-bid fee and featured-tender boost | No spam filter, and less revenue |

**Build order:** SMS, then USSD, then OTP (all three must work end to end for the 30 Nov video), then Subscription, then CaaS.

**Rules everyone agreed on in the stack debate**
1. **A fixed server IP address.** Applink only accepts calls from a provisioned IP, and an unregistered one gets error `E1303`. Host on a VPS with a static IP and register it with Applink.
2. **USSD sessions live in the database (or Redis), never in server memory.** Applink's own guide warns that in-memory sessions break on restarts and when you scale.
3. **Answer fast, then work in the background.** Reply to USSD and SMS callbacks immediately, and push slow work (SMS fan-out, charging) to background jobs.
4. **Handle every callback once.** Applink can resend callbacks, so record each request ID and ignore repeats. This matters most for charging.
5. **Keep Bangla SMS short.** Bangla text uses Unicode, which fits only 70 characters in a single SMS, so alerts rely on short tender IDs.

**Admin steps (send these first):** email support@applink.com.bd for SP account approval, then again for app approval, at least 2 days before integrating. Use the Applink-as-a-Skill repo and its mock server for local testing.

---

## 5. High-level technical stack

Chosen after a three-way stack debate. Your team knows Python, which decided it.

| Layer | Choice | Why |
|---|---|---|
| Website (buyers and sellers) | **React** (a Vite app), mobile-first, Bangla and English | Fast, modern UI, and it looks good to judges |
| Backend API | **Django + Django REST Framework** | The team knows Python, there's a mature ecosystem, and Applink's Python handlers port directly to Django |
| Admin | **Django Admin** | Verification queue and moderation for free |
| Database | **PostgreSQL** | Reliable, relational (tenders, bids and ratings are all linked), portable |
| Background jobs | **Hackathon:** Django management commands plus system cron (bid unsealing, alert fan-out). **Sprint (6 to 16 Dec):** Celery + Redis with celery-beat | Start simple, and scale when live traffic arrives |
| USSD session store | A Postgres table at first, Redis later | Survives restarts and works with multiple servers |
| File storage | Server disk at first, then S3-compatible object storage | Trade licenses and tender attachments |
| Hosting | A VPS with a **static IP** in Dhaka, Singapore or Mumbai | Required by Applink, and close to users |
| Languages | Django i18n (`bn`, `en`) plus React i18n | Bangla first |

**Alternatives we considered**
- **Next.js + Supabase** is the fastest single codebase, but Vercel hosting complicates the fixed IP.
- **Laravel** has the cheapest local hosting and a great admin, but the team doesn't know PHP.

---

## 6. Conceptual data model

```mermaid
erDiagram
    BUSINESS ||--o{ USER : "has members"
    BUSINESS ||--o{ SUBSCRIPTION_PREF : "follows category x district"
    BUSINESS ||--o{ TENDER : posts
    BUSINESS ||--o{ BID : places
    TENDER ||--o{ BID : receives
    TENDER ||--o| AWARD : "ends in"
    AWARD ||--o{ RATING : "produces"
    BUSINESS ||--o{ VERIFICATION : "submits"
    BUSINESS ||--o{ APPLINK_EVENT : "triggers"
```

- **Business:** name, phone (the main identity), district, categories, verified status, rating, completed-job count, account modes (seller and/or buyer)
- **User:** a person who can act for a business (phone, role)
- **Subscription preference:** category × district, plus alert plan (free or paid) and its status
- **Tender:** short ID, buyer, category, district, quantity, specs, attachments, deadline, delivery window, budget range, status
- **Bid:** tender, seller, price, delivery days, quantity, note, OTP signature reference, timestamp, version history
- **Award:** tender, winning bid, OTP confirmations from both sides, completion status
- **Rating:** from, to, award, stars, comment
- **Verification:** trade license file, reviewer, decision, notes
- **USSD session:** session ID, phone, current menu step, partial answers, expiry (about 2 minutes)
- **Applink event log:** every SMS, USSD, OTP, subscription and charge request and callback, with its request ID (for deduplication, audit and debugging)

---

## 7. User interface design principles

1. **Bangla first, English second.** Everything is translated, and Bangla is the default for SMS and USSD.
2. **Built for a phone with weak data.** Small pages, few images, large tap targets.
3. **Three taps or fewer** for the most common actions.
4. **Use the user's own numbers and words.** Show prices in ৳, write dates in local style, and avoid jargon like "RFQ."
5. **Show trust everywhere.** Verified badges, ratings and completed jobs appear next to every name.
6. **The look of the deck carries over:** deep green and teal with a warm orange accent, Hind Siliguri for Bangla.

### Key screens

**On USSD (button phone)**
1. **Main menu:** 1. Open tenders 2. Bid by tender ID 3. My bids 4. My alerts 5. Join or Profile
2. **Join:** category list, then district list, then business name, then OTP confirmation
3. **Tender summary:** "T104: 5,000 shirts, Dhaka, deadline 28 Nov. 1. Bid 0. Back"
4. **Bid entry:** price, then delivery days, then quantity, then "Confirm ৳X, Y days? 1. Yes 2. Edit," then OTP
5. **My bids:** tender ID, status (sealed, won, lost)

**On the website (sellers)**
6. **Home feed:** matching open tenders as cards (category, district, deadline, quantity), with a big "Bid" button
7. **Tender detail:** specs, attachments, buyer badge and rating, and the bid form
8. **Profile:** photos, portfolio, trade license upload, rating, completed jobs
9. **Alert settings:** category × district picker and the paid plan upgrade

**On the website (buyers)**
10. **Dashboard:** my tenders by status, bid counts and deadlines
11. **Post a tender:** a single-page form with live preview of the SMS alert
12. **Bid comparison:** sorted by price by default, with a "Best overall" toggle. Each row shows price, delivery days, rating, verified status, the weighted score and the reason in plain words. Award button with OTP.
13. **Completion:** confirm delivery, then rate the seller

**Admin (Django Admin)**
14. **Verification queue**, tender moderation, fraud flags, Applink event log

---

## 8. Security and trust

| Risk | Defense |
|---|---|
| Fake accounts | Phone plus OTP at sign-up, and one account per phone number |
| Fake tenders or harvesting phone numbers | Posting requires a verified or OTP-confirmed business, tenders are moderated, and seller numbers are never shown to buyers before an award |
| Spam bids | CaaS bid fee, rate limits, and one active bid per seller per tender |
| Bid leaking or rigging | Bids sealed until the deadline, OTP-signed timestamps, an audit log of every view and edit, and buyer ratings by sellers. This isn't fully solvable, and we say so openly. |
| Faked trade licenses | Manual review, and the badge text is honest. Real KYC is on the roadmap. |
| Payment disputes | No money on the platform. OTP-confirmed completion and two-way ratings build reputation. |
| Callback spoofing | Accept callbacks only from Applink IPs, validate the app ID and password, and deduplicate by request ID |
| Data protection | HTTPS everywhere, hashed secrets, Applink credentials kept in environment variables (never in the GitHub repo), minimal personal data |
| Admin abuse | Separate admin roles and an audit log of admin actions |

---

## 9. Development phases and milestones

### Phase 0: Setup (by 22 Nov)
- Send both Applink approval emails. Create the repo and a project board. Set up the VPS and its static IP. Run the Applink mock server locally.

### Phase 1: Hackathon MVP (23 to 30 Nov)
**Must-have**
- Business accounts with OTP sign-up (web and USSD)
- Category × district subscriptions
- Post a tender (web), with short tender IDs
- SMS alerts to matching sellers
- USSD flow to browse and bid
- Sealed bids, unsealed automatically at the deadline
- Bid comparison sorted by price, plus the weighted score toggle
- Award with OTP, plus award and not-selected SMS
- Django Admin verification queue and badge
- Seeded demo data (real-looking tenders and sellers), Bangla UI

**Nice-to-have (only if time allows)**
- Subscription alert plan, CaaS bid fee, ratings after completion, seller portfolio, Bangla and English toggle

**Deliverables:** an 8-page proposal PDF, the GitHub repo, a 2-minute demo video in English showing Applink working (SMS, then USSD bid, then award), and a deployed URL.

### Phase 2: Finalist sprint (6 to 16 Dec)
- Switch to live Applink APIs. Turn on Subscription billing and CaaS. Move to Celery and Redis. Harden fraud checks. Act on jury feedback. Rehearse the live demo.

### Phase 3: Pilot (months 1 to 3 after the finale)
- Go live on Applink. Onboard about 20 buyers and the first 100 sellers in apparel, printing and signage in Dhaka and Narayanganj. Interview users and set prices.

### Phase 4: Grow (months 4 to 6)
- More categories (packaging, events), more districts (Chattogram, Gazipur), a premium verification tier, and partnerships with trade associations.

---

## 10. Potential challenges and solutions

| Challenge | Solution |
|---|---|
| Only 8 days to build | Strict must-have list, a mock server from day one, and reuse of Django Admin |
| Applink approval delays | Send the emails now, and build against the mock server meanwhile |
| SMS and USSD reach may be limited to Banglalink numbers | The website works for everyone. Confirm the reach during the 24 to 30 Nov mentoring. |
| USSD sessions time out (about 2 minutes) | Keep flows short, save partial answers, and let sellers resume with the tender ID |
| Bangla SMS fits only 70 characters | Short templates with tender IDs, plus a fallback in Bangla written in English letters |
| No users on either side at launch | Start with one vertical. Seed public tender notices, clearly labelled with their source. Personally onboard the first buyers. |
| Fraud and trust | Section 8 defenses, and honesty about the gaps that remain |
| Two codebases (React and Django) | Shared API schema (OpenAPI), and one person owns each side |

---

## 11. Future expansion

- **Smarter matching:** recommend tenders and suggest fair prices from past bids (this is where Python pays off)
- **Escrow and milestone payments** through a licensed bKash, Nagad or bank partner
- **Real KYC:** a trade license database check, plus NID and TIN checks
- **Voice alerts (IVR)** for sellers who can't read well
- **Group bids:** small units combine their capacity for big orders
- **Native Android app** once the web version has proven demand
- **Partnerships** with trade associations and SME bodies, and with government e-GP for small-value tenders
- **Analytics for buyers:** price benchmarks and supplier performance

---

*Prepared for Team [Name], AppQuest 2.0 (Community & Industry or Inter-University track).*
