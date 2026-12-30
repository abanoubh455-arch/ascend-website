/* ASCEND Marketing Agency — site script */
{
  /* ---------- Settings: change these in one place ---------- */
  const CONFIG = {
    whatsapp: "201203243566",            // 01203243566 in international format, no +
    email: "ascendc52@gmail.com",
    // Email delivery for the form (FormSubmit, free, no account).
    // The first real submission sends an activation email to the address above;
    // click "Activate" in it once, and every submission after that arrives by email.
    // After activation you can replace the address below with the random alias FormSubmit gives you.
    formEndpoint: "https://formsubmit.co/ajax/ascendc52@gmail.com"
  };
  const PREVIEW = document.body.dataset.preview === "1";

  /* ---------- Preview router (only in the single-file preview) ---------- */
  const views = [...document.querySelectorAll(".view")];
  const show = () => {
    if (!views.length) return;
    const id = (location.hash || "#en-home").slice(1);
    const target = document.getElementById(id);
    if (target && !document.getElementById("v-" + id)) { target.scrollIntoView(); return; }
    const v = document.getElementById("v-" + id) || document.getElementById("v-en-home");
    views.forEach(x => x.classList.toggle("active", x === v));
    document.documentElement.lang = v.dataset.lang;
    document.documentElement.dir = v.dataset.lang === "ar" ? "rtl" : "ltr";
    document.title = v.dataset.title;
    window.scrollTo(0, 0);
    reveal();
  };
  window.addEventListener("hashchange", show);

  /* ---------- Header: solid background after scrolling ---------- */
  const onScroll = () => document.querySelectorAll(".site-header").forEach(h => h.classList.toggle("scrolled", window.scrollY > 20));
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Mobile menu ---------- */
  document.addEventListener("click", e => {
    const t = e.target.closest(".menu-toggle");
    if (t) {
      const m = t.closest(".nav").querySelector(".menu");
      const open = m.classList.toggle("open");
      t.setAttribute("aria-expanded", open ? "true" : "false");
      return;
    }
    if (e.target.closest(".menu a")) document.querySelectorAll(".menu.open").forEach(m => m.classList.remove("open"));
  });

  /* ---------- Reveal on scroll ---------- */
  const io = "IntersectionObserver" in window ? new IntersectionObserver(es => {
    es.forEach(en => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
  }, { threshold: 0.12 }) : null;
  function reveal() {
    document.querySelectorAll(".reveal:not(.in)").forEach(el => io ? io.observe(el) : el.classList.add("in"));
  }

  /* ---------- Year ---------- */
  document.querySelectorAll("[data-year]").forEach(el => el.textContent = new Date().getFullYear());

  /* ---------- Package builder (prices page) ---------- */
  const fmt = n => n.toLocaleString("en-US");
  document.querySelectorAll("[data-calc]").forEach(calc => {
    const lang = calc.dataset.lang;
    const cur = lang === "ar" ? "ج.م" : "EGP";
    const items = [...calc.querySelectorAll(".calc-item")];
    const out = calc.querySelector("[data-out]");
    const send = calc.querySelector("[data-send]");
    const update = () => {
      let total = 0, count = 0, monthly = false; const lines = [];
      items.forEach(it => {
        const on = it.querySelector("input[type=checkbox]").checked;
        const q = it.querySelector(".qty input");
        const qty = q ? Math.max(1, parseInt(q.value, 10) || 1) : 1;
        if (q && String(qty) !== q.value) q.value = qty;
        if (!on) return;
        const sub = Number(it.dataset.price) * qty;
        total += sub; count++;
        lines.push({ name: it.dataset.name, qty: q ? qty : 0, sub, period: it.dataset.period });
        if (it.dataset.period === "month") monthly = true;
      });
      const disc = count >= 2 ? Math.round(total * 0.10) : 0;
      const final = total - disc;
      const L = lang === "ar"
        ? { none: "اختار خدمة أو أكتر عشان تشوف الإجمالي.", sub: "الإجمالي قبل الخصم", disc: "خصم 10% (أكتر من خدمة)", total: "الإجمالي", first: "إجمالي أول شهر", month: "شهريًا", once: "مرة واحدة", tip: "ضيف خدمة كمان وخد خصم 10% على الإجمالي.", incl: "الإجمالي شامل خصم الـ 10%.", x: "فيديو" }
        : { none: "Pick one or more services to see your total.", sub: "Subtotal", disc: "10% bundle discount", total: "Total", first: "First month total", month: "per month", once: "one-time", tip: "Add one more service to get 10% off the total.", incl: "Total includes the 10% bundle discount.", x: "videos" };
      if (!count) {
        out.innerHTML = `<p class="hint">${L.none}</p>`;
      } else {
        out.innerHTML =
          `<div class="line"><span>${L.sub}</span><span>${fmt(total)} ${cur}</span></div>` +
          (disc ? `<div class="line"><span>${L.disc}</span><span>- ${fmt(disc)} ${cur}</span></div>` : "") +
          `<div class="total"><span>${monthly ? L.first : L.total}</span><b>${fmt(final)}</b></div><p class="hint">${disc ? L.incl : L.tip}</p>`;
      }
      const head = lang === "ar" ? "أهلاً ASCEND، عايز الباكدج دي:" : "Hi ASCEND, I'd like this package:";
      const body = lines.map(l => `- ${l.name}${l.qty ? ` (${l.qty} ${L.x})` : ""}: ${fmt(l.sub)} ${cur}${l.period === "month" ? " " + L.month : l.period === "once" ? " " + L.once : ""}`).join("\n");
      const tail = count ? `\n${disc ? L.disc + ": -" + fmt(disc) + " " + cur + "\n" : ""}${monthly ? L.first : L.total}: ${fmt(final)} ${cur}` : "";
      calc.dataset.summary = count ? body + tail : "";
      send.classList.toggle("disabled", !count); send.setAttribute("aria-disabled", count ? "false" : "true");
    };
    send.addEventListener("click", () => {
      const text = calc.dataset.summary || "";
      window.__ascendPkg = text;
      try { sessionStorage.setItem("ascend_pkg", text); } catch (_) {}
      setTimeout(prefillPackage, 0);
    });
    calc.addEventListener("input", update);
    calc.addEventListener("change", update);
    calc.addEventListener("click", e => {
      const b = e.target.closest(".qty button"); if (!b) return;
      const inp = b.parentElement.querySelector("input");
      inp.value = Math.max(1, (parseInt(inp.value, 10) || 1) + Number(b.dataset.step));
      const box = b.closest(".calc-item").querySelector("input[type=checkbox]");
      box.checked = true;
      update();
    });
    update();
  });

  /* ---------- Carry a built package into the contact form ---------- */
  function prefillPackage() {
    let text = window.__ascendPkg || "";
    if (!text) { try { text = sessionStorage.getItem("ascend_pkg") || ""; } catch (_) {} }
    if (!text) return;
    document.querySelectorAll("form[data-lead]").forEach(form => {
      const msg = form.elements.message, sel = form.elements.service;
      if (msg && !msg.value.includes(text)) msg.value = text + (msg.value ? "\n\n" + msg.value : "");
      if (sel) sel.value = "package";
    });
  }

  /* ---------- Contact / Free Audit form ---------- */
  document.querySelectorAll("form[data-lead]").forEach(form => {
    const lang = form.dataset.lang;
    const status = form.querySelector(".status");
    const T = lang === "ar" ? {
      head: "طلب جديد من موقع ASCEND", name: "الاسم", email: "الإيميل", brand: "البراند", phone: "رقم الواتساب", link: "لينك البراند", service: "الخدمة", msg: "الرسالة",
      missing: "من فضلك اكتب الاسم واسم البراند ورقم الواتساب.",
      sent: "وصلنا طلبك، وهنرد عليك قريب على الواتساب.",
      waOpen: "اتفتح واتساب بالرسالة جاهزة، اضغط إرسال هناك.",
      waBlocked: "اضغط هنا عشان تبعت الطلب على واتساب",
      mailFail: "مقدرناش نبعت الإيميل دلوقتي، ابعت الطلب على واتساب أو على",
      preview: "دي نسخة معاينة: في الموقع الحقيقي الطلب هيوصل على الإيميل كمان."
    } : {
      head: "New request from the ASCEND website", name: "Name", email: "Email", brand: "Brand", phone: "WhatsApp", link: "Brand link", service: "Service", msg: "Message",
      missing: "Please add your name, brand name and WhatsApp number.",
      sent: "We got your request and will reply on WhatsApp soon.",
      waOpen: "WhatsApp opened with your message ready. Tap send there.",
      waBlocked: "Tap here to send your request on WhatsApp",
      mailFail: "We couldn't send the email just now. Send it on WhatsApp or to",
      preview: "This is a preview: on the live site the request also arrives by email."
    };
    const say = (html, cls) => { status.className = "status show " + cls; status.innerHTML = html; };
    form.addEventListener("submit", e => {
      e.preventDefault();
      const f = n => (form.elements[n]?.value || "").trim();
      if (f("_honey")) return;
      const data = { name: f("name"), brand: f("brand"), phone: f("phone"), email: f("email"), link: f("link"), service: form.elements.service.selectedOptions[0]?.text || "", message: f("message") };
      if (!data.name || !data.brand || !data.phone) { say(T.missing, "err"); return; }
      const text = `${T.head}\n${T.name}: ${data.name}\n${T.brand}: ${data.brand}\n${T.phone}: ${data.phone}` +
        (data.email ? `\n${T.email}: ${data.email}` : "") + (data.link ? `\n${T.link}: ${data.link}` : "") + `\n${T.service}: ${data.service}` + (data.message ? `\n${T.msg}: ${data.message}` : "");
      const wa = `https://wa.me/${CONFIG.whatsapp}?text=${encodeURIComponent(text)}`;
      // 1) WhatsApp: open right away (must happen inside the click)
      let opened = null;
      try { opened = window.open(wa, "_blank"); if (opened) opened.opener = null; } catch (_) { opened = null; }
      const waHtml = opened ? T.waOpen : `<a href="${wa}" target="_blank" rel="noopener">${T.waBlocked}</a>`;
      // 2) Email: post the same details to the form service
      if (PREVIEW) { say(`${waHtml}<br>${T.preview}`, "ok"); return; }
      say(waHtml, "ok");
      fetch(CONFIG.formEndpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify({ _subject: `${T.head}: ${data.brand}`, _template: "table", _captcha: "false", ...data })
      }).then(r => r.ok ? r.json() : Promise.reject(r.status))
        .then(() => { say(`${T.sent}<br>${waHtml}`, "ok"); form.reset(); window.__ascendPkg = ""; try { sessionStorage.removeItem("ascend_pkg"); } catch (_) {} })
        .catch(() => say(`${waHtml}<br>${T.mailFail} <bdi>${CONFIG.email}</bdi>`, "err"));
    });
  });

  show();
  prefillPackage();
  reveal();
}
