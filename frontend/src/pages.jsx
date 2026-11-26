import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { api, download, setSession } from "./api";
import { useLang } from "./i18n";

const SEATS = [
  ["01911000001", "Nasrin School Group", "Buyer"],
  ["01911000002", "Rafiq Tailors", "Seller"],
  ["01911000003", "Mitu Press", "Seller"],
  ["01911000004", "Hasan Packaging", "Seller"],
];

export function LandingPage({ user, onUser }) {
  const { t, lang } = useLang();
  return (
    <div className="grid-2">
      <div className="hero">
        <p className="eyebrow">{t("eyebrow")}</p>
        <h1>{t("hero")}</h1>
        <p className="lead">{t("lead")}</p>
        <div className="row">
          {user ? <Link className="btn" to="/tenders">{t("tenders")}</Link> : <Link className="btn" to="/sign-in">{t("signIn")}</Link>}
          <Link className="btn secondary" to="/simulator">{t("simulator")}</Link>
        </div>
        <div className="steps">
          <div className="step"><span className="num">1</span><div><h3>{t("step1")}</h3><p className="quiet">{t("step1b")}</p></div></div>
          <div className="step"><span className="num">2</span><div><h3>{t("step2")}</h3><p className="quiet">{t("step2b")}</p></div></div>
          <div className="step"><span className="num">3</span><div><h3>{t("step3")}</h3><p className="quiet">{t("step3b")}</p></div></div>
        </div>
      </div>
      <div className="stack">
        <article className="card">
          <p className="small quiet">{t("smsLabel")}</p>
          <p className="sms" lang="bn">VendorNest: VN-1042 বিড করুন *141# কোড দিয়ে।</p>
        </article>
        <article className="card stack">
          <h2>{t("demo")}</h2>
          <p className="small quiet">{t("demoHint")}</p>
          {SEATS.map(([phone, name, role]) => (
            <SeatButton key={phone} phone={phone} name={lang === "bn" ? name : name} role={role} onUser={onUser} />
          ))}
        </article>
      </div>
    </div>
  );
}

function SeatButton({ phone, name, role, onUser }) {
  const navigate = useNavigate();
  const [busy, setBusy] = useState(false);
  async function enter() {
    setBusy(true);
    try {
      await api("/api/auth/otp/", { method: "POST", body: { phone, step: "request" } });
    const data = await api("/api/auth/otp/", { method: "POST", body: { phone, otp: "123456" } });
      setSession(data.token, data.user);
      onUser(data.user);
      navigate("/tenders");
    } finally {
      setBusy(false);
    }
  }
  return (
    <button className="btn secondary" type="button" onClick={enter} disabled={busy}>
      {name} · {role} · {phone}
    </button>
  );
}

export function SignInPage({ onUser }) {
  const { t } = useLang();
  const navigate = useNavigate();
  const [phone, setPhone] = useState("01911000001");
  const [otp, setOtp] = useState("");
  const [hint, setHint] = useState("");
  const [error, setError] = useState("");

  async function submit(event) {
    event.preventDefault();
    setError("");
    try {
      const data = await api("/api/auth/otp/", { method: "POST", body: { phone, otp } });
      setSession(data.token, data.user);
      onUser(data.user);
      navigate("/tenders");
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <div className="grid-2">
      <form className="card form" onSubmit={submit}>
        <h1>{t("signIn")}</h1>
        {error && <p className="alert" role="alert">{error}</p>}
        <div className="field">
          <label htmlFor="phone">{t("phone")}</label>
          <input id="phone" inputMode="tel" autoComplete="username" value={phone} onChange={(e) => setPhone(e.target.value)} required />
        </div>
        <div className="field">
          <label htmlFor="otp">Signing code</label>
          <input id="otp" inputMode="numeric" autoComplete="one-time-code" value={otp} onChange={(e) => setOtp(e.target.value)} required />
        </div>
        {hint && <p className="note">{hint}</p>}
        <div className="row">
          <button className="btn secondary" type="button" onClick={async () => {
            const sent = await api("/api/auth/otp/", { method: "POST", body: { phone, step: "request" } });
            if (sent.mock_otp) setOtp(sent.mock_otp);
            setHint(sent.label || "Code sent.");
          }}>Send code</button>
          <button className="btn" type="submit">{t("signIn")}</button>
        </div>
      </form>
      <div className="stack">
        <h2>{t("demo")}</h2>
        {SEATS.map(([seat, name, role]) => (
          <SeatButton key={seat} phone={seat} name={name} role={role} onUser={onUser} />
        ))}
      </div>
    </div>
  );
}

export function TenderListPage({ user }) {
  const { t, lang } = useLang();
  const [rows, setRows] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => {
    api("/api/tenders/").then(setRows).catch((err) => setError(err.message));
  }, []);
  return (
    <div className="stack">
      <div className="spread">
        <div>
          <p className="eyebrow">{user?.business_name}</p>
          <h1>{t("tenders")}</h1>
        </div>
        {(user?.can_buy || user?.role === "buyer") && <Link className="btn" to="/tenders/new">{t("post")}</Link>}
      </div>
      {error && <p className="alert" role="alert">{error}</p>}
      {rows === null && <p>Loading tenders…</p>}
      {rows?.length === 0 && <p className="card">No tenders yet. Post one and invite vendors by SMS.</p>}
      <div className="list">
        {rows?.map((tender) => (
          <Link className="card tender-link" key={tender.id} to={`/tenders/${tender.id}`}>
            <div className="spread">
              <div>
                <p className="small quiet">{tender.code} · {tender.district}</p>
                <h2>{lang === "bn" && tender.title_bn ? tender.title_bn : tender.title}</h2>
              </div>
              <Status tender={tender} />
            </div>
            <p className="small quiet">{tender.quantity} {tender.unit} · {formatWhen(tender.deadline)} · {tender.bid_count} bid{tender.bid_count === 1 ? "" : "s"}</p>
          </Link>
        ))}
      </div>
    </div>
  );
}

export function TenderNewPage() {
  const navigate = useNavigate();
  const [error, setError] = useState("");
  const [form, setForm] = useState({
    title: "",
    title_bn: "",
    description: "",
    category: "materials",
    district: "Dhaka",
    quantity: "1",
    unit: "kg",
    deadline: toLocalInput(new Date(Date.now() + 60 * 60 * 1000)),
  });
  function set(key, value) { setForm((current) => ({ ...current, [key]: value })); }
  async function submit(event) {
    event.preventDefault();
    setError("");
    try {
      const created = await api("/api/tenders/", {
        method: "POST",
        body: { ...form, quantity: form.quantity, deadline: new Date(form.deadline).toISOString() },
      });
      navigate(`/tenders/${created.id}`);
    } catch (err) {
      setError(err.message);
    }
  }
  return (
    <form className="card form" onSubmit={submit}>
      <h1>Post a tender</h1>
      <p className="quiet">Prices stay sealed until the deadline. Invited vendors can bid on the web or by USSD.</p>
      {error && <p className="alert" role="alert">{error}</p>}
      <div className="field">
        <label htmlFor="title">Short title (Latin, shown on USSD)</label>
        <input id="title" value={form.title} onChange={(e) => set("title", e.target.value)} required maxLength={80} />
      </div>
      <div className="field">
        <label htmlFor="title_bn">Bangla title</label>
        <input id="title_bn" lang="bn" value={form.title_bn} onChange={(e) => set("title_bn", e.target.value)} />
      </div>
      <div className="field">
        <label htmlFor="description">What you need</label>
        <textarea id="description" value={form.description} onChange={(e) => set("description", e.target.value)} />
      </div>
      <div className="row">
        <div className="field" style={{ flex: 1 }}>
          <label htmlFor="category">Category</label>
          <select id="category" value={form.category} onChange={(e) => set("category", e.target.value)}>
            <option value="materials">Materials</option>
            <option value="packaging">Packaging</option>
            <option value="logistics">Logistics</option>
            <option value="other">Other</option>
          </select>
        </div>
        <div className="field" style={{ flex: 1 }}>
          <label htmlFor="district">District</label>
          <select id="district" value={form.district} onChange={(e) => set("district", e.target.value)}>
            {["Dhaka", "Chattogram", "Gazipur", "Narayanganj", "Sylhet", "Rajshahi", "Khulna"].map((d) => <option key={d}>{d}</option>)}
          </select>
        </div>
      </div>
      <div className="row">
        <div className="field" style={{ flex: 1 }}>
          <label htmlFor="quantity">Quantity</label>
          <input id="quantity" inputMode="decimal" value={form.quantity} onChange={(e) => set("quantity", e.target.value)} required />
        </div>
        <div className="field" style={{ flex: 1 }}>
          <label htmlFor="unit">Unit</label>
          <input id="unit" value={form.unit} onChange={(e) => set("unit", e.target.value)} required />
        </div>
      </div>
      <div className="field">
        <label htmlFor="deadline">Bid deadline</label>
        <input id="deadline" type="datetime-local" value={form.deadline} onChange={(e) => set("deadline", e.target.value)} required />
      </div>
      <div className="row">
        <button className="btn" type="submit">Post tender</button>
        <button className="btn secondary" type="button" onClick={() => set("deadline", toLocalInput(new Date(Date.now() + 8 * 60 * 1000)))}>
          Deadline in 8 minutes
        </button>
      </div>
    </form>
  );
}

export function TenderDetailPage({ user }) {
  const { lang } = useLang();
  const { id } = useParams();
  const [tender, setTender] = useState(null);
  const [vendors, setVendors] = useState([]);
  const [picked, setPicked] = useState([]);
  const [error, setError] = useState("");
  const [info, setInfo] = useState("");
  const [bid, setBid] = useState({ amount_bdt: "", lead_days: "", note: "" });
  const [awardId, setAwardId] = useState("");

  async function load() {
    const data = await api(`/api/tenders/${id}/`);
    setTender(data);
    if (!awardId && data.bids?.[0]) setAwardId(String(data.bids[0].id));
  }
  useEffect(() => {
    load().catch((err) => setError(err.message));
    if (user?.can_buy || user?.role === "buyer") {
      api("/api/vendors/").then(setVendors).catch(() => {});
    }
  }, [id]);
  useEffect(() => {
    if (!tender || tender.status !== "open") return undefined;
    const timer = setInterval(() => load().catch(() => {}), 15000);
    return () => clearInterval(timer);
  }, [tender?.status, id]);

  if (!tender && !error) return <p>Loading tender…</p>;
  if (!tender) return <p className="alert" role="alert">{error}</p>;
  const title = lang === "bn" && tender.title_bn ? tender.title_bn : tender.title;
  const due = new Date(tender.deadline).getTime() <= Date.now();
  const invited = new Set((tender.invited || []).map((item) => item.id));

  async function invite(event) {
    event.preventDefault();
    setError("");
    try {
      const result = await api(`/api/tenders/${tender.id}/invite/`, { method: "POST", body: { vendor_ids: picked } });
      setInfo(result.sent.map((row) => `${row.business_name}: ${row.parts} part, ${row.encoding}`).join(" · "));
      setTender(result.tender);
      setPicked([]);
    } catch (err) {
      setError(err.message);
    }
  }
  async function openBids() {
    setError("");
    try {
      setTender(await api(`/api/tenders/${tender.id}/open/`, { method: "POST", body: {} }));
    } catch (err) {
      setError(err.message);
    }
  }
  async function place(event) {
    event.preventDefault();
    setError("");
    try {
      await api("/api/bids/", { method: "POST", body: { code: tender.code, ...bid } });
      setInfo("Bid sealed. The buyer will see the amount only after the deadline.");
      await load();
    } catch (err) {
      setError(err.message);
    }
  }
  async function award(event) {
    event.preventDefault();
    setError("");
    try {
      setTender(await api(`/api/tenders/${tender.id}/award/`, { method: "POST", body: { bid_id: Number(awardId), otp: "123456" } }));
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <div className="stack">
      <div className="spread">
        <div>
          <p className="small quiet">{tender.code} · {tender.buyer}</p>
          <h1 lang={lang}>{title}</h1>
          <p className="quiet">{tender.quantity} {tender.unit} · {tender.district} · deadline {formatWhen(tender.deadline)}</p>
        </div>
        <Status tender={tender} />
      </div>
      {tender.description && <p>{tender.description}</p>}
      {error && <p className="alert" role="alert">{error}</p>}
      {info && <p className="note">{info}</p>}
      {tender.sealed && (
        <p className="card">
          {tender.bid_count} sealed bid{tender.bid_count === 1 ? "" : "s"}. Amounts, lead time and notes stay hidden until the deadline.
        </p>
      )}
      {(user?.can_buy || user?.role === "buyer") && tender.status === "open" && tender.origin !== "public" && (
        <form className="card stack" onSubmit={invite}>
          <h2>Invite by SMS</h2>
          <p className="small quiet">One Bangla SMS, kept to a single UCS-2 part.</p>
          {vendors.map((vendor) => (
            <label className="check" key={vendor.id}>
              <input
                type="checkbox"
                checked={picked.includes(vendor.id)}
                onChange={(e) => setPicked((current) => e.target.checked ? [...current, vendor.id] : current.filter((item) => item !== vendor.id))}
              />
              <span>
                {vendor.business_name} · {vendor.district} {invited.has(vendor.id) ? "· already invited" : ""}
                <br />
                <Badges vendor={vendor} />
              </span>
            </label>
          ))}
          <button className="btn" type="submit" disabled={picked.length === 0}>Send SMS</button>
        </form>
      )}
      {user?.role === "vendor" && tender.status === "open" && !due && (
        <form className="card form" onSubmit={place}>
          <h2>Place a bid on the web</h2>
          <div className="field">
            <label htmlFor="amount">Amount (BDT)</label>
            <input id="amount" inputMode="numeric" value={bid.amount_bdt} onChange={(e) => setBid({ ...bid, amount_bdt: e.target.value })} required />
          </div>
          <div className="field">
            <label htmlFor="days">Days to deliver</label>
            <input id="days" inputMode="numeric" value={bid.lead_days} onChange={(e) => setBid({ ...bid, lead_days: e.target.value })} required />
          </div>
          <div className="field">
            <label htmlFor="note">Note</label>
            <input id="note" value={bid.note} onChange={(e) => setBid({ ...bid, note: e.target.value })} />
          </div>
          <button className="btn" type="submit">Seal this bid</button>
        </form>
      )}
      <section className="card stack">
        <div className="spread">
          <h2>{tender.sealed ? "Sealed bids" : "Comparative statement"}</h2>
          {!tender.sealed && (user?.can_buy || user?.role === "buyer") && (
            <button className="btn secondary" type="button" onClick={() => download(`/api/tenders/${tender.id}/comparison.pdf`, `comparison-${tender.code}.pdf`)}>
              Download PDF
            </button>
          )}
        </div>
        {tender.bids.length === 0 && (
          <p className="quiet">{tender.sealed ? "Bid contents stay hidden until the deadline." : "No bids yet."}</p>
        )}
        {tender.bids.length > 0 && (
          <div className="table-wrap">
            <table>
              <caption className="small quiet">Bids on {tender.code}</caption>
              <thead>
                <tr>
                  {!tender.sealed && <th scope="col">Rank</th>}
                  <th scope="col">Vendor</th>
                  <th scope="col">Badge</th>
                  {!tender.sealed && <th scope="col">Amount</th>}
                  {!tender.sealed && <th scope="col">Days</th>}
                  <th scope="col">Channel</th>
                </tr>
              </thead>
              <tbody>
                {tender.bids.map((row, index) => (
                  <tr key={row.id}>
                    {!tender.sealed && <td>{index + 1}</td>}
                    <td>{row.business_name}{row.waiver_applied ? " · waiver" : ""}</td>
                    <td><Badges vendor={row} /></td>
                    {!tender.sealed && <td>{row.amount_bdt?.toLocaleString("en-BD")}</td>}
                    {!tender.sealed && <td>{row.lead_days}</td>}
                    <td>{row.channel}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
        {(user?.can_buy || user?.role === "buyer") && tender.status === "open" && (
          <button className="btn" type="button" disabled={!due} onClick={openBids}>
            {due ? "Open sealed bids" : "Sealed until the deadline"}
          </button>
        )}
        {(user?.can_buy || user?.role === "buyer") && tender.status === "closed" && (
          <form className="stack" onSubmit={award}>
            <fieldset className="stack" style={{ border: 0, padding: 0 }}>
              <legend>Award a work order</legend>
              {tender.bids.map((row) => (
                <label className="check" key={row.id}>
                  <input type="radio" name="award" value={row.id} checked={awardId === String(row.id)} onChange={() => setAwardId(String(row.id))} />
                  <span>{row.business_name} · BDT {row.amount_bdt?.toLocaleString("en-BD")}</span>
                </label>
              ))}
            </fieldset>
            <button className="btn" type="submit">Award work order</button>
          </form>
        )}
        {(tender.status === "awarded" || tender.status === "completed") && (
          <CompletionPanel tender={tender} onDone={setTender} />
        )}
        {tender.status === "open" && (user?.can_buy || user?.role === "buyer") && tender.origin !== "public" && (
          <ReachPanel tender={tender} onDone={setInfo} />
        )}
      </section>
    </div>
  );
}

export function BidsPage() {
  const [rows, setRows] = useState(null);
  const [error, setError] = useState("");
  useEffect(() => { api("/api/bids/").then(setRows).catch((err) => setError(err.message)); }, []);
  return (
    <div className="stack">
      <h1>My bids</h1>
      {error && <p className="alert" role="alert">{error}</p>}
      {rows?.length === 0 && <p className="card">You have not bid yet. Open an invite, or dial the USSD simulator.</p>}
      {rows?.map((bid) => (
        <article className="card" key={bid.id}>
          <div className="spread">
            <h2>{bid.tender_code} · {bid.tender_title}</h2>
            <span className="pill">{bid.sealed_for_buyer ? "Sealed from the buyer" : bid.tender_status}</span>
          </div>
          <p>BDT {bid.amount_bdt?.toLocaleString("en-BD")} · {bid.lead_days} days · {bid.channel}</p>
        </article>
      ))}
    </div>
  );
}

export function PlansPage({ onUser }) {
  const [data, setData] = useState(null);
  const [error, setError] = useState("");
  const [pending, setPending] = useState(null);
  const [otp, setOtp] = useState("");
  const [acceptedTier, setAcceptedTier] = useState("");

  function load() {
    return api("/api/billing/tiers/").then((payload) => {
      setData(payload);
      if (payload.current?.otp_pending) setPending({ tier: payload.current.pending_tier, amount: payload.current.pending_amount, status_code: "P1003", settled: false, message: "OTP sent. Nothing has been charged yet." });
    });
  }
  useEffect(() => { load().catch((err) => setError(err.message)); }, []);

  async function subscribe(tier) {
    setError("");
    const wording = data.tiers.find((item) => item.id === tier)?.wording;
    try {
      const result = await api("/api/billing/subscribe/", { method: "POST", body: { tier, accept: true, wording } });
      setPending(result);
      setAcceptedTier("");
      const me = await api("/api/auth/me/");
      onUser(me);
      await load();
    } catch (err) {
      setError(err.message);
    }
  }
  async function verify(event) {
    event.preventDefault();
    setError("");
    try {
      const result = await api("/api/billing/verify-otp/", { method: "POST", body: { otp } });
      setPending(result);
      const me = await api("/api/auth/me/");
      onUser(me);
      await load();
    } catch (err) {
      setError(err.message);
    }
  }
  async function cancel() {
    setError("");
    try {
      await api("/api/billing/cancel/", { method: "POST", body: {} });
      const me = await api("/api/auth/me/");
      onUser(me);
      await load();
    } catch (err) {
      setError(err.message);
    }
  }
  if (!data) return <p>Loading plans…</p>;
  return (
    <div className="stack">
      <h1>Seller plans</h1>
      <p className="quiet">Pilot prices, to be validated. A paid plan is an Applink subscription on your Banglalink account. It starts only when Applink confirms it. Bidding is free. USSD never charges.</p>
      {error && <p className="alert" role="alert">{error}</p>}
      <p>Current plan: <strong>{data.current.tier}</strong> · {data.current.status}</p>
      <div className="grid-3">
        {data.tiers.map((tier) => (
          <article className="card stack" key={tier.id}>
            <h2>{tier.label}</h2>
            <p>{tier.price_label || (tier.amount === "0.00" ? "৳0" : `BDT ${tier.amount}`)}</p>
            <p className="small quiet">{tier.pilot_label || "Pilot price, to be validated"}</p>
            <p className="small quiet">{tier.weekly_alerts} matched alerts a week{tier.early_minutes ? ` · ${tier.early_minutes} min earlier` : ""}. Bidding stays free.</p>
            {tier.id !== "free" && (
              <form className="stack" onSubmit={(event) => {
                event.preventDefault();
                if (!event.currentTarget.elements.accept.checked) {
                  setError("Tick the consent line for that plan first. It states the amount, currency and that it is monthly.");
                  return;
                }
                subscribe(tier.id);
              }}>
                <label className="check">
                  <input type="checkbox" name="accept" />
                  <span>{tier.wording}</span>
                </label>
                <button className="btn" type="submit">Continue</button>
              </form>
            )}
          </article>
        ))}
      </div>
      {pending && !pending.settled && (
        <form className="card form" onSubmit={verify}>
          <h2>Enter the OTP</h2>
          <p>{pending.message} Status {pending.status_code || "P1003"} is not a completed charge.</p>
          {pending.mock_otp && <p className="note">Mock mode only: the OTP is {pending.mock_otp}. A live handset would receive the SMS, and this hint would not be shown.</p>}
          <div className="field">
            <label htmlFor="otp">OTP</label>
            <input id="otp" inputMode="numeric" autoComplete="one-time-code" value={otp} onChange={(e) => setOtp(e.target.value)} required />
          </div>
          <button className="btn" type="submit">Confirm charge</button>
        </form>
      )}
      {data.current.status === "active" && data.current.tier !== "free" && (
        <button className="btn secondary" type="button" onClick={cancel}>Opt out</button>
      )}
    </div>
  );
}

export function VerifyPage({ user, onUser }) {
  const [license, setLicense] = useState("");
  const [error, setError] = useState("");
  const [info, setInfo] = useState("");
  const [queue, setQueue] = useState([]);
  useEffect(() => {
    if (user?.is_staff) api("/api/verification/queue/").then(setQueue).catch(() => {});
  }, [user]);
  async function request(event) {
    event.preventDefault();
    setError("");
    try {
      const next = await api("/api/verification/request/", { method: "POST", body: { trade_license_no: license } });
      onUser(next);
      setInfo("Trade licence submitted. A person on the VendorNest desk reviews it.");
    } catch (err) {
      setError(err.message);
    }
  }
  async function nid() {
    const result = await api("/api/verification/nid/", { method: "POST", body: {} });
    setInfo(result.detail);
  }
  async function decide(id, decision) {
    await api(`/api/verification/${id}/decide/`, { method: "POST", body: { decision } });
    setQueue(await api("/api/verification/queue/"));
  }
  return (
    <div className="stack">
      <h1>Verification badges</h1>
      <p className="quiet">Badges sit beside a bid on the comparative statement. A phone badge means the number is the account. A trade-licence badge is a manual check. NID is not in this version.</p>
      <div className="card stack">
        <h2>{user?.business_name}</h2>
        <Badges vendor={user || {}} />
      </div>
      {error && <p className="alert" role="alert">{error}</p>}
      {info && <p className="note">{info}</p>}
      {user?.role === "vendor" && user.badge_trade !== "verified" && (
        <form className="card form" onSubmit={request}>
          <div className="field">
            <label htmlFor="license">Trade licence number</label>
            <input id="license" value={license} onChange={(e) => setLicense(e.target.value)} required />
          </div>
          <button className="btn" type="submit">Request badge</button>
        </form>
      )}
      {(user?.can_sell || user?.role === "vendor") && (
        <form className="card form" onSubmit={async (event) => {
          event.preventDefault();
          setError("");
          try {
            const result = await api("/api/verification/verified-plus/", {
              method: "POST",
              body: { trade_license_no: license || "TL-2048", accept: true },
            });
            setInfo(`${result.message} Pilot price BDT ${result.amount}. Sandbox OTP ${result.mock_otp || ""}. The badge waits for the review queue.`);
          } catch (err) {
            setError(err.message);
          }
        }}>
          <p className="small quiet">Verified+ is a one-off Applink charge, then a person checks the official lookup. Pilot price, to be validated.</p>
          <button className="btn" type="submit">Get Verified+</button>
        </form>
      )}
      <button className="btn secondary" type="button" onClick={nid}>NID check (later)</button>
      <p className="small quiet">Staff review the queue in Django Admin. Verified+ cannot be approved before the charge settles, and the lookup result is recorded there.</p>
      {user?.is_staff && (
        <section className="card stack">
          <h2>Waiting for review</h2>
          {queue.length === 0 && <p className="quiet">Nothing waiting.</p>}
          {queue.map((row) => (
            <div className="spread" key={row.id}>
              <div>
                <strong>{row.business_name}</strong>
                <p className="small quiet">{row.district} · {row.trade_license_no}</p>
              </div>
              <div className="row">
                <button className="btn" type="button" onClick={() => decide(row.id, "verified")}>Verify</button>
                <button className="btn secondary" type="button" onClick={() => decide(row.id, "rejected")}>Reject</button>
              </div>
            </div>
          ))}
        </section>
      )}
    </div>
  );
}

export function WaiverPage({ user }) {
  const [rows, setRows] = useState([]);
  const [phone, setPhone] = useState("01911000001");
  const [note, setNote] = useState("I introduced this buyer to VendorNest.");
  const [error, setError] = useState("");
  function load() { return api("/api/waivers/").then(setRows); }
  useEffect(() => { load().catch((err) => setError(err.message)); }, []);
  async function request(event) {
    event.preventDefault();
    setError("");
    try {
      await api("/api/waivers/", { method: "POST", body: { buyer_phone: phone, note } });
      await load();
    } catch (err) {
      setError(err.message);
    }
  }
  async function decide(id, decision) {
    await api(`/api/waivers/${id}/decide/`, { method: "POST", body: { decision } });
    await load();
  }
  return (
    <div className="stack">
      <h1>Bring your own client</h1>
      <p className="quiet">If you brought the buyer to VendorNest, they can waive the seller fee on their tenders. No charge is sent to Applink.</p>
      {error && <p className="alert" role="alert">{error}</p>}
      {user?.role === "vendor" && (
        <form className="card form" onSubmit={request}>
          <div className="field">
            <label htmlFor="buyer">Buyer’s mobile number</label>
            <input id="buyer" value={phone} onChange={(e) => setPhone(e.target.value)} required />
          </div>
          <div className="field">
            <label htmlFor="why">How you know them</label>
            <input id="why" value={note} onChange={(e) => setNote(e.target.value)} />
          </div>
          <button className="btn" type="submit">Request waiver</button>
        </form>
      )}
      {rows.map((row) => (
        <article className="card spread" key={row.id}>
          <div>
            <h2>{row.vendor} → {row.buyer}</h2>
            <p className="small quiet">{row.note}</p>
            <span className="pill">{row.status}</span>
          </div>
          {user?.role === "buyer" && row.status === "requested" && (
            <div className="row">
              <button className="btn" type="button" onClick={() => decide(row.id, "approve")}>Approve</button>
              <button className="btn secondary" type="button" onClick={() => decide(row.id, "reject")}>Decline</button>
            </div>
          )}
        </article>
      ))}
      {rows.length === 0 && <p className="quiet">No waiver requests.</p>}
    </div>
  );
}

export function SimulatorPage() {
  const [meta, setMeta] = useState(null);
  const [phone, setPhone] = useState("01911000002");
  const [sessionId, setSessionId] = useState("");
  const [screen, setScreen] = useState("Dial to start a session.");
  const [operation, setOperation] = useState("");
  const [draft, setDraft] = useState("");
  const [sms, setSms] = useState([]);
  const [error, setError] = useState("");

  async function refreshSms() {
    setSms(await api("/api/simulator/sms/"));
  }
  useEffect(() => {
    api("/api/simulator/meta/").then(setMeta).catch((err) => setError(err.message));
    refreshSms().catch(() => {});
  }, []);

  async function step(message, op) {
    setError("");
    try {
      const result = await api("/api/simulator/ussd/step/", {
        method: "POST",
        body: { phone, message, operation: op, session_id: op === "mo-init" ? "" : sessionId },
      });
      setSessionId(result.operation === "mt-fin" ? "" : result.session_id);
      setScreen(result.screen || "(no screen)");
      setOperation(result.operation);
      setDraft("");
      await refreshSms();
    } catch (err) {
      setError(err.message);
    }
  }

  if (meta && meta.enabled === false) return <p>The simulator is off when Applink is in live mode.</p>;
  return (
    <div className="stack">
      <div>
        <h1>USSD and SMS simulator</h1>
        <p className="quiet">This is the local handset. It uses the same menu as the Applink callback. Screens are plain ASCII. Dial {meta?.ussd_code || "*141#"} as Rafiq on 01911000002.</p>
      </div>
      {error && <p className="alert" role="alert">{error}</p>}
      <div className="sim-grid">
        <div className="stack">
          <div className="field">
            <label htmlFor="handset">Handset</label>
            <input id="handset" value={phone} onChange={(e) => setPhone(e.target.value)} />
          </div>
          <div className="phone" aria-label="USSD handset">
            <div className="screen" role="log">{screen}</div>
            <div className="keys">
              {["1", "2", "3", "4", "5", "6", "7", "8", "9", "*", "0", "#"].map((key) => (
                <button key={key} type="button" aria-label={`Key ${key}`} onClick={() => {
                  if (!sessionId) { setError("Dial the code first."); return; }
                  step(key, "mo-cont");
                }}>{key}</button>
              ))}
            </div>
          </div>
          <form className="row" onSubmit={(e) => { e.preventDefault(); step(draft, sessionId ? "mo-cont" : "mo-init"); }}>
            <input aria-label="USSD reply" value={draft} onChange={(e) => setDraft(e.target.value)} placeholder="Amount or days" />
            <button className="btn" type="submit">Send</button>
          </form>
          <button className="btn secondary" type="button" onClick={() => step(meta?.ussd_code || "*141#", "mo-init")}>Dial {meta?.ussd_code || "*141#"}</button>
          {operation && <p className="small quiet">Last screen: {operation}</p>}
        </div>
        <section className="stack">
          <h2>SMS inbox</h2>
          {sms.length === 0 && <p className="quiet">No messages yet.</p>}
          {sms.map((item) => (
            <article className="card" key={item.id}>
              <p className="small quiet">{item.direction.toUpperCase()} · {item.msisdn} · {item.encoding || "text"} · {item.parts} part · {item.status_code}</p>
              <p className="sms" lang={item.encoding === "ucs2" ? "bn" : "en"}>{item.body}</p>
            </article>
          ))}
        </section>
      </div>
    </div>
  );
}

function CompletionPanel({ tender, onDone }) {
  const [otp, setOtp] = useState("123456");
  const [stars, setStars] = useState("5");
  const [comment, setComment] = useState("");
  const [note, setNote] = useState("");
  const [error, setError] = useState("");
  async function confirm(event) {
    event.preventDefault();
    setError("");
    try {
      const state = await api(`/api/tenders/${tender.id}/complete/`, { method: "POST", body: { otp } });
      setNote(state.status === "completed" ? "Both sides confirmed. You can rate the work." : "Your confirmation is in. Waiting for the other side.");
      const fresh = await api(`/api/tenders/${tender.id}/`);
      onDone(fresh);
    } catch (err) {
      setError(err.message);
    }
  }
  async function save(event) {
    event.preventDefault();
    setError("");
    try {
      await api(`/api/tenders/${tender.id}/rate/`, { method: "POST", body: { stars, comment } });
      setNote("Rating saved. It feeds Best overall on the next comparison.");
    } catch (err) {
      setError(err.message);
    }
  }
  return (
    <div className="stack">
      <button className="btn secondary" type="button" onClick={() => download(`/api/tenders/${tender.id}/work-order.pdf`, `work-order-${tender.code}.pdf`)}>
        Download work order PDF
      </button>
      <h3>Completion and rating</h3>
      <p className="small quiet">Both sides confirm with the sandbox signing code, then rate each other. Stars and completed jobs change Best overall.</p>
      {error && <p className="alert" role="alert">{error}</p>}
      {note && <p className="note">{note}</p>}
      {tender.status === "awarded" && (
        <form className="row" onSubmit={confirm}>
          <label htmlFor="complete-otp">Signing code</label>
          <input id="complete-otp" value={otp} onChange={(e) => setOtp(e.target.value)} />
          <button className="btn" type="submit">Confirm completion</button>
        </form>
      )}
      {tender.status === "completed" && (
        <form className="stack" onSubmit={save}>
          <label htmlFor="stars">Stars for the other party</label>
          <input id="stars" inputMode="numeric" value={stars} onChange={(e) => setStars(e.target.value)} />
          <label htmlFor="comment">Comment</label>
          <input id="comment" value={comment} onChange={(e) => setComment(e.target.value)} />
          <button className="btn" type="submit">Save rating</button>
        </form>
      )}
    </div>
  );
}

function ReachPanel({ tender, onDone }) {
  const [otp, setOtp] = useState("");
  const [pending, setPending] = useState(false);
  const [error, setError] = useState("");
  async function featured(event) {
    event.preventDefault();
    setError("");
    try {
      const result = await api(`/api/tenders/${tender.id}/boost/`, { method: "POST", body: { accept: true } });
      setPending(true);
      setOtp(result.mock_otp || "");
      onDone(`${result.message} Pilot price, to be validated. Status ${result.status_code}.`);
    } catch (err) {
      setError(err.message);
    }
  }
  async function reach() {
    setError("");
    try {
      const result = await api(`/api/tenders/${tender.id}/verified-reach/`, { method: "POST", body: { accept: true } });
      onDone(result.message);
      if (result.status_code === "P1003") {
        setPending(true);
        setOtp(result.mock_otp || "");
      }
    } catch (err) {
      setError(err.message);
    }
  }
  async function finish(event) {
    event.preventDefault();
    setError("");
    try {
      const result = await api("/api/billing/verify-otp/", { method: "POST", body: { otp } });
      onDone(result.settled ? "Charge settled. The boost is on." : result.message);
      setPending(false);
    } catch (err) {
      setError(err.message);
    }
  }
  return (
    <div className="stack">
      <h3>Reach</h3>
      <p className="small quiet">Featured boost is ৳20, a pilot price, to be validated. Verified-reach is ৳1,500–৳3,000 after 3 free tenders for an anchor buyer. Both charges are mocked through Applink. P1003 means the OTP was sent and nothing is unlocked yet.</p>
      {tender.buyer_is_anchor && <p className="note">This buyer is an anchor. The first 3 verified-reach uses are free.</p>}
      {error && <p className="alert" role="alert">{error}</p>}
      <div className="row">
        <form onSubmit={featured}><button className="btn" type="submit">Feature this tender</button></form>
        <button className="btn secondary" type="button" onClick={reach}>Verified reach</button>
      </div>
      {pending && (
        <form className="row" onSubmit={finish}>
          <label htmlFor="boost-otp">Charge OTP</label>
          <input id="boost-otp" value={otp} onChange={(e) => setOtp(e.target.value)} />
          <button className="btn" type="submit">Finish charge</button>
        </form>
      )}
    </div>
  );
}

function Status({ tender }) {
  if (tender.boosted) return <span className="pill accent">Featured</span>;
  if (tender.status === "completed") return <span className="pill ok">Completed</span>;
  if (tender.status === "awarded") return <span className="pill ok">Awarded</span>;
  if (tender.status === "closed") return <span className="pill accent">Closed</span>;
  if (tender.sealed) return <span className="pill">Sealed</span>;
  return <span className="pill">{tender.status}</span>;
}

function Badges({ vendor }) {
  return (
    <span className="row">
      {vendor.badge_text && <span className="pill ok">{vendor.badge_text}</span>}
      {!vendor.badge_text && vendor.badge_trade === "verified" && <span className="pill ok">Trade licence reviewed by our team</span>}
      {!vendor.badge_text && vendor.badge_trade === "pending" && <span className="pill">Trade licence pending</span>}
      {vendor.badge_phone && <span className="pill accent">Phone confirmed by OTP</span>}
    </span>
  );
}

function formatWhen(iso) {
  return new Intl.DateTimeFormat("en-GB", {
    timeZone: "Asia/Dhaka",
    day: "numeric",
    month: "short",
    hour: "2-digit",
    minute: "2-digit",
  }).format(new Date(iso));
}

function toLocalInput(date) {
  const local = new Date(date.getTime() - date.getTimezoneOffset() * 60000);
  return local.toISOString().slice(0, 16);
}
