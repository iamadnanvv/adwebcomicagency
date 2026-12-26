const GA4_MEASUREMENT_ID = "";
const CONSENT_STORAGE_KEY = "awca-analytics-consent";
const CURRENCY_STORAGE_KEY = "awca-quote-currency";
const sessionPreferences = {};

function getPreference(key) {
  try {
    return localStorage.getItem(key);
  } catch (error) {
    console.warn("Browser storage is unavailable; this preference will last for this visit.", error);
    return sessionPreferences[key] || null;
  }
}

function setPreference(key, value) {
  sessionPreferences[key] = value;
  try {
    localStorage.setItem(key, value);
  } catch (error) {
    console.warn("Browser storage is unavailable; this preference will last for this visit.", error);
  }
}

function loadAnalytics() {
  if (!/^G-[A-Z0-9]+$/.test(GA4_MEASUREMENT_ID)) return;
  if (getPreference(CONSENT_STORAGE_KEY) !== "accepted") return;
  if (window.gtag) return;

  window.dataLayer = window.dataLayer || [];
  window.gtag = function () {
    window.dataLayer.push(arguments);
  };
  window.gtag("js", new Date());
  window.gtag("config", GA4_MEASUREMENT_ID, { anonymize_ip: true });

  const script = document.createElement("script");
  script.async = true;
  script.src = "https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(GA4_MEASUREMENT_ID);
  script.onerror = function () {
    document.dispatchEvent(new CustomEvent("analytics-load-error"));
  };
  document.head.appendChild(script);
}

function trackEvent(name, parameters) {
  if (window.gtag) window.gtag("event", name, parameters);
}

function updateCurrencyForCountry(country, currencySelect) {
  const countryCurrency = { AE: "AED", SA: "SAR", BH: "BHD", IN: "INR" };
  if (countryCurrency[country]) {
    currencySelect.value = countryCurrency[country];
    setPreference(CURRENCY_STORAGE_KEY, currencySelect.value);
  }
}

function setupEnquiryForm() {
  const form = document.querySelector("#project-enquiry");
  if (!form) return;

  const country = form.elements.country;
  const currency = form.elements.currency;
  const service = form.elements.service;
  const status = document.querySelector("#form-status");

  const savedCurrency = getPreference(CURRENCY_STORAGE_KEY);
  if (savedCurrency && Array.from(currency.options).some((option) => option.value === savedCurrency)) {
    currency.value = savedCurrency;
  }

  country.addEventListener("change", function () {
    updateCurrencyForCountry(country.value, currency);
  });
  currency.addEventListener("change", function () {
    setPreference(CURRENCY_STORAGE_KEY, currency.value);
  });

  const requestedService = new URLSearchParams(window.location.search).get("service");
  const requestedCountry = new URLSearchParams(window.location.search).get("country");
  const requestedIndustry = new URLSearchParams(window.location.search).get("industry");
  if (requestedService && Array.from(service.options).some((option) => option.value === requestedService)) {
    service.value = requestedService;
  }
  if (requestedCountry && Array.from(country.options).some((option) => option.value === requestedCountry)) {
    country.value = requestedCountry;
    updateCurrencyForCountry(country.value, currency);
  }
  if (requestedIndustry) {
    const industryOption = Array.from(form.elements.industry.options).find((option) =>
      option.value === requestedIndustry || option.text === requestedIndustry
    );
    if (industryOption) form.elements.industry.value = industryOption.value || industryOption.text;
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    if (!form.reportValidity()) return;

    const formData = new FormData(form);
    const entries = [
      ["Name", formData.get("name")],
      ["Business", formData.get("business") || "Not provided"],
      ["Country", country.options[country.selectedIndex].text],
      ["Business type", form.elements.industry.options[form.elements.industry.selectedIndex].text],
      ["Website project", service.options[service.selectedIndex].text],
      ["Estimated budget", formData.get("budget") + " " + currency.value],
      ["Expected launch", formData.get("launch") || "Flexible / not decided"],
      ["Requirements", formData.get("requirements")]
    ];
    const message = "Hello, I would like to discuss a website project.\n\n" +
      entries.map(([label, value]) => label + ": " + value).join("\n");
    const url = "https://wa.me/919656778508?text=" + encodeURIComponent(message);

    trackEvent("whatsapp_enquiry_started", {
      currency: currency.value,
      service_type: service.value,
      country: country.value
    });
    status.textContent = document.documentElement.lang === "ar"
      ? "سيتم فتح واتساب لإرسال تفاصيل طلبك إلى الوكالة."
      : "WhatsApp will open with your enquiry ready to send to the agency.";
    const whatsappWindow = window.open(url, "_blank");
    if (whatsappWindow) whatsappWindow.opener = null;
    else window.location.assign(url);
  });
}

function setupLanguageSwitcher() {
  const alternateLanguage = document.documentElement.lang === "ar" ? "en" : "ar";
  if (document.querySelector('a[lang="' + alternateLanguage + '"]')) return;

  const link = document.createElement("a");
  link.className = "language-toggle";
  link.href = alternateLanguage === "ar" ? "/ar/" : "/";
  link.lang = alternateLanguage;
  link.dir = alternateLanguage === "ar" ? "rtl" : "ltr";
  link.textContent = alternateLanguage === "ar" ? "العربية" : "English";

  const footerNav = document.querySelector("footer nav, .footer-links");
  if (footerNav) footerNav.appendChild(link);
  else document.querySelector("footer")?.appendChild(link);
}

function setupConsentControls() {
  let dialog = document.querySelector("#analytics-consent");
  let opener = document.querySelector("#analytics-settings");
  if (!dialog) {
    dialog = document.createElement("dialog");
    dialog.id = "analytics-consent";
    dialog.setAttribute("aria-labelledby", "consent-title");
    dialog.innerHTML = '<h2 id="consent-title">Analytics preferences</h2><p>Optional Google Analytics remains disabled until a measurement ID is configured and you choose to allow analytics. Your choice is stored in this browser.</p><div class="hero-actions"><button id="allow-analytics" class="button" type="button">Allow analytics</button><button id="deny-analytics" class="button secondary" type="button">Keep analytics off</button></div>';
    document.body.appendChild(dialog);
  }
  if (!opener) {
    opener = document.createElement("button");
    opener.id = "analytics-settings";
    opener.className = "button secondary";
    opener.type = "button";
    opener.textContent = document.documentElement.lang === "ar" ? "إعدادات التحليلات" : "Analytics settings";
    opener.style.cssText = "position:fixed;right:12px;bottom:12px;z-index:15;min-height:38px;padding:8px 12px;font-size:11px";
    document.body.appendChild(opener);
  }

  const allow = document.querySelector("#allow-analytics");
  const deny = document.querySelector("#deny-analytics");
  const storedConsent = getPreference(CONSENT_STORAGE_KEY);

  if (storedConsent === "accepted") loadAnalytics();
  opener.addEventListener("click", function () {
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "");
  });
  allow.addEventListener("click", function () {
    setPreference(CONSENT_STORAGE_KEY, "accepted");
    if (typeof dialog.close === "function") dialog.close();
    else dialog.removeAttribute("open");
    loadAnalytics();
  });
  deny.addEventListener("click", function () {
    setPreference(CONSENT_STORAGE_KEY, "denied");
    if (typeof dialog.close === "function") dialog.close();
    else dialog.removeAttribute("open");
  });
}

function initializeSite() {
  setupEnquiryForm();
  setupLanguageSwitcher();
  setupConsentControls();

  document.querySelectorAll('a[href^="https://wa.me/"]').forEach(function (link) {
    link.addEventListener("click", function () {
      trackEvent("whatsapp_contact", { link_text: link.textContent.trim() });
    });
  });
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", initializeSite, { once: true });
} else {
  initializeSite();
}
