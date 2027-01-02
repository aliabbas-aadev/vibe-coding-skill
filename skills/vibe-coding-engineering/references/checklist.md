# 82-point production engineering checklist

Use each number once in a full audit. Apply the control only where its purpose is relevant. A control can be satisfied by a suitable equivalent; explain the mapping, verification environment and any limits. Do not confuse code or configuration presence with observed production behavior.

The original 48 controls cover production engineering essentials. Points 49–80 extend the baseline with intentional design, deeper security verification and maintainability. The later security items require distinct evidence beyond the earlier controls. Points 81–82 cover privacy, legal readiness and age assurance.

### Performance and efficient data handling

1. **Redis caching.** Cache expensive, repeated read operations only when measurement and consistency requirements justify it. Use explicit TTLs, cache invalidation and scoped keys. Avoid secrets or cross-user data leakage. Verify cache hit/miss and stale-data behavior. A static asset cache or provider cache may be enough; no Redis dependency without need.

2. **Debounced search.** For search/filter inputs that trigger costly work or network requests, debounce updates, cancel stale requests and keep keyboard/assistive feedback responsive. Verify that quick typing does not produce stale results. Local small-list filtering can be immediate.

3. **Lazy loading.** Defer below-the-fold images, noncritical components and expensive modules. Do not lazy-load the primary above-the-fold LCP image; prioritize it appropriately. Test initial load and scroll behavior.

4. **WebP and image optimization.** Prefer optimized WebP/AVIF where supported; size images to their display needs, preserve quality, use responsive variants and width/height or aspect ratio. Provide appropriate alt text and avoid large unnecessary assets. Inspect the rendered results.

5. **API pagination.** Paginate potentially large collections using documented limits, stable sorting and cursor/offset semantics suitable for the use case. Reject excessive page sizes; test first, last, empty and invalid pages. Small fixed datasets do not require artificial pagination.

6. **N+1 query prevention.** Inspect data access for repeated per-item queries. Use joins, eager loading, batch reads, selected fields, appropriate aggregation or an equivalent pattern. Measure query counts on representative data.

7. **Brotli compression.** Enable Brotli for compressible assets when supported by the deployment provider, with gzip/identity fallback. Verify actual Content-Encoding, Vary and successful decoding on real HTTP responses. Do not precompress or set headers in conflict with platform behavior.

### User experience and interaction

8. **Skeleton states.** For noticeable asynchronous loading, show accessible, layout-matched placeholders or progress states. Avoid indefinite fake loading; expose error and timeout outcomes. Fast static content does not need skeletons.

9. **Optimistic updates.** Only use optimistic UI when an action is reversible, the response is reconciled and failures restore the previous state. Never report payments, reservations, submissions or irreversible operations as successful before confirmation.

10. **Prevent layout shift.** Reserve media, font and asynchronous UI dimensions. Avoid intrusive shifts, use appropriate font loading/fallback and inspect CLS or actual layout behavior.

11. **Responsive design.** Validate representative desktop, tablet and mobile widths, including 320px where the product targets small screens. Check horizontal overflow, touch target size, text wrapping, navigation, forms, contrast and accessibility.

12. **Empty states.** For variable lists, searches and data views, handle no results, no initial data, loading and errors distinctly. Provide useful next actions; never invent records just to fill a screen.

13. **Smooth transitions.** Use subtle, purposeful motion without disrupting navigation or task completion. Honor prefers-reduced-motion; avoid unnecessary animation, long transitions and layout instability.

### Security and privacy

14. **Argon2id passwords.** If the application stores passwords, use a reputable, adequately configured Argon2id implementation, unique salts, secure reset and migration strategy. Prefer managed authentication when appropriate. Never store plaintext or implement custom cryptography. Not applicable without password storage.

15. **Server-side secrets.** Keep keys, credentials and privileged tokens in protected environment/secrets management, never client bundles, repositories, screenshots or logs. Ship safe examples only. Rotate exposed secrets, scope privileges and verify no secrets leak in builds.

16. **Role-based access control (RBAC).** Where roles exist, define permissions explicitly and enforce them server-side for every protected action. Deny by default, test cross-role and cross-resource access. Public informational pages do not require invented roles.

17. **SQL injection prevention.** Use parameterized queries, safe ORM bindings and input/schema validation; avoid dynamic interpolation. For other storage systems, prevent equivalent injection risks (including spreadsheet formula injection). Test malicious or malformed inputs without touching real data.

18. **Rate limits and abuse protection.** Protect public forms, login, costly endpoints and integrations with appropriate rate limits, request size limits, honeypots or human verification as warranted. Use trustworthy client identity and meaningful 429 responses. Test quotas and prevention without blocking normal users.

19. **Secure cookies.** If cookies or sessions are used, set Secure, HttpOnly where appropriate and an intentional SameSite policy. Scope lifetime and paths, rotate sessions, handle CSRF as required, and verify actual headers. Do not add cookies solely to meet this control.

### Reliability and scalable operation

20. **Horizontal scaling.** Where traffic or availability requirements justify it, design for additional service instances and test realistic capacity. Use managed platform capabilities when suitable; avoid premature distributed systems for small projects.

21. **Background job queues.** Use a durable queue for long-running, bursty or retryable background tasks only when the required latency and reliability justify it. Bound retries; deduplicate side effects; monitor backlog, failures and dead-letter handling. Test interrupted workers and repeated delivery. Short synchronous operations do not need a queue.

22. **Stateless servers.** Avoid reliance on per-process mutable state for durable sessions, queues or user data across instances. Use appropriate shared durable storage. Pure static assets are already stateless.

23. **Load balancing.** If multiple instances are required, distribute requests safely with health checks, graceful shutdown and routing consistency. Verify provider configuration or failure behavior; do not install load balancers for a one-instance or managed static site without a need.

24. **Circuit breakers.** For external dependencies that can fail persistently, bound failures with timeouts, limited retries/backoff and, when warranted, circuit breaker states. Fail gracefully and test dependency outages. Do not retry irreversible actions blindly.

25. **Idempotency keys.** For retried or consequential writes, use a unique operation/request key, server-side uniqueness or transactional handling and payload matching. Return the original result on genuine replay; reject mismatched payload reuse. Test concurrent duplicate requests, timeout/retry and partial failures.

26. **Automated database backups.** If the service stores valuable data, define encrypted, access-controlled backup/snapshot schedules, retention, recovery objectives and tested restores. For managed databases or Sheets, verify the provider's actual backup/export policy. Never claim a backup exists without evidence.

27. **Structured logging.** Emit consistent severity, event/action, timestamps, request or trace identifiers and useful error categories server-side. Redact personal data, credentials and tokens. Define retention and inspect sample failures.

28. **OpenTelemetry tracing.** For complex services or cross-service requests where distributed tracing adds value, propagate trace context, instrument relevant operations and configure a real collector/exporter. Verify traces arrive; do not add heavy telemetry to an unnecessary static site.

29. **Request timeouts.** Set sensible timeouts or cancellation on network requests, queries and background operations; distinguish timeout/abort from successful completion. Handle failures honestly and provide targeted retries where safe.

30. **End-to-end integration tests.** Test critical journeys through actual UI/API entry points and meaningful integrations, including error, permissions, mobile and retry conditions. Use isolated/staging environments and synthetic fixtures. Record what is mocked vs. actually connected.

31. **Automatic rollback.** For production deploys where supported, use health gates, immutable versions and an automated or documented safe rollback strategy. Confirm previous versions can be restored and database changes are compatible. Do not test rollback by disrupting real users.

32. **p95 latency monitoring.** For production paths with performance requirements, measure p95 latency, error rate and traffic using representative real or synthetic telemetry. Set a baseline and alert threshold justified by the service. Do not substitute a single local timing for monitoring data.

### Delivery and backend efficiency

33. **CDN.** Serve public static assets via an appropriate CDN/edge cache where beneficial. Use immutable or versioned asset URLs and correct cache-control; do not publicly cache personalized or private responses. Verify cold/fresh and repeat visits.

34. **Database indexes.** Index important filters, joins, ordering and uniqueness requirements based on query patterns; check query plans and write overhead. Avoid indexing indiscriminately.

35. **Page-level code splitting.** Load page-specific scripts/modules and styles on demand when beneficial, avoid a large application-wide bundle, and check the generated output. Static multipage HTML can naturally achieve this through separate documents and small scripts.

36. **Connection pooling.** For database-backed services, configure appropriate pooling/driver for the runtime; bound connections and handle transaction behavior safely. Serverless runtimes may require a provider-managed pool. No database connection means no pool is needed.

### UX quality and recovery

37. **Dark mode.** Offer a coherent dark theme when useful and aligned with product requirements (system preference, optional explicit choice, accessible contrast). Respect established brand and avoid adding a theme unnecessarily to a tightly defined single-theme project.

38. **Toast notifications.** Provide concise, accessible contextual action feedback when helpful. Use appropriate live regions/inline status for important errors and persistent messages; never rely on transient toast alone for critical outcomes.

39. **Form validation errors.** Validate input on client for usability and server for trust, identify individual fields clearly, expose accessible errors and preserve safe inputs. Test required, malformed, overlong and hostile values. Never claim a submission succeeded before actual confirmation.

40. **Undo.** Where users perform reversible edits or destructive actions, provide undo/trash/restore or an explicit confirmation appropriate to the risk. Account for concurrent changes and side effects. Do not imply irreversible external actions can be undone.

### Advanced security

41. **Two-factor authentication (2FA).** When accounts, admins or sensitive data exist, use supported strong MFA/2FA for relevant users, especially privileged accounts. Handle enrollment/recovery and rate limits securely. Do not create unnecessary accounts for public websites.

42. **Row-level security (RLS).** Where the database supports it and tenant/user isolation is needed, define RLS policies or an equivalent server-enforced boundary. Verify least-privilege runtime roles do not bypass policy and test access across tenants; do not blindly enable policies in production.

43. **Webhook signature validation.** For webhooks, verify provider-defined signatures against the raw request, protect against replay and timestamp abuse, and handle duplicates securely. Reject invalid signatures before side effects. Use official provider docs and tests; no webhook means no webhook validation.

44. **Updated dependencies.** Use supported, pinned versions, lockfiles and dependency/security audits. Apply compatible security updates, keep build/runtime repeatable and test after upgrade. Avoid unnecessary dependencies; a vanilla static site may have no runtime package dependencies.

### Observability and safe releases

45. **Error tracking.** Capture actionable production failures with appropriate context and redaction, aggregate/deduplicate alerts, define routing and verify errors arrive. Minimize client identifiers and respect privacy/consent; choose a simple solution when demand is low.

46. **Feature flags.** Use controlled flags/configuration for high-risk, staged or optional changes when justified; include defaults, owners, expiration and test both states. Never expose secrets in client flags or use flags as access control.

47. **Application health checks.** Expose a minimal health/readiness mechanism suitable for operating services, without divulging secrets. Verify dependencies where required and define expected response. For static sites, uptime and critical route/asset checks may suffice.

48. **Staging environment.** Use a separate preproduction preview or staging environment with isolated credentials/data, restricted access and no accidental indexing. Test critical flows and production-like behavior before authorized release; verify deployment and keep rollback available.

### Intentional interface design

49. **Define the visual system.** Establish brand-compatible colors, typography, spacing, density and semantic interaction states before implementation. Document or infer from verified brand assets; do not invent a brand direction against explicit preferences.
50. **Purposeful gradients.** Use gradients only where the design calls for them; avoid applying them mechanically to backgrounds, headings and buttons. Compare the rendered interface to the specified direction.
51. **Consistent button design.** Define hierarchy, shape, sizes, padding, hover, focus and disabled states. Ensure primary and secondary actions are distinguishable; preserve accessible interaction.
52. **Restrained effects.** Avoid unnecessary glows, neon shadows and borders. Keep effects that convey interaction or support a deliberate visual identity.
53. **Specific hero copy.** State what the product does, who it serves and why it matters; avoid vague filler and invented claims. Review the first visible screen.
54. **Meaningful icons and emojis.** Use a consistent icon family where symbols clarify actions; give icon-only controls accessible labels. Do not add decoration that conflicts with the brand or obscures purpose.
55. **Varied content layouts.** Choose a layout appropriate to the information, such as a timeline, list, comparison, screenshot, diagram or grid. Avoid repeating a card grid by default.
56. **Appropriate onboarding.** Match the interface to the workflow and its dependencies; use a sequence, wizard or other structure only where it improves comprehension and completion. Test navigation and input preservation.
57. **Meaningful labels.** Keep badges, pills and tags only if they convey useful, accurate status or metadata. Avoid redundant decorative labels.
58. **Visual hierarchy and density.** Prioritize essential content, meaningful whitespace, readable typography and a clear primary action; move secondary detail to a suitable page or disclosure.
59. **Truthful content.** Use verified details for statistics, testimonials, names, credentials, reviews, prices and affiliations. Mark unresolved placeholders in development and remove or resolve them before publication.
60. **Reference-led design review.** Translate selected references into section-level layout, spacing and typography requirements; respect source identities and rights. Compare actual desktop and mobile renders, then refine specific issues.

### Deeper security verification

61. **Session lifecycle.** Follow the authentication provider’s supported session strategy. Set appropriate expiry, refresh, logout and revocation; avoid unjustified long-lived authentication credentials in JavaScript-accessible local storage. Test expiry and session invalidation, not just cookie attributes.
62. **Server-enforced business rules.** Recompute prices, permissions, balances, quotas and eligibility from trusted state; never accept the browser’s assertion as authority. Use transactional constraints or concurrency-safe operations where necessary; test invalid transitions and simultaneous requests.
63. **Privileged integration boundaries.** Keep secret-bearing and privileged external API operations behind a validated, authorized server interface. Browser-designed public APIs are acceptable with appropriate least-privilege controls. Review request flows, output minimization and cost abuse.
64. **Resource ownership.** Authorize each protected object/action, independently of login or a role label. Reject unauthorized IDs, field updates and cross-tenant requests. Test against direct API access, not only hidden UI.
65. **Server-side schema validation.** Check required fields, types, ranges, unknown fields and payload limits at the trust boundary. Test realistic malformed and tampered requests; distinguish this control from frontend error presentation.
66. **XSS prevention.** Render untrusted data safely; sanitize intentional rich content and review unsafe HTML sinks. Configure an appropriate content security policy as defense in depth, not a substitute for safe output handling.
67. **Safe file uploads.** If uploads exist, restrict allowed formats and size; verify actual content server-side, use safe storage names and permissions, prevent execution, and scan or isolate where risk warrants it. Test oversized, mismatched and unauthorized files.
68. **CORS and CSRF.** Restrict sensitive cross-origin responses to required origins. For cookie-authenticated mutations, implement CSRF defenses appropriate to the auth model. CORS alone does not prevent unauthorized requests; test both origins and credentials.
69. **Authorization and RLS negative tests.** Test actual backend and database authorization using separate identities, roles and tenant contexts across permitted and forbidden CRUD operations. Include privileged/bypass roles and protected fields. Record test evidence; configuration alone is not a pass.

### Maintainable implementation and AI workflow

70. **Requirements and acceptance criteria.** Identify audience, core tasks, constraints, input/output contracts and measurable completion before a substantial build. Clarify consequential unknowns; do not invent requirements.
71. **Fit-for-purpose stack.** Choose or retain a stack suited to project needs, hosting, budget, team skills and maintenance. Explain major tradeoffs; avoid migrations or infrastructure introduced just to satisfy a checklist.
72. **Small, informed changes.** Inspect existing code, tests and conventions before editing. Preserve working subsystems and public contracts; prefer the smallest correct change and explain necessary unrelated modifications.
73. **Confirmed code cleanup.** Remove verified dead code, unused imports, old styles and redundant logic only after checking dynamic imports, file-based routing, templates and other references. Test surviving behavior.
74. **Reuse genuinely shared logic.** Consolidate duplicate components or logic with common behavior; do not force unrelated features into one brittle abstraction.
75. **Avoid unnecessary abstraction.** Add components, helpers and layers only when they provide separation, reuse, clarity or testability. Avoid designing speculative frameworks for simple features.
76. **Minimal state.** Use constants for static values and derive values from existing state where possible. Avoid duplicate state that can diverge; preserve necessary state for external synchronization and user interactions.
77. **Purposeful effects.** In React-like runtimes, reserve synchronization effects for external systems or genuine lifecycle requirements. Calculate derived render values directly; test subscriptions and cleanup. Not applicable to frameworks without equivalent effects.
78. **Clear conditional logic.** Simplify redundant conditions and nesting when equivalence is established. Preserve explicit security checks; test boundary cases such as nulls, permissions and route matching.
79. **Justified dependencies.** Check existing project capabilities before adding packages. Evaluate maintenance, licensing, size and security; remove a dependency only after confirming usage and testing. Distinct from updating vulnerable dependencies.
80. **Post-change review.** After implementing the feature, inspect the diff for unnecessary complexity, accidental scope changes and regressions; perform safe cleanup, review the result and rerun relevant tests. Report concrete evidence and remaining risks.


### Privacy and legal readiness

81. **Privacy policy and applicable legal obligations.** Identify the operator, target jurisdictions, intended users, product activities, actual data flows, vendors, retention and rights requests. Verify current applicable requirements using primary official sources; do not assume every law applies in every country. For a public site, provide a visible privacy notice or policy that accurately reflects real practices, accessible from the footer and at relevant collection points. Where applicable, implement lawful processing, data minimization, consent and preference controls, cookie/tracker disclosures, retention and deletion, access/correction/export procedures, third-party processor and transfer safeguards, and appropriate handling of children’s data. Add accurate terms of service, refund or cancellation information, accessibility disclosures, business/contact disclosures, licenses/attribution and other product-specific notices when required. Verify that the implementation matches the notices: test data collection, consent choices, access/deletion flows and policy links as applicable. Document unresolved jurisdiction, contractual or regulatory questions, and have qualified counsel or the responsible operator review substantive legal documents and decisions before release. Never invent compliance claims, copy unrelated policies, collect needless personal data, or treat generated legal text as proof of compliance. If a requirement does not apply, explain why; do not create unnecessary tracking or consent mechanisms merely to fill a checklist.


82. **Age assurance and parental or guardian consent.** For services likely to be used by minors, especially educational platforms or services involving accounts, payment, public profiles or sensitive data, assess age-related risks, applicable jurisdictions, lawful basis and product policies. Where an age check is necessary, collect only the minimum proportionate information (such as an age band or threshold result) rather than a full birth date or ID by default. If the user is under 18, apply appropriate child-safe defaults and determine whether parent/guardian authorization is required by applicable law, contract or justified service policy. Do not hard-code parental consent for every person under 18 or every website: the relevant legal age and obligations differ by jurisdiction and processing activity. If consent is required, use an appropriate, verifiable parent/guardian flow before the restricted registration, collection, payment or other action; record the minimum proof, support withdrawal or revocation when applicable, and provide a clear alternative or restricted experience while consent is pending. Test boundary ages, rejected, pending and withdrawn consent, and unauthorized attempts without using real children’s data. Avoid dark patterns, unnecessary identity collection, and false claims that a checkbox alone is sufficient. Verify current local law and provider requirements with official sources and qualified review. Anonymous public information that does not need age assurance should not acquire an unnecessary age gate.

Reference starting points for jurisdiction-specific review: [US FTC COPPA guidance](https://www.ftc.gov/business-guidance/resources/complying-coppa-frequently-asked-questions), [EU GDPR Article 8](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng), [UK ICO age-appropriate application](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/3-age-appropriate-application/). Check current requirements for the actual audience and service rather than assuming these regimes all apply.
