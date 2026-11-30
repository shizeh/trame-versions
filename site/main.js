// Onglets « Du premier mot au livre imprimé », langue du site, et lien direct vers la dernière version.
(() => {
  const lang = document.body.dataset.lang || "fr";
  const HOME = { fr: "/", en: "/en/", es: "/es/" };

  // Langue : le choix fait avec FR / EN / ES est retenu ; sinon, à la première visite
  // de l'accueil français, on suit la langue du navigateur.
  const remember = (l) => { try { localStorage.setItem("trame.site.lang", l); } catch {} };
  document.querySelectorAll("[data-setlang]").forEach((a) => a.addEventListener("click", () => remember(a.dataset.setlang)));
  if (location.pathname === "/" && lang === "fr" && !/bot|crawl|spider|slurp/i.test(navigator.userAgent)) {
    let saved = null;
    try { saved = localStorage.getItem("trame.site.lang"); } catch {}
    const nav = (navigator.languages || [navigator.language || "fr"]).map((l) => l.slice(0, 2).toLowerCase());
    const wanted = saved || nav.find((l) => l in HOME) || "en";
    if (wanted !== "fr" && HOME[wanted]) { location.replace(HOME[wanted] + location.hash); return; }
  }

  const tabs = [...document.querySelectorAll('.modes [role="tab"]')];
  const select = (tab, focus) => {
    for (const t of tabs) {
      const on = t === tab;
      t.setAttribute("aria-selected", String(on));
      t.tabIndex = on ? 0 : -1;
      document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
    }
    if (focus) tab.focus();
  };
  tabs.forEach((tab, i) => {
    tab.addEventListener("click", () => select(tab));
    tab.addEventListener("keydown", (e) => {
      const n = tabs.length;
      const next = { ArrowRight: i + 1, ArrowLeft: i - 1, Home: 0, End: n - 1 }[e.key];
      if (next === undefined) return;
      e.preventDefault();
      select(tabs[(next + n) % n], true);
    });
  });

  // Vidéo : pas d'animation pour qui l'a demandé au système.
  const video = document.querySelector(".hero-video video");
  if (video && window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    video.removeAttribute("autoplay");
    video.pause();
    video.controls = true;
  }

  // Sur Mac, le bouton Mac passe en premier et en couleur.
  const onMac = /Macintosh|Mac OS X/.test(navigator.userAgent) && !("ontouchend" in document);
  if (onMac) {
    document.querySelectorAll("a.store").forEach((a) => (a.hidden = true)); // Microsoft Store : Windows seulement
    // Section « Installer » : la carte Mac en premier.
    const mc = document.querySelector("[data-mac-card]");
    const wc = document.querySelector("[data-win-card]");
    if (mc && wc) wc.before(mc);
    document.querySelectorAll("[data-mac]").forEach((mac) => {
      const win = mac.parentElement.querySelector("[data-win]");
      if (!win) return;
      mac.classList.remove("btn-light");
      win.classList.add("btn-light");
      win.before(mac);
    });
  }

  // Sur un téléphone Android : le bouton Android remplace les autres en haut, sa carte passe en premier.
  const onAndroid = /Android/i.test(navigator.userAgent);
  if (onAndroid) {
    document.querySelectorAll("a.store").forEach((a) => (a.hidden = true));
    const ac = document.querySelector("[data-android-card]");
    const first = document.querySelector(".platforms .platform");
    if (ac && first && first !== ac) first.before(ac);
    document.querySelectorAll("[data-android]").forEach((a) => {
      a.hidden = false;
      const box = a.parentElement;
      box.querySelectorAll("[data-win], [data-mac]").forEach((b) => (b.hidden = true));
      box.prepend(a);
    });
  }

  // La page des versions reste le lien de secours si GitHub ne répond pas.
  const TXT = {
    fr: { a: (v) => `Version ${v}, pour Android 7 ou plus.`, m: (v) => `Version ${v}, pour Mac (macOS 11 ou plus) et Windows.`, v: (v) => `Version ${v}, pour Windows 10 et 11.`, s: (v, mo) => `(version ${v}, ${mo} Mo)` },
    en: { a: (v) => `Version ${v}, for Android 7 or later.`, m: (v) => `Version ${v}, for Mac (macOS 11 or later) and Windows.`, v: (v) => `Version ${v}, for Windows 10 and 11.`, s: (v, mo) => `(version ${v}, ${mo} MB)` },
    es: { a: (v) => `Versión ${v}, para Android 7 o posterior.`, m: (v) => `Versión ${v}, para Mac (macOS 11 o posterior) y Windows.`, v: (v) => `Versión ${v}, para Windows 10 y 11.`, s: (v, mo) => `(versión ${v}, ${mo} MB)` },
  }[lang];
  fetch("https://api.github.com/repos/shizeh/trame-versions/releases/latest")
    .then((r) => (r.ok ? r.json() : Promise.reject()))
    .then((rel) => {
      const exe = (rel.assets || []).find((a) => /x64-setup\.exe$/.test(a.name));
      if (!exe) return;
      const version = rel.tag_name.replace(/^v/, "");
      const mo = Math.round(exe.size / 1e6);
      document.querySelectorAll("[data-download]").forEach((a) => (a.href = exe.browser_download_url));
      document.querySelectorAll("[data-version]").forEach((el) => (el.textContent = onAndroid ? TXT.a(version) : onMac ? TXT.m(version) : TXT.v(version)));
      document.querySelectorAll("[data-size]").forEach((el) => (el.textContent = TXT.s(version, mo)));
    })
    .catch(() => {});
})();
