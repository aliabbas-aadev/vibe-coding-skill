---
name: vibe-coding-engineering
description: Apply an 82-point engineering standard to substantial web or software builds, production-readiness audits, security hardening, privacy, child-safeguarding and legal-readiness checks, UI quality reviews, and release qualification. Verify relevant controls, avoid AI overengineering, and report evidence and exceptions. Use for explicit checklist requests or substantial project/release work; do not turn small edits into full audits.
license: MIT
metadata:
  author: Ali Abbas Warraich
  organization: AA Developers
  version: "1.2.0"
---

# Vibe Coding Engineering

Build reliable, maintainable software rather than merely generating working code. Use the numbered [82-point checklist](references/checklist.md) as a decision framework, not a mandate to add every technology.

## Choose a mode

- **Build or substantial enhancement:** determine requirements, examine current architecture, prioritize relevant controls, implement authorized changes, and verify success.
- **Audit:** inspect evidence read-only by default; classify all 82 controls if a complete audit was requested. Do not modify the repository or production unless asked.
- **Harden or remediate:** address the requested risks in priority order, preserve stable behavior and test the changes.
- **Release review:** verify applicable controls, integration behavior, safe rollout and rollback evidence. Deployment only with authorization.
- **Narrow edit:** use relevant principles only; no full checklist report unless requested.

## Workflow

1. Establish scope, intended users, actual stack, deployment environment, data flows and trust boundaries. For legal readiness, determine deployment and audience jurisdictions, data processing, and relevant product obligations before drafting notices or claiming compliance. Read project-level guidance and existing source before choosing changes. For missing critical requirements, clarify rather than invent.
2. Read the checklist. For a full audit, use every numbered item. For a targeted task, read only relevant sections. Mark inapplicable architecture or product features instead of adding them artificially. Preserve the existing design, framework and stable subsystem contracts.
3. Prioritize security, data integrity, user-visible correctness and privacy ahead of optional optimization. Identify the simplest adequate architecture. Separate local, staging and production concerns. Record provider-dependent items rather than claiming unverified capabilities.
4. In implementation mode, make the smallest correct authorized changes. Never expose secrets or private records, disable authorization to pass a test, invent public claims, or copy a design reference's exact identity/content. Do not install dependencies, services or infrastructure merely to satisfy a control. Do not mutate live data, provision paid services or publish/deploy without appropriate authorization.
5. Verify the actual paths: build/typecheck/lint where available; targeted unit and end-to-end tests; relevant negative cases, accessibility and representative viewport checks. Use isolated synthetic fixtures. Verify provider settings and runtime behavior only when accessible and authorized; clearly distinguish mocks from actual services.
6. Inspect the implementation diff and clean up confirmed dead code, duplicate logic, needless state/effects and unnecessary dependencies. Check references before removal. Rerun relevant tests after cleanup.
7. Report what changed or was observed, what remains unverified, and the next real action. For full audits, use [the audit report template](assets/audit-report.md); for focused work a concise evidence summary is sufficient.

## Status semantics

- **Implemented:** applicable control supported by concrete evidence in the stated environment.
- **Partial:** only some requirements are demonstrated; list what is missing.
- **Pending:** applicable control is not implemented or has not been verified; explain risk, blocker and next step.
- **N/A:** control does not apply to actual architecture or requirements; give the reason.

An audit is neither a security certification nor a legal opinion. Never report production readiness solely from a local demo, a configuration flag, a generated test or a checklist score. Explicitly flag unresolved material security, data integrity, privacy, legal and operational risks. Do not silently score N/A as an implemented feature.

## Key examples

- A static brochure site may have no database, login, queue, RLS or distributed tracing. Keep it simple; verify real layout, accessibility, assets, links and applicable deploy controls.
- A multi-tenant application must demonstrate cross-user access rejection, server-enforced business rules, concurrency-safe writes and session lifecycle behavior, not only visible UI.
- A redesign preserves verified brand and content; compare actual rendered sections to selected references and remove obsolete code only after confirming no use.

Use framework and provider documentation for version-dependent details. This skill does not provide new runtime tools, secrets, account access or elevated permissions.
