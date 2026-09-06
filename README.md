# Pratik Patil — Portfolio

Live site: [pratikportfolio.vercel.app](https://pratikportfolio.vercel.app/)

Pratik's production portfolio highlights cloud deployment, agentic systems, retrieval-augmented generation, and applied AI work. It is a lightweight static site with a small local “Byte” portfolio guide that answers from vetted project information in the browser.

## Run locally

Requires Node.js 20 or later.

```bash
npm run dev
```

Open `http://localhost:4173`.

## Validate and build

```bash
npm test
npm run build
```

The production files are generated in `dist/`.

## Structure

- `src/` — portfolio page, styling, Byte guide, engineering note, and static assets
- `tests/` — Byte knowledge and privacy-boundary tests
- `deployment/oracle-n8n/` — Docker Compose deployment reference for an n8n instance
- `automation/` — portfolio lead workflow documentation and export
- `docs/portfolio-content-sources.md` — source record for published project claims

## Deployment

Vercel builds the site with `npm run build` and publishes `dist/`, as defined in `vercel.json`.
