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
    simulator: "Phone",
    desk: "Desk",
    post: "Post a tender",
    eyebrow: "Sealed-bid sourcing",
    hero: "Sealed bids for a school group, placed from a feature phone.",
    lead: "VendorNest is the tender desk for Bangladeshi workshops. Post on the web, alert suppliers with one SMS to 21213, and let them bid on *213*847#. Prices stay sealed until the deadline.",
    step1: "Post the tender",
    step1b: "Quantity, place and a deadline. The short title stays in Latin so a feature phone can show it.",
    step2: "Alert by SMS",
    step2b: "Suppliers text vnest to 21213, or you invite them. One Bangla SMS, one part.",
    step3: "Open every bid together",
    step3b: "Amounts stay hidden. At the deadline they open as a comparison and a work order.",
    demo: "Demo seats",
    demoHint: "Password demo1234. Signing code 123456. Applink is mocked, so this runs on a laptop.",
    smsLabel: "One Bangla invite, one SMS part",
    footer: "VendorNest. SMS 21213, USSD *213*847#, and the web. Applink on Banglalink.",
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
    simulator: "ফোন",
    desk: "ডেস্ক",
    post: "টেন্ডার দিন",
    eyebrow: "সিল করা বিড",
    hero: "স্কুল গ্রুপের সিল করা বিড, ফিচার ফোন থেকে।",
    lead: "VendorNest বাংলাদেশের কারখানার টেন্ডার ডেস্ক। ওয়েবে দিন, ২১২১৩-তে একটি এসএমএস পাঠান, আর *213*847# ডায়াল করে বিড নিন। দাম শেষ সময়ের আগে সিল থাকে।",
    step1: "টেন্ডার দিন",
    step1b: "নাম, পরিমাণ, জায়গা ও শেষ সময়। ছোট নাম লাতিনে থাকে, যাতে ইউএসএসডিতে দেখা যায়।",
    step2: "এসএমএসে ডাকুন",
    step2b: "প্রতিটি আমন্ত্রণ একটি বাংলা এসএমএস। সরবরাহকারী ইউএসএসডি ডায়াল করে যেকোনো ফোন থেকে বিড দেন।",
    step3: "বিড খুলুন",
    step3b: "দাম লুকানো থাকে। শেষ সময়ে সব একসাথে খোলে — তুলনামূলক বিবরণ ও কাজের আদেশ।",
    demo: "ডেমো আসন",
    demoHint: "পাসওয়ার্ড demo1234। কোড 123456। Applink মক করা, তাই ল্যাপটপে চলে।",
    smsLabel: "এক অংশের বাংলা আমন্ত্রণ",
    footer: "VendorNest। এসএমএস ২১২১৩, ইউএসএসডি *213*847#, ওয়েব। বাংলালিংক Applink।",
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
