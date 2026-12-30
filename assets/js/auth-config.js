/* ASCEND accounts: Firebase settings.
   Accounts stay switched off until this is filled in. Until then the forms work without login.

   How to fill it in (once):
   1. Firebase console > your project > Project settings (gear) > General > Your apps > Web app.
   2. Copy the values from the "firebaseConfig" block it shows and paste them below, between the quotes.
   These values are meant to sit in a public website; they are not a password.
   3. Firebase console > Authentication > Settings > Authorized domains: add the site's address
      (for GitHub Pages that is abanoubh455-arch.github.io, and later your own domain).
*/
window.ASCEND_AUTH = {
  // true = visitors must sign in before sending an audit or package request
  requireLogin: true,
  firebase: {
    apiKey: "",
    authDomain: "",
    projectId: "",
    appId: ""
  }
};
