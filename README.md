# ASCEND Marketing Agency website

Static site (HTML, CSS, JS), English only. No framework, no server.

## Edit
- Text and prices: `_tools/build.py`, then run `python3 _tools/build.py` to regenerate every page.
- Look: `assets/css/style.css`. Behaviour (menu, package builder, form): `assets/js/main.js`.
- Abanoub's photo: save it as `assets/abanoub.jpg` (portrait, about 800x1000) and run the build again.
- `_preview/` is only a one-file preview for review. Don't publish it.

## Contact form
On submit the form opens WhatsApp (01203243566) with the request written out, and posts the same details
to FormSubmit, which emails them to ascendc52@gmail.com.
- The first real submission from the live site makes FormSubmit send an activation email to ascendc52@gmail.com. Click "Activate Form" once.
- Optional after that: FormSubmit gives a random alias address; put it in `formEndpoint` in `assets/js/main.js` so the email isn't visible in the code.

## Publish on GitHub Pages
1. Create a repository and upload everything in this folder except `_preview/`.
2. Settings > Pages > Deploy from branch > `main` / root.
3. When the domain is ready: add it in Settings > Pages > Custom domain, and point the domain's DNS to GitHub Pages.

## Accounts (Firebase Authentication)
Visitors can create an account (email and password, or Google) and must be signed in to send the audit or package form.
Accounts stay off, and the form works without login, until `assets/js/auth-config.js` is filled in:
1. console.firebase.google.com > Add project (Google Analytics can stay off). The free Spark plan is enough.
2. Build > Authentication > Get started > Sign-in method: turn on Email/Password and Google.
3. Project settings (gear) > General > Your apps > Web (</>): register the app, copy the `firebaseConfig` values into `assets/js/auth-config.js`.
4. Authentication > Settings > Authorized domains: add `abanoubh455-arch.github.io` (and your domain later).
To let people send requests without signing in, set `requireLogin: false` in the same file.
