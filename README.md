# VendorNest

VendorNest is a sealed-bid tender desk for Bangladeshi SMEs. A buyer posts a tender on the web. Suppliers bid on the web, by texting `vnest` to **21213**, or by dialing **\*213\*847#**. Prices stay hidden until the deadline. The phone company side is Applink (hSenid Mobile, on Banglalink).

You can run the whole demo on a Windows laptop. Mock mode does not call Applink and does not need an API key.

## Run it on Windows

1. Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) and leave it running. Install [Git](https://git-scm.com/download/win) if `git` is not already in PowerShell.
2. Open PowerShell and clone the project:

```powershell
git clone https://github.com/ShahajadaSJ7/VendorNest.git
cd VendorNest
docker compose up --build
```

The first start downloads images, migrates Postgres, and loads the demo. Leave that window open.

3. In a browser open:

- Site: http://127.0.0.1:43123
- API health: http://127.0.0.1:8741/api/health/
- Postgres, if you want a client: host `127.0.0.1`, port `54329`, database `vendornest`, user `vendornest`, password `vendornest`

4. Stop it with Ctrl+C, then:

```powershell
docker compose down
```

`docker compose down -v` also deletes the database volume.

`docker compose up --build` works from a clean clone. You do not need a `.env` file until you leave mock mode.

## Sign in

Password for every demo seat is `demo1234`. The sandbox signing code is `123456`. On the sign-in page, **Send code** fills the code in mock mode. **Continue with password** uses `demo1234`.

| Phone | Who |
| --- | --- |
| 01911000001 | Nasrin School Group, buyer |
| 01911000002 | Rafiq Tailors, supplier, trade licence reviewed |
| 01911000003 | Mitu Press, supplier |
| 01911000004 | Hasan Packaging, supplier |
| 01911000009 | VendorNest desk, admin (`8801911000009`) |
| 01911000011 | Chattogram Coaching, second buyer |
| 01911000012 | Sylhet Print House, supplier |

Open **Desk** after you sign in. The counts, the monthly chart and the spend figure are added up from the database, not typed in by hand.

`T104` (2,000 school shirts) stays open for about eight minutes so you can place a sealed bid. `T098` is already closed, with two prices, so you can compare and award. Older tenders `H241`–`H246` are there so the charts are not empty.

## The phone

Open **Phone** while you are signed in. It is a handset, not a separate demo server.

- SMS: the message is posted to the same handler as `POST /api/applink/sms/receive/`. Text `vnest` and the reply is the welcome, with `*213*847#`. Text `vnest tenders` for open codes, `vnest YES` to turn alerts on (no charge), `STOP vnest` to stop.
- USSD: **Dial \*213\*847#** posts to the same handler as `POST /api/applink/ussd/receive/`. Then 1 browse tenders, 2 place a sealed bid, 3 my bids, 4 subscription. Subscription on USSD does not take money. A paid seller plan is confirmed on the web, where the amount is shown first.

The handset is switched off when `APPLINK_MODE=live`, so the demo cannot pretend to be the carrier.

## Live Applink

The real application is approved for testing. Put the application id and the API key only in `backend/.env`. That file is gitignored.

```powershell
copy backend\.env.example backend\.env
notepad backend\.env
```

Set `APPLINK_APP_ID` and `APPLINK_PASSWORD`. For a first live check use `APPLINK_MODE=limited` and put your test number in `APPLINK_WHITELIST`. The URLs in the example already point at `https://api.applink.com.bd`, which is the production host (Applink does not publish a second public sandbox host).

Start with that file:

```powershell
docker compose --env-file backend/.env up --build
```

Check the key from your own PC or from the server, without charging anyone:

```powershell
python scripts\live_smoke_test.py
```

The script calls subscriber base size, then sends one SMS to `8801911000009`. It does not call CaaS direct debit. It prints `statusCode` and `statusDetail`. It does not print the API key.

What the codes usually mean:

| statusCode | What to do |
| --- | --- |
| S1000 | That call worked. For an SMS, also read each destination's statusCode. |
| E1303 | This machine's public IP is not in the portal. The provisioned host is `37.111.200.207`. Run the script on that server, or add the printed `egress_ip` in the portal. |
| E1313 | Application id or API key was rejected, or the app is not active. |
| E1343 | That mobile number is not whitelisted. Limited Production only allows numbers you add in the portal. |
| E1331 | `APPLINK_SMS_SOURCE` is not a provisioned alias. Use `21213` or leave it empty. |
| P1003 | You should not see this from the smoke script. It means a CaaS OTP was sent and the money has not moved. Do not call debit again to retry. |

CaaS charging is two steps. `POST /caas/direct/debit` only sends an OTP (`P1003`). `POST /caas/otp/verify` is where the money moves, and the charging notification is the final answer. Never start a second debit to retry a wrong OTP.

## Deploy on an Oracle Cloud Always Free VM

Applink only accepts API calls from the IP you provision. The host already recorded for this app is **37.111.200.207**. A new VM has a different address until you put that address in the portal (or you point DNS at a VM that already uses 37.111.200.207).

1. Create an Always Free Ampere or AMD VM in Oracle Cloud, Ubuntu 22.04 or 24.04. Give it a reserved public IP.
2. In the subnet security list, and in the VM firewall (`iptables` or `ufw`), allow TCP **43123** (site) and **8741** (API). Applink must be able to reach port 8741.
3. On the VM:

```bash
sudo apt-get update
sudo apt-get install -y docker.io docker-compose-v2 git python3
sudo usermod -aG docker "$USER"
```

Log out and back in so the docker group applies. Then:

```bash
git clone https://github.com/ShahajadaSJ7/VendorNest.git
cd VendorNest
cp backend/.env.example backend/.env
nano backend/.env
```

In `backend/.env` set a long `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, `APPLINK_MODE=live` (or `limited`), the application id, and the API key. Then:

```bash
docker compose --env-file backend/.env up -d --build
python3 scripts/live_smoke_test.py
```

4. In the Applink portal, set the allowed host to this VM's egress IP (`curl -4 https://api.ipify.org` on the VM) if it is not already `37.111.200.207`.
5. Whitelist each test MSISDN while the app is in Limited Production.
6. Set the callback URLs below. Use the trailing slash. Applink must use a public address, not `localhost`.

Replace `<host>` with the VM's public IP:

- http://\<host\>:8741/api/applink/ussd/receive/
- http://\<host\>:8741/api/applink/sms/receive/
- http://\<host\>:8741/api/applink/sms/report/
- http://\<host\>:8741/api/applink/subscription/notify/
- http://\<host\>:8741/api/applink/caas/charging-notification/

The site for people is http://\<host\>:43123

If the portal refuses an `http://` callback, put a reverse proxy with a certificate in front of port 8741 and register the `https://` URL with the same path. The Django routes do not change.

## Tests

From `backend/`, with Python 3.12:

```powershell
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
.\.venv\Scripts\pytest
```

On macOS or Linux the executables are `.venv/bin/pip` and `.venv/bin/pytest`. Tests use SQLite and never call Applink.

## What the product does not do

Contract payments stay off the platform. Applink subscription and CaaS fees are the revenue. The browser never calls Applink. Credentials are read from the environment only.
