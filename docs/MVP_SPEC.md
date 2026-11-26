# VendorNest MVP

SMS and USSD tendering for Bangladeshi SMEs. Buyers post a tender on the web, invite vendors by SMS, and open sealed bids at the deadline. Vendors bid by USSD or on the web. Seller plans are a mocked Applink subscription: consent, then the CaaS OTP charge. A bring-your-client waiver skips that charge.

## Roles

- Buyer — posts tenders, invites, opens bids, awards a work order, approves a waiver.
- Vendor — bids, requests a badge, takes a plan, requests a waiver.
- Staff — approves or rejects a trade-licence badge.

## Demo seats

Password `demo1234` for each.

| Phone | Business | Role |
| --- | --- | --- |
| 01711000001 | Rahim Traders | Buyer |
| 01711000002 | Karim Steel | Vendor, trade licence verified |
| 01711000003 | Nusrat Packaging | Vendor, licence pending |
| 01711000004 | Hasan Logistics | Vendor |
| 01711000009 | VendorNest desk | Staff |

## Tenders

- `VN-1042` MS rod, 500 kg, Dhaka. Open. Deadline about eight minutes after startup. No bids yet.
- `VN-1038` Cement, 200 bags, Chattogram. Already opened. Karim BDT 184,000 in 5 days. Nusrat BDT 191,500 in 4 days.

## Five-minute walkthrough

1. Sign in as Rahim Traders. Open MS rod and send the SMS invite. The Bangla text appears in the simulator inbox, one UCS-2 part.
2. Open the simulator. Dial `*141#` as `01711000002`. Choose the tender, enter an amount and the days, and seal the bid.
3. Back on MS rod, the bid count goes up and the amount is not shown.
4. Open cement. The comparative statement shows both prices and the badges. Download the PDF.
5. Award Karim (or Nusrat) and download the work order PDF.
6. Sign in as Nusrat. On Seller plans, tick the consent line, continue, and enter OTP `123456`. The plan stays inactive on `P1003` and becomes Starter only after the mock charging notification.
7. Sign in as Hasan. Request a client waiver for `01711000001`. Sign in as Rahim and approve it. No charge is created.

The scheduler also opens MS rod by itself once the deadline passes.
