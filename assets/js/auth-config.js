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

// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
// TODO: Add SDKs for Firebase products that you want to use
// https://firebase.google.com/docs/web/setup#available-libraries

// Your web app's Firebase configuration
const firebaseConfig = {
  apiKey: "AIzaSyBbf7XhVbImGR8E76O6fPNq04ex1lCC8Co",
  authDomain: "ascend-website-f5001.firebaseapp.com",
  projectId: "ascend-website-f5001",
  storageBucket: "ascend-website-f5001.firebasestorage.app",
  messagingSenderId: "559745454977",
  appId: "1:559745454977:web:f5765589a5b2aa188dce80"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
