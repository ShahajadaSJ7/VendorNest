import { useEffect, useState } from "react";
import { Link, NavLink, Route, Routes, useNavigate } from "react-router-dom";
import { api, clearSession, getToken, storedUser } from "./api";
import { useLang } from "./i18n";
import { DeskPage } from "./desk";
import {
  BidsPage,
  LandingPage,
  PlansPage,
  SignInPage,
  SimulatorPage,
  TenderDetailPage,
  TenderListPage,
  TenderNewPage,
  VerifyPage,
  WaiverPage,
} from "./pages";

export default function App() {
  const { t, toggle } = useLang();
  const [user, setUser] = useState(storedUser());
  const navigate = useNavigate();

  useEffect(() => {
    if (!getToken()) return;
    api("/api/auth/me/")
      .then(setUser)
      .catch(() => {
        clearSession();
        setUser(null);
      });
  }, []);

  function signOut() {
    clearSession();
    setUser(null);
    navigate("/");
  }

  return (
    <div className="shell">
      <a className="skip" href="#main">{t("skip")}</a>
      <header className="top">
        <Link className="brand" to="/">VendorNest</Link>
        <nav className="nav" aria-label="Primary">
          {user && <NavLink to="/desk">{t("desk")}</NavLink>}
          {user && <NavLink to="/tenders">{t("tenders")}</NavLink>}
          {(user?.can_sell || user?.role === "vendor") && <NavLink to="/bids">{t("bids")}</NavLink>}
          {(user?.can_sell || user?.role === "vendor") && <NavLink to="/plans">{t("plans")}</NavLink>}
          {user && <NavLink to="/verify">{t("verify")}</NavLink>}
          {user && user.role !== "staff" && <NavLink to="/waivers">{t("waivers")}</NavLink>}
          {user && <NavLink to="/simulator">{t("simulator")}</NavLink>}
        </nav>
        <div className="grow">
          <button className="btn secondary" type="button" onClick={toggle}>{t("language")}</button>
          {user ? (
            <button className="btn secondary" type="button" onClick={signOut}>{t("signOut")}</button>
          ) : (
            <Link className="btn" to="/sign-in">{t("signIn")}</Link>
          )}
        </div>
      </header>
      <main id="main">
        <Routes>
          <Route path="/" element={<LandingPage user={user} onUser={setUser} />} />
          <Route path="/sign-in" element={<SignInPage onUser={setUser} />} />
          <Route path="/desk" element={<Guard user={user}><DeskPage user={user} /></Guard>} />
          <Route path="/tenders" element={<Guard user={user}><TenderListPage user={user} /></Guard>} />
          <Route path="/tenders/new" element={<Guard user={user}><TenderNewPage /></Guard>} />
          <Route path="/tenders/:id" element={<Guard user={user}><TenderDetailPage user={user} /></Guard>} />
          <Route path="/bids" element={<Guard user={user}><BidsPage /></Guard>} />
          <Route path="/plans" element={<Guard user={user}><PlansPage onUser={setUser} /></Guard>} />
          <Route path="/verify" element={<Guard user={user}><VerifyPage user={user} onUser={setUser} /></Guard>} />
          <Route path="/waivers" element={<Guard user={user}><WaiverPage user={user} /></Guard>} />
          <Route path="/simulator" element={<Guard user={user}><SimulatorPage /></Guard>} />
          <Route path="*" element={<p>That page is not on VendorNest.</p>} />
        </Routes>
      </main>
      <footer className="footer">{t("footer")}</footer>
    </div>
  );
}

function Guard({ user, children }) {
  if (!user && !getToken()) {
    return (
      <div className="stack">
        <h1>Sign in to continue</h1>
        <Link className="btn" to="/sign-in">Sign in</Link>
      </div>
    );
  }
  return children;
}
