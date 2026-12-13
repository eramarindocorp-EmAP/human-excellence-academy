# THEAMS — GitHub-Native Technical Architecture

**Document:** EMAP-HCA-IT-002  
**Version:** 1.1  
**Status:** Draft for technical approval  
**System:** Trinity Human Excellence Academy Management System

## 1. Purpose

Define the technical baseline for a GitHub-only academy information and learning-content portal. GitHub is the sole platform for source control, documentation, work tracking, automated validation and static publication.

## 2. GitHub-native components

| Layer | GitHub capability |
|---|---|
| Source of truth | Git repository |
| Version control | Git commits, branches and tags |
| Change governance | Pull requests and review rules |
| Work management | Issues, Milestones and Projects |
| Structured public content | JSON files in repository |
| Documentation | Markdown files |
| Continuous validation | GitHub Actions |
| Static hosting | GitHub Pages |

No Fish, Supabase, Neon, Firebase, Vercel, external database or third-party backend is part of this baseline.

## 3. Application model

The application is a static HTML/CSS/JavaScript website. It can publish approved academy information, policies, public learning resources, curriculum outlines and illustrative dashboards. Public content is version-controlled in the repository and deployed through GitHub Pages.

## 4. Functional domains

- Academy profile and governance information
- Schools, curriculum, modules and lesson outlines
- Public learning resources
- Faculty and mentor framework information (public, non-personal content only)
- Assessment policy and rubrics (not live learner scores)
- Internal certification policy and public verification instructions (not private credential records)
- Quality assurance framework and public policy documents
- Non-sensitive work tracking through GitHub Issues / Projects

## 5. GitHub-only boundaries

GitHub Pages does not provide a private application backend, relational database, participant identity service or server-enforced role-based access control. GitHub repository permissions govern contributors, not academy learners using the public website.

A static website cannot safely operate private participant accounts, attendance, grades, personal certificates, counselling cases or confidential HR records. Do not simulate security by hiding front-end controls.

A future secure private participant system would require a suitable server-side data and identity capability. If the constraint remains strictly GitHub-only, these functions remain out of scope.

## 6. Data classification

### Public — permitted in repository and Pages
Approved academy overview, published curriculum, public learning resources, approved policies, non-sensitive diagrams and illustrative demo data.

### Internal — do not publish
Unapproved Board papers, internal deliberations, procurement records, restricted budgets, security details and draft personal information.

### Restricted — prohibited in this public static implementation
Participant identity data, contact details, attendance, grades, employee records, payroll, health information, counselling notes, psychological assessments, credentials, secrets and private keys.

Treat the published website and any public repository content as accessible to the public. A private repository does not make GitHub Pages a private authenticated application.

## 7. Security controls

- Minimal GitHub Actions permissions.
- Review workflow changes and pin third-party actions to immutable commit SHAs before production hardening.
- Require code review and protect the production branch where available.
- Never commit secrets or credentials.
- Publish only reviewed public content.
- Use Git history and repository export procedures for source recovery.
- Keep GitHub Issues and Projects free of personal or sensitive information.
- Review dependencies and workflow supply-chain risk.

## 8. Release workflow

1. Create a focused branch or approved change.
2. Commit source and documentation.
3. Open a pull request for material changes.
4. GitHub Actions validates the HTML entry point and curriculum catalogue.
5. Merge only after required review and checks.
6. GitHub Actions deploys the static artifact to GitHub Pages.
7. Verify the published URL and retain Actions run evidence.

## 9. Acceptance gates

The static portal is ready for public release only after content review, automated validation, mobile testing, language/RTL review, accessibility review, security review and successful Pages deployment.

## 10. Current status

Implemented in the repository:
- Responsive dashboard prototype.
- GitHub-only operating model.
- Version-controlled curriculum JSON.
- Python validation script.
- GitHub Actions validation and Pages deployment workflow.

Not implemented:
- Participant authentication or private accounts.
- Private database or API.
- Live enrollment, attendance, learner grades or personal certificates.
- SCORM runtime or secure LMS tracking.
- HRIS, payroll or wellbeing case management.
- Independent security/privacy assessment.

The current deliverable must be described as a GitHub-hosted academy information and learning-content portal, not a production HRIS or private LMS.
