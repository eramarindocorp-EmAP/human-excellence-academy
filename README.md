# Eramarindo Human Excellence Academy — THEAMS

**Trinity Human Excellence Academy Management System**  
**BUILD THE SYSTEM. STRENGTHEN THE NATION.**

## GitHub-only delivery mandate

GitHub is the sole development and publication platform:
- Repository — source of truth and version history.
- Issues, Milestones and Projects — work tracking.
- Pull Requests — change review.
- Actions — validation and deployment automation.
- Pages — static website hosting.
- Markdown and JSON — controlled documentation and public curriculum content.

No Fish, Supabase, Neon, Firebase, Vercel, external database or third-party application backend is included.

## Current release

- Version: 0.2.0
- Status: Static application prototype
- Default branch: `main`
- Entry point: `index.html`

## Included

- Responsive executive overview dashboard.
- Participant, curriculum, faculty, assessment and governance navigation.
- Day / night theme.
- 13-language selector foundation, including Arabic and Hebrew RTL direction.
- Proposed 10-module curriculum totaling 140 learning hours.
- Version-controlled curriculum catalogue: `content/curriculum.json`.
- GitHub-native technical and operating documentation.
- GitHub Actions validation and Pages deployment workflow.

## Critical data boundary

GitHub Pages is static hosting, not a secure application server or database. Treat public repository content and the published website as public.

Never commit participant or employee personal data, attendance, grades, health or counselling records, confidential finance data, passwords, tokens or private keys. GitHub Issues and Projects are for non-sensitive work items only.

GitHub repository permissions govern contributors. They do not authenticate academy participants to the website. A static front end cannot enforce server-side RBAC or provide private participant accounts.

## Validate locally

Run:

```bash
python3 scripts/validate.py
```

Open `index.html` in a modern browser for the static prototype.

## GitHub Pages

The workflow at `.github/workflows/pages.yml` validates the repository and deploys the static site. If Pages has not been configured, open repository Settings → Pages and select GitHub Actions. Publication is not confirmed until a successful Actions run and the Pages URL are verified.

## Documentation

- `docs/architecture-baseline.md` — GitHub-native technical architecture.
- `docs/github-native-operating-model.md` — GitHub-only operating boundaries.
- `content/curriculum.json` — version-controlled academic catalogue.
- `scripts/validate.py` — repository content validation.

## Planned sequence

1. GitHub repository governance and automated validation.
2. Static academy portal and approved public learning content.
3. Curriculum and learning resource publication.
4. GitHub Issues / Projects operating workflow.
5. Pages publication and release verification.
6. Security, privacy and accessibility review.
7. Private participant functions remain out of scope unless an approved secure GitHub-native server capability becomes available.

## Status

This is an academy information and learning-content portal prototype. It is not a production HRIS, private LMS, participant database, counselling platform or certificate issuance system.
