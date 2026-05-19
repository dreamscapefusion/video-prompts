# Microstock Prompt Refinement (Web)

A single-page React + Tailwind CSS app that refines a rough creative idea into a microstock-ready package via a mocked 3-stage pipeline:

1. **Gemini** — expands the seed idea into a structured scene brief.
2. **ChatGPT** — produces the optimized master prompt and an anti-artifact negative prompt.
3. **Claude** — distills the result into a microstock title and keyword tag set.

Elegant dark-mode UI, animated stage-by-stage progress, copy-to-clipboard on every output card.

## Quick start

You have two options.

### 1. Zero-install preview (easiest)

Just open `web/standalone.html` directly in any modern browser. It loads React + Tailwind from a CDN and runs the entire app — same UI, same mocked pipeline, no build step.

```bash
# from the repo root
xdg-open web/standalone.html   # Linux
open web/standalone.html       # macOS
```

### 2. Full Vite dev workflow

```bash
cd web
npm install
npm run dev
```

Open the printed URL (default <http://localhost:5173>).

## Project layout

```
web/
├── index.html
├── package.json
├── postcss.config.js
├── tailwind.config.js
├── vite.config.js
└── src/
    ├── App.jsx
    ├── index.css
    ├── main.jsx
    ├── components/
    │   ├── OutputCard.jsx
    │   └── Pipeline.jsx
    └── services/
        └── mockApi.js     # <- swap this for the real backend
```

## Replacing the mock backend

`refinePrompt(idea, onProgress)` in `src/services/mockApi.js` is the single integration point. It returns:

```ts
{
  masterPrompt: string,
  negativePrompt: string,   // comma-separated tokens
  seo: { title: string, keywords: string[] }
}
```

The `onProgress` callback receives `{ stage, status, progress }` events for the three stages (`gemini`, `chatgpt`, `claude`).
