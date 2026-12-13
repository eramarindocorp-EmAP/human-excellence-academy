# THEAMS — GitHub-Native Operating Model

**Policy reference:** EMAP-HCA-IT-003  
**Version:** 1.0  
**Status:** Proposed operating model

## 1. Mandate

GitHub is the sole platform for source-code hosting, version control, technical documentation, issue tracking, change review, automated validation and static website publication for this project.

No Fish, Supabase, Neon, Firebase, Vercel, external database or third-party application backend is part of this implementation baseline.

## 2. GitHub components

| Capability | GitHub-native implementation |
|---|---|
| Source of truth | Git repository |
| Change history | Git commits |
| Controlled changes | Branches and pull requests |
| Work register | GitHub Issues |
| Milestones and planning | GitHub Projects / Milestones |
| Documentation | Markdown in repository |
| Curriculum catalogue | Version-controlled JSON |
| Automated checks | GitHub Actions |
| Static portal hosting | GitHub Pages |
| Release evidence | Actions run logs, commits, tags and release notes |

## 3. Application model

The current delivery is a static web application. The browser reads version-controlled public content files shipped with the website. GitHub Actions validates the repository and deploys the static output to GitHub Pages.

The static portal can publish:
- Academy profile, policies and governance framework.
- Curriculum catalogue and learning outlines.
- Public learning resources and reference materials.
- Public-facing progress information that contains no personal data.
- Demonstration dashboards clearly marked as illustrative.

## 4. Data boundary — mandatory

A public repository and GitHub Pages must be treated as public publication surfaces. Do not store:
- Participant names, contact details, identity documents or attendance records.
- Employee HR records, payroll or performance files.
- Counselling, health, wellbeing or psychological case notes.
- Passwords, access tokens, private keys, API secrets or credentials.
- Confidential budgets, commercial information or restricted Board papers.

Private repositories do not turn GitHub Pages into a secure private application. GitHub Issues and Projects are not a substitute for a protected personal-data database or a clinical case-management system.

## 5. Identity and access

GitHub account permissions control who can change repository content. They do not authenticate individual academy participants to a static website. Do not present client-side role selectors or hidden navigation as enforceable security controls.

A production participant portal with private records, individual login, server-enforced RBAC and secure transactions cannot be delivered by GitHub Pages alone. If the requirement remains strictly GitHub-only, those functions must remain out of scope until a suitable GitHub-native server capability is formally available and validated.

## 6. Release workflow

1. Make a focused change in a branch or approved change set.
2. Review the diff and documentation.
3. Run GitHub Actions validation.
4. Merge only after checks pass and required approvals are obtained.
5. Deploy through GitHub Pages Actions.
6. Verify the published site and retain release evidence.

## 7. Operational controls

- Protect the production branch where repository settings permit.
- Require review for material changes.
- Use least-privilege repository roles.
- Pin and review workflow actions; keep permissions minimal.
- Never place secrets in committed files or workflow logs.
- Maintain versioned backups through Git history and repository export procedures.
- Use Issues for non-sensitive work items only.
- Publish only approved, non-confidential material.

## 8. Current implementation status

Implemented:
- Static dashboard prototype.
- GitHub repository documentation.
- GitHub Pages workflow file.
- Version-controlled curriculum and technical specifications (as they are added).

Not implemented:
- Participant login or private accounts.
- Database or private participant records.
- SCORM runtime, grades or certificate issuance.
- Production HRIS or Trinity integrations.
- Verified Pages deployment until a successful Actions run and published URL are observed.

## 9. Acceptance statement

THEAMS may be described as a GitHub-hosted academy information and learning-content portal when Pages deployment is verified. It must not be described as a production HRIS, secure LMS, participant information system or private case-management platform until those capabilities exist and have passed independent testing.
