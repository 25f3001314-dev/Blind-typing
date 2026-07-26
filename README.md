# Blind Typing — Practice site

Lightweight static typing-practice site suitable for deploying to Vercel.

Quick start (serve locally):

```bash
# from workspace root
python3 -m http.server --directory public 8000
# then open http://localhost:8000
```

To regenerate `public/data/dictionary.json` from a plaintext file (one sentence per line):

```bash
python3 scripts/preprocess.py path/to/input.txt > public/data/dictionary.json
```

Deployment: connect this repository to Vercel and set the output directory to `public` (Vercel will serve static files).

Teacher & accounts (demo):

- This repo includes a simple client-side account system for demos. Accounts are stored in browser `localStorage` and are NOT secure for production.
- A teacher can register by selecting `Teacher` and entering the shared teacher code. Change the code in `public/app.js` constant `TEACHER_CODE` before sharing.

Vercel production deploy
-----------------------

Two easy options to deploy to production on Vercel:

1) Quick (local CLI)

	- Install Vercel CLI: `npm i -g vercel`
	- Login once: `vercel login`
	- From this repo root run:

```bash
vercel --prod
```

	When prompted, choose the project settings and set the project root to the repository root. This repository includes `vercel.json` which maps the `public` folder for static hosting.

2) Recommended (GitHub integration)

	- Push this repository to GitHub and connect it in the Vercel dashboard (Import Project).
	- In project settings, set the `Output Directory` to `public` (or leave default; `vercel.json` will route to `public`).
	- Vercel will create deployments automatically on push; the deployment will be available at the assigned production URL.

Advanced: CI deploys using `vercel/action` are possible if you want a GitHub Action; I'll add one on request (requires a `VERCEL_TOKEN` repo secret).


