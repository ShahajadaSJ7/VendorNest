# Assumptions

`docs/MASTER_PROJECT_CONTEXT.md` is the canonical spec (Q15). Where section 27 is open, the choice below is what this build does.

**Q16 is resolved.** The team chose **VendorNest** as the final name. It replaces Kajer Dak, Tendaak and BidMart. `docs/MASTER_PROJECT_CONTEXT.md` records that at the top and in D16 and Q16.

The visual system stays the minimal Apple-like UI from the build request (neutral paper, one blue accent, Hind Siliguri). Section 11.2's deck palette (forest, teal, marigold) is not applied.

| ID | Choice in this build |
| --- | --- |
| Q1 | Signing codes are app-side. Mock mode accepts `123456` and labels it a sandbox code. Applink `/otp/request` is not used per bid, because that call registers a subscription. |
| Q6 | Bid price is the total in whole taka, not per piece. USSD says "BDT", not "Tk" or "৳". |
| Q7 | The signing code is entered in the same USSD session. The demo code is fixed, so the session does not wait on a real SMS. |
| Q8 | The bring-your-client waiver skips the weekly **alert** quota for that buyer's tenders. Bidding stays free. The buyer claims the seller's referral code. |
| Q9 | Best overall uses placeholder weights: price 50, delivery 20, rating 15, verification 10, completed jobs 5. A seller with no stars is called "new seller". |
| Q10 | Pro is 10 matched alerts a week. Pro+ is 30. Both are 30 minutes earlier than Free. Week resets on Monday, Asia/Dhaka, are not automated yet. |
| Q11 | Invites are not hard-capped in this build. They are still fixed-template SMS and logged. |
| Q15 | This file and the app follow `docs/MASTER_PROJECT_CONTEXT.md`. |
| Q16 | Resolved. The product name is VendorNest. |
| Q20 | Seeded public notices do not send SMS and do not use alert quota. |
| Q21 | After close, a seller sees only their own bid on the tender. The buyer sees the comparison. |
| Q23 | The bid count is shown before the deadline. Bid rows are not. |
| Q29 | PDFs use ReportLab with Hind Siliguri. Web auth is a DRF token after the signing code. The React app keeps its own string table instead of a second i18n library. |
| Q33 | Tenders and bids live in `marketplace`, Applink in `gateway`, plans in `billing`. The tree is not split into the six app names in AGENTS.md. |
| Q35 | `can_buy` and `can_sell` on one account. `role` remains for the demo seats and staff. |

Django apps stay in `backend/` and the site in `frontend/` (AGENTS.md says `web/`).

Completion ratings, featured boost (Applink CaaS, ৳20 pilot), verified-reach (free for an anchor's first 3 tenders, then a mocked ৳1,500 Applink charge inside the ৳1,500–৳3,000 band), and the Django Admin licence queue are in. The 30-minute alert delay is still described on the plan screen and is not a running job (Q10).

Q12 assumption: featured boost is ৳20, and Dhaka neighbours Gazipur and Narayanganj. Verified-reach live collection stays invoice or bKash later; the demo settles the paid case through the Applink mock.
