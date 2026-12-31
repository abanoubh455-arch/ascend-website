/* ASCEND accounts: Firebase settings.
   Accounts stay switched off until the Firebase settings are added here. Until then the forms work without login.

   EASIEST WAY:
   1. Firebase console > project ascend-website > Project settings (gear) > General >
      Your apps > ASCEND website > "SDK setup and configuration" > choose "Config" > press the Copy icon.
   2. Paste the whole block you copied (it starts with "const firebaseConfig = {") at the very end of this file,
      under the line that says PASTE BELOW, then press "Commit changes".
   These values are meant to sit in a public website; they are not a password.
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

// PASTE BELOW (the "const firebaseConfig = { ... };" block from Firebase):

