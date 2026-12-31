/* ASCEND accounts: sign up, sign in, Google sign-in, password reset (Firebase Authentication). */
{
  const SET = window.ASCEND_AUTH || {};
  // Either the four fields in auth-config.js, or the whole "const firebaseConfig = {...}" block pasted at its end.
  const pasted = (typeof firebaseConfig !== "undefined" && firebaseConfig) || null; // eslint-disable-line no-undef
  const cfg = (SET.firebase && SET.firebase.apiKey) ? SET.firebase : (pasted || {});
  const ON = !!(cfg.apiKey && cfg.authDomain && cfg.projectId);
  const PREVIEW = document.body.dataset.preview === "1";
  const SDK = "https://cdn.jsdelivr.net/npm/firebase@10.12.2/";
  let auth = null, user = null;

  const $$ = s => [...document.querySelectorAll(s)];
  const load = src => new Promise((ok, no) => { const s = document.createElement("script"); s.src = src; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
  const esc = v => String(v ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const MSG = {
    "auth/invalid-credential": "Wrong email or password.",
    "auth/wrong-password": "Wrong email or password.",
    "auth/user-not-found": "No account with this email. Create one instead.",
    "auth/email-already-in-use": "This email already has an account. Sign in instead.",
    "auth/weak-password": "Use a password of at least 6 characters.",
    "auth/invalid-email": "That email address doesn't look right.",
    "auth/too-many-requests": "Too many tries. Wait a minute and try again.",
    "auth/popup-closed-by-user": "The Google window was closed before signing in.",
    "auth/popup-blocked": "Your browser blocked the Google window. Allow pop-ups and try again.",
    "auth/unauthorized-domain": "This website address isn't allowed in Firebase yet.",
    "auth/network-request-failed": "No connection. Check your internet and try again."
  };
  const errText = e => MSG[e?.code] || "Something went wrong. Please try again.";

  // where to go after signing in
  const nextKey = "ascend_next";
  const setNext = href => { try { sessionStorage.setItem(nextKey, href); } catch (_) {} };
  const takeNext = () => { let v = ""; try { v = sessionStorage.getItem(nextKey) || ""; sessionStorage.removeItem(nextKey); } catch (_) {} return v; };
  const go = href => { if (!href) return; if (href.startsWith("#")) location.hash = href; else location.href = href; };

  function render() {
    $$(".acct-link").forEach(a => a.textContent = user ? "My account" : "Sign in");
    $$("[data-acct]").forEach(box => {
      box.querySelector("[data-state=off]").hidden = ON;
      box.querySelector("[data-state=out]").hidden = !!user;
      box.querySelector("[data-state=in]").hidden = !user;
      if (user) {
        box.querySelector("[data-user-name]").textContent = user.displayName || user.email;
        box.querySelector("[data-user-email]").textContent = user.email || "";
      }
    });
    const gated = ON && SET.requireLogin !== false && !user;
    $$("[data-gate]").forEach(g => g.hidden = !gated);
    $$("form[data-lead]").forEach(f => {
      f.hidden = gated;
      const who = f.querySelector("[data-signed-in]");
      if (who) { who.hidden = !user; who.innerHTML = user ? `Signed in as <bdi>${esc(user.email)}</bdi>` : ""; }
      if (user) {
        if (f.elements.name && !f.elements.name.value) f.elements.name.value = user.displayName || "";
        if (f.elements.email && !f.elements.email.value) f.elements.email.value = user.email || "";
      }
    });
  }

  function status(box, text, ok) {
    const s = box.querySelector(".status");
    s.className = "status show " + (ok ? "ok" : "err");
    s.textContent = text;
  }

  // tabs
  document.addEventListener("click", e => {
    const tab = e.target.closest("[data-tab]");
    if (tab) {
      const box = tab.closest("[data-acct]");
      box.querySelectorAll("[data-tab]").forEach(t => t.setAttribute("aria-selected", t === tab ? "true" : "false"));
      box.querySelectorAll("form[data-auth]").forEach(f => f.hidden = f.dataset.auth !== tab.dataset.tab);
      box.querySelector(".status").className = "status";
      return;
    }
    const gate = e.target.closest("[data-gate] a[data-to]");
    if (gate) setNext(gate.dataset.back);
  });

  // forms
  document.addEventListener("submit", async e => {
    const f = e.target.closest("form[data-auth]");
    if (!f) return;
    e.preventDefault();
    const box = f.closest("[data-acct]");
    if (!ON) { status(box, PREVIEW ? "Preview only: accounts work on the live site once Firebase is connected." : "Accounts open very soon. Meanwhile, send your request from the contact page.", false); return; }
    const email = f.elements.email.value.trim(), pass = f.elements.password.value;
    const btn = f.querySelector("button[type=submit]"); btn.disabled = true;
    try {
      if (f.dataset.auth === "signup") {
        const cred = await auth.createUserWithEmailAndPassword(email, pass);
        const name = f.elements.name.value.trim();
        if (name) await cred.user.updateProfile({ displayName: name });
        user = auth.currentUser; render();
      } else {
        await auth.signInWithEmailAndPassword(email, pass);
      }
      f.reset();
    } catch (err) { status(box, errText(err), false); }
    btn.disabled = false;
  });

  document.addEventListener("click", async e => {
    const g = e.target.closest("[data-google]"), r = e.target.closest("[data-reset]"), o = e.target.closest("[data-signout]");
    if (!g && !r && !o) return;
    const box = e.target.closest("[data-acct]");
    if (!ON) { status(box, PREVIEW ? "Preview only: accounts work on the live site once Firebase is connected." : "Accounts open very soon.", false); return; }
    try {
      if (g) await auth.signInWithPopup(new firebase.auth.GoogleAuthProvider());
      if (r) {
        const email = box.querySelector("form[data-auth=signin]").elements.email.value.trim();
        if (!email) { status(box, "Type your email above, then tap \"Forgot password\" again.", false); return; }
        await auth.sendPasswordResetEmail(email);
        status(box, "We sent a password reset link to your email.", true);
      }
      if (o) await auth.signOut();
    } catch (err) { status(box, errText(err), false); }
  });

  render();
  if (ON) {
    load(SDK + "firebase-app-compat.js").then(() => load(SDK + "firebase-auth-compat.js")).then(() => {
      firebase.initializeApp(cfg);
      auth = firebase.auth();
      auth.onAuthStateChanged(u => {
        const was = user; user = u; render();
        if (u && !was && document.querySelector("[data-acct]:not([hidden])") && document.body.dataset.page === "account") go(takeNext());
      });
    }).catch(() => { $$("[data-acct] .status").forEach(s => { s.className = "status show err"; s.textContent = "Couldn't load sign-in. Refresh the page."; }); });
  }
}
