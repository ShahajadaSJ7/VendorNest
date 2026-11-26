import { createContext, useContext, useEffect, useMemo, useState } from "react";

const STRINGS = {
  en: {
    skip: "Skip to content",
    signIn: "Sign in",
    signOut: "Sign out",
    tenders: "Tenders",
    bids: "My bids",
    plans: "Seller plans",
    verify: "Badges",
    waivers: "Client waiver",
    simulator: "Simulator",
    post: "Post a tender",
    eyebrow: "Sealed-bid sourcing",
    hero: "Tenders that open together, even on a feature phone.",
    lead: "VendorNest is for Bangladeshi SMEs that buy from suppliers who live on SMS. Post a tender, invite vendors, and keep every price sealed until the deadline.",
    step1: "Post the tender",
    step1b: "Title, quantity, place and a deadline. The short title stays in Latin so USSD can show it.",
    step2: "Invite by SMS",
    step2b: "Each invite is one Bangla SMS. The vendor dials the USSD code and bids from any handset.",
    step3: "Open the bids",
    step3b: "Amounts stay hidden. At the deadline they open together, as a comparative statement and a work order.",
    demo: "Demo seats",
    demoHint: "Password for every seat is demo1234. Applink is mocked, so this runs without a whitelisted server.",
    smsLabel: "A one-part Bangla invite",
    footer: "VendorNest · SMS, USSD and the web on Applink (Banglalink).",
    phone: "Mobile number",
    password: "Password",
    language: "বাংলা",
  },
  bn: {
    skip: "মূল অংশে যান",
    signIn: "প্রবেশ",
    signOut: "বের হোন",
    tenders: "টেন্ডার",
    bids: "আমার বিড",
    plans: "সেলার প্ল্যান",
    verify: "ব্যাজ",
    waivers: "ক্লায়েন্ট ছাড়",
    simulator: "সিমুলেটর",
    post: "টেন্ডার দিন",
    eyebrow: "সিল করা বিড",
    hero: "ফিচার ফোনেও একসাথে খোলে, এমন টেন্ডার।",
    lead: "VendorNest বাংলাদেশের এসএমই-এর জন্য। যারা এসএমএসে কেনাবেচা করেন, তাঁরা এখানে টেন্ডার দেন, সরবরাহকারীকে ডাকেন, আর দাম শেষ সময়ের আগে সিল থাকে।",
    step1: "টেন্ডার দিন",
    step1b: "নাম, পরিমাণ, জায়গা ও শেষ সময়। ছোট নাম লাতিনে থাকে, যাতে ইউএসএসডিতে দেখা যায়।",
    step2: "এসএমএসে ডাকুন",
    step2b: "প্রতিটি আমন্ত্রণ একটি বাংলা এসএমএস। সরবরাহকারী ইউএসএসডি ডায়াল করে যেকোনো ফোন থেকে বিড দেন।",
    step3: "বিড খুলুন",
    step3b: "দাম লুকানো থাকে। শেষ সময়ে সব একসাথে খোলে — তুলনামূলক বিবরণ ও কাজের আদেশ।",
    demo: "ডেমো আসন",
    demoHint: "সব আসনের পাসওয়ার্ড demo1234। Applink মক করা, তাই সার্ভারের আইপি ছাড়াই চলে।",
    smsLabel: "এক অংশের বাংলা আমন্ত্রণ",
    footer: "VendorNest · Applink-এ (বাংলালিংক) এসএমএস, ইউএসএসডি ও ওয়েব।",
    phone: "মোবাইল নম্বর",
    password: "পাসওয়ার্ড",
    language: "English",
  },
};

const LangContext = createContext(null);

export function LangProvider({ children }) {
  const [lang, setLang] = useState(localStorage.getItem("vendornest_lang") || "en");
  useEffect(() => {
    document.documentElement.lang = lang === "bn" ? "bn" : "en";
    localStorage.setItem("vendornest_lang", lang);
  }, [lang]);
  const value = useMemo(
    () => ({
      lang,
      t: (key) => STRINGS[lang][key] || STRINGS.en[key] || key,
      toggle: () => setLang((current) => (current === "en" ? "bn" : "en")),
    }),
    [lang],
  );
  return <LangContext.Provider value={value}>{children}</LangContext.Provider>;
}

export function useLang() {
  return useContext(LangContext);
}
