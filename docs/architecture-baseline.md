# THEAMS — Technical Architecture Baseline

**Document:** EMAP-HCA-IT-002  
**Version:** 1.0  
**Status:** Draft for technical approval  
**System:** Trinity Human Excellence Academy Management System

## 1. Purpose

Define the technical baseline for a governed academy platform supporting curriculum, participants, faculty, learning delivery, assessment, internal certification, quality assurance and executive reporting.

## 2. Architecture principles

- Security and privacy by design.
- Role-based access control and least privilege.
- Separation of academic, HR, finance, audit and sensitive wellbeing data.
- Traceable approvals and immutable audit events where appropriate.
- Versioned curriculum and controlled documents.
- Mobile-first, responsive interface.
- 13-language target, including RTL support for Arabic and Hebrew.
- SCORM 1.2 and SCORM 2004 compatibility target.
- No production personal data in development environments.

## 3. Proposed logical layers

1. Presentation: participant portal, faculty portal, administrator workspace, executive dashboard.
2. Identity: SSO, MFA, session management, RBAC and permission policy.
3. Application services: academy governance, enrollment, curriculum, class scheduling, attendance, assessment, certification, QA and reporting.
4. Learning services: LMS, SCORM player, learning content and progress records.
5. Data services: relational database, private object storage, audit log and analytics.
6. Integration: Trinity Workspace Cloud System, HRIS and approved identity providers.

## 4. Core domains

- Academy, School, Curriculum, Module, Lesson
- Participant, Enrollment, Cohort, Class, Attendance
- Faculty, Qualification, Teaching Assignment, Mentor Assignment
- Assessment, Question, Rubric, Submission, Result
- Certificate, Certificate Verification
- Policy, Controlled Document, Approval, Audit Event
- QA Finding, Risk, Corrective Action
- Budget and Procurement
- Wellbeing Case — segregated restricted domain

## 5. Security and privacy controls

- Enforce authorization on the server/API; hiding UI elements is not access control.
- MFA for privileged roles.
- Encrypt data in transit and at rest.
- Keep secrets outside source control.
- Apply data minimization, purpose limitation and retention schedules.
- Record access to sensitive records.
- Restrict wellbeing case access to specifically authorized qualified professionals.
- Do not expose counselling or health details in general HR or executive analytics.
- Provide backup, restoration and incident response procedures.
- Conduct security testing before any live deployment.

## 6. Governance and segregation of duties

- Board of Directors: strategic accountability and reserved approvals.
- Academy Governing Council: academic oversight.
- Academy Executive Director: operational accountability.
- Academic Lead: curriculum and academic standards.
- Quality Assurance / Internal Audit: independent verification.
- IT: platform operations and technical security.
- Finance: authorized budget and procurement controls.

No person should approve their own assessment, procurement or audit finding closure where independent review is required.

## 7. Proposed implementation stages

### Stage 1 — Foundation
Repository baseline, UI, identity architecture, RBAC model, data dictionary and document control.

### Stage 2 — Core operations
Participant, faculty, curriculum, cohort, class and attendance modules.

### Stage 3 — Learning and assessment
LMS, SCORM player, question bank, rubrics, remedial workflow and results.

### Stage 4 — Certification and assurance
Internal certificate registry, QA findings, risk register, audit trails and reporting.

### Stage 5 — Pilot readiness
Privacy impact review, threat model, penetration testing, backup/restore test, user acceptance testing and formal approval.

## 8. Acceptance gates

A module is not production-ready until requirements, role permissions, validation, audit logging, error handling, security tests, backup/recovery impact and user acceptance evidence are documented.

## 9. Current repository status

The initial repository release is a static front-end prototype. No production backend, database, authentication, SCORM engine, live participant records or certificate service has been implemented or verified.
