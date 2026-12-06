document.addEventListener("click", function (event) {
  const link = event.target.closest(".nav-links a[href^='#'], .nav-cta[href^='#']");
  if (!link) return;

  const target = link.getAttribute("href");
  const isHome = location.pathname === "/" || location.pathname.endsWith("/index.html");

  if (!isHome) {
    event.preventDefault();
    location.href = "index.html" + target;
  }
});
