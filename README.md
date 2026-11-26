# VendorNest

Sealed-bid tendering for Bangladeshi SMEs. A buyer posts a tender on the web, invites vendors by SMS, and opens every bid at the same deadline. A vendor can bid from a feature phone over USSD. Seller plans use a recorded consent and Applink’s two-step mobile-account charge.

The product name is VendorNest. It replaces the working names Kajer Dak, Tendaak and BidMart.

## Run

```bash
docker compose up --build
```

- Web: http://127.0.0.1:43123
- API: http://127.0.0.1:8741/api/health/
- Postgres: `127.0.0.1:54329` (user, password and database `vendornest`)

The stack uses the host network so those ports are the processes themselves, not a second mapping.

The first start migrates the database and loads the demo. Applink is in **mock** mode, so nothing calls `api.applink.com.bd`.

Stop it with `docker compose down`. Add `-v` to drop the database volume.

### Demo seats

Password `demo1234`.

| Phone | Who |
| --- | --- |
Password is not used. In mock mode the sandbox signing code is `123456`.

| Phone | Who |
| --- | --- |
| 01911000001 | Nasrin School Group, buyer |
| 01911000002 | Rafiq Tailors, seller, trade licence reviewed |
| 01911000003 | Mitu Press, seller |
| 01911000004 | Hasan Packaging, seller, referral code HASAN |
| 01911000009 | VendorNest desk, staff |

These numbers are Banglalink (`019`), so SMS uses the Applink adapter. A Grameenphone number is logged as "would send via bulk SMS" and is not sent.

`T104` is 2,000 school shirts and stays open for about eight minutes. `T098` is already closed, with two bids, for the comparative statement. `P201`–`P204` are seeded public notices with a source and no bidding.

Seller plans are Free (৳0, 2 alerts a week), Pro (৳30) and Pro+ (৳99). Each paid figure is labelled a pilot price.

### Five-minute walkthrough

1. Sign in as Rahim. Open **MS rod, VN-1042** and send the SMS invite. The Bangla text lands in the simulator inbox as one UCS-2 part.
2. Open **Simulator**. Set the handset to `01711000002` and dial `*141#`. Open the tender, enter an amount and the days, and seal the bid. The screen is plain ASCII.
3. Return to MS rod. The bid is counted. The amount is not shown.
4. Open **Cement, VN-1038**. Both prices and the badges are visible. Download the comparative statement.
5. Award a vendor and download the work order.
6. Sign in as Nusrat. On **Seller plans**, tick the consent line (amount, BDT, monthly), continue, and enter OTP `123456`. `P1003` means the OTP was sent and nothing has been charged. The plan turns on only after the mock charging notification.
7. Sign in as Hasan. Request a **client waiver** for `01711000001`. Sign back in as Rahim and approve it. No charge is sent.

`VN-1042` stays open for about eight minutes after startup. The scheduler then opens it on its own. Restarting the stack moves that deadline forward again if the tender is still open. An awarded tender is left as it is.

## Environment

Mock mode needs no secrets. For a real Applink application, copy `.env.example` and export the variables before `docker compose up`. Credentials are read from the environment. They are not in source, and the browser bundle has no `VITE_` secret.

| Variable | Purpose |
| --- | --- |
| `APPLINK_MODE` | `mock` (default), `limited`, or `live` |
| `APPLINK_APP_ID` | Application id from the Applink portal |
| `APPLINK_PASSWORD` | API key emailed when the application is approved |
| `APPLINK_SMS_SEND_URL` | Set only if SMS is provisioned |
| `APPLINK_USSD_SEND_URL` | Set only if USSD is provisioned |
| `APPLINK_SUBSCRIPTION_SEND_URL` | Register and unregister |
| `APPLINK_CAAS_DEBIT_URL` | `POST /caas/direct/debit` — sends the OTP, does not take the money |
| `APPLINK_CAAS_OTP_VERIFY_URL` | `POST /caas/otp/verify` — the money moves here |
| `APPLINK_SMS_SOURCE` | Optional provisioned sender alias. Leave empty to use Applink’s default |
| `APPLINK_USSD_CODE` | Shown on menus and SMS. Default `*141#` is the sample from the Applink docs |
| `APPLINK_WHITELIST` | Numbers allowed when mode is `limited` |
| `APPLINK_CALLBACK_IPS` | Source IPs allowed to post callbacks. Empty does not enforce a list |
| `DEMO_OTP` | Mock mode only. Default `123456` |
| `DJANGO_SECRET_KEY` | Set a real value on the VPS |

An unset service URL means that API is not enabled. The client refuses the call instead of inventing a host.

## What is mocked

With `APPLINK_MODE=mock`:

- SMS send, USSD send, subscription register/unregister, CaaS debit and CaaS OTP verify return the published status shapes and do not leave the machine.
- CaaS debit returns `P1003` and a `requestCorrelator`. The plan is not active.
- OTP `123456` verifies. Any other OTP is `E1850`. The hint is shown only in mock mode.
- After a successful verify, the app delivers a charging notification through the same settlement function the live callback uses. `paidAmount` must match the plan price.
- The USSD/SMS simulator page is on. It is disabled when mode is `live`.
- `limited` mode is not fully mocked: numbers outside `APPLINK_WHITELIST` are refused locally with `E1343` and are not sent. Numbers on the list are sent to the configured URLs.

Live callbacks, when you register them, are:

- `POST /api/applink/ussd/receive/`
- `POST /api/applink/sms/receive/`
- `POST /api/applink/sms/report/`
- `POST /api/applink/subscription/notify/`
- `POST /api/applink/caas/charging-notification/`

Each one answers `{"statusCode":"S1000","statusDetail":"Success"}` and dedupes. The USSD screen is a separate `POST /ussd/send`, not the acknowledgement body. USSD sessions are rows with a two-minute TTL. Charging is refused inside a USSD session.

Bangla SMS is UCS-2 (70 characters, then 67 per extra part). Applink does not publish a UCS-2 encoding value (`0`, `240`, `245` only), so those messages omit `encoding`. That choice is unverified against a live send.

## Tests

Backend, from `backend/` with `USE_SQLITE=1` (pytest sets this itself when launched under pytest):

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pytest
```

Web, against a running stack:

```bash
cd frontend
npm install
npx playwright install chromium
npx playwright test
```

## VPS

Applink rejects calls from an IP that is not on the application’s list (`E1303`). Use a static-IP VPS.

1. Point DNS at the VPS and terminate TLS in front of the stack (Caddy or nginx). Callback URLs must be HTTPS with a complete certificate chain. Register the five paths above in the Applink portal before you depend on them.
2. Set `APPLINK_MODE=limited` until the numbers you test with are whitelisted in the portal (`E1343` otherwise). Then `live` if the application is fully approved.
3. Set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, and `ALLOWED_HOSTS` to the hostname.
4. Find the egress address with `curl -4 https://api.ipify.org` **on the VPS** and add it in the portal.
5. Ask `support@applink.com.bd` for the current callback source IPs and set `APPLINK_CALLBACK_IPS`.
6. Do not put the password in an image, a log, or a `VITE_` variable. `docker compose` reads a root `.env` for interpolation; keep that file on the server only.
7. `docker compose up -d --build`. The scheduler container opens tenders whose deadline has passed. Celery and Redis are not part of this version.

## Layout

- `backend/` — Django and Django REST framework. Apps: `accounts`, `marketplace`, `gateway`, `billing`.
- `frontend/` — React (Vite).
- `docs/` — spec, assumptions, and the canonical context note.
- `.agents/vendor/Applink-as-a-Skill/` — the Applink contract, gitignored. Install with `sh .agents/install-skills.sh`.

## Font

Bangla on the web and in the PDFs uses Hind Siliguri (Indian Type Foundry, SIL Open Font License). The licence is in `backend/assets/fonts/OFL.txt`. Latin text falls back to the system UI stack.
