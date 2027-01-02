<div align="center">

# Vibe Coding Engineering Skill

**82 practical controls for building, reviewing and shipping better software with AI.**

![Agent Skills](https://img.shields.io/badge/Agent%20Skills-Standard-2563EB?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-16A34A?style=for-the-badge)
![Controls](https://img.shields.io/badge/Controls-82-0F172A?style=for-the-badge)
![No runtime dependencies](https://img.shields.io/badge/Runtime%20Dependencies-0-16A34A?style=for-the-badge)

Created by **Ali Abbas Warraich · [AA Developers](https://www.aadevelopers.online/)**

</div>

## Why this skill exists

Generating an application is not the same as engineering a dependable product. This skill gives a capable coding agent a repeatable approach to production readiness, security, intentional UI design and maintainability. It also covers privacy, legal readiness and age-appropriate safeguards.

No framework is imposed. No API keys, MCP server, additional packages or runtime dependency are required by the skill itself.

## Installation

The package follows the [Agent Skills open specification](https://agentskills.io/specification). It works with agents that support that format. Confirm your host's supported installation methods; no single loader supports every AI chat or agent.

**After you publish this repository as `aliabbas-aadev/vibe-coding-skill`**, install using the [Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add aliabbas-aadev/vibe-coding-skill --skill vibe-coding-engineering
```

To try a local checkout instead:

```bash
npx skills add . --skill vibe-coding-engineering
```

Review the skill and the installer before running them. Choose the agents and installation scope in the installer.

### Manual installation

Copy the **entire** `skills/vibe-coding-engineering/` directory into the skill directory supported by your agent.

| Agent | Project-scoped directory | Invoke |
|---|---|---|
| Codex | `.agents/skills/vibe-coding-engineering/` | `$vibe-coding-engineering` |
| Claude Code | `.claude/skills/vibe-coding-engineering/` | `/vibe-coding-engineering` |
| Other skills-compatible tools | See their documentation or the Skills CLI picker | Select or name the skill |
| Agent without skill support | Keep the folder in the project; instruct the agent to read SKILL.md and references/checklist.md | Explicit prompt |

Official guidance: [Codex skills](https://developers.openai.com/codex/skills), [Claude Code skills](https://code.claude.com/docs/en/skills), [Skills CLI](https://www.skills.sh/docs/cli).

## Example prompts

- "Use vibe-coding-engineering. Audit this repository against all 82 controls. Do not modify the code; provide evidence and a prioritized remediation plan."
- "Use vibe-coding-engineering to build this application. Apply only the relevant controls, preserve the chosen stack and test the core workflow."
- "Review the existing checkout flow for security, data integrity and unnecessary complexity. Fix authorized issues, test against synthetic fixtures, and report remaining blockers."
- "Perform a release review. Distinguish local, staged and production evidence; do not deploy."

## The 82-point standard

| Points | Focus |
|---|---|
| 1–7 | Performance and data handling |
| 8–13 | User experience |
| 14–19 | Security and privacy |
| 20–32 | Reliability and scalability |
| 33–36 | Delivery and backend efficiency |
| 37–40 | UX quality and recovery |
| 41–44 | Advanced security |
| 45–48 | Observability and releases |
| 49–60 | Intentional interface design |
| 61–69 | Deeper security verification |
| 70–80 | Maintainability and AI workflow |
| 81 | Privacy policy and legal readiness |
| 82 | Age assurance and parental consent |

[Read the full checklist](skills/vibe-coding-engineering/references/checklist.md) · [Audit report template](skills/vibe-coding-engineering/assets/audit-report.md)

A complete audit reports each control as **Implemented**, **Partial**, **Pending**, or **N/A** with evidence or an explanation. It is not a security or legal compliance certification or a promise that every framework needs every control.

## Repository structure

```text
vibe-coding-skill/
├── README.md
├── LICENSE
├── skills/
│   └── vibe-coding-engineering/
│       ├── SKILL.md
│       ├── LICENSE
│       ├── references/
│       │   └── checklist.md
│       └── assets/
│           └── audit-report.md
└── tests/
    └── validate.py
```

Validate the repository with Python 3 (standard library only):

```bash
python tests/validate.py
```

The validation checks packaging, frontmatter, all 82 numbered controls, reference paths and required report statuses. It does not prove model behavior or production security. Test this skill on real, authorized tasks in your chosen agent before treating it as a team standard.

## License

Licensed under the [MIT License](LICENSE). Copyright (c) 2026 Ali Abbas Warraich.
