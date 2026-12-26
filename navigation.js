document.addEventListener("click", function (event) {
  const link = event.target.closest(".nav-links a[href^='#'], .nav-cta[href^='#']");
  if (!link) return;

  const target = link.getAttribute("href");
  const isHome = location.pathname === "/" || location.pathname === "/index.html";

  if (!isHome) {
    event.preventDefault();
    location.href = "/" + target;
  }
});

if (!document.querySelector('script[src="/site.js"]')) {
  const siteScript = document.createElement("script");
  siteScript.src = "/site.js";
  siteScript.defer = true;
  document.head.appendChild(siteScript);
}
