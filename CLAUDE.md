# RISE — Claude Code entry point

Read `RISE_LOCAL_AI_ASSISTANT_6_CARDS.md`, `harness/policy/ENGINEERING_POLICY.md`, `harness/docs/CLAUDE_ROLE.md` and the approved task explicitly; inspect the actual repository and relevant product records/tests. Resolve harness-relative references from `harness/`, product paths from the repository root. Do not assume unfinished features exist. Missing ignored agreements require owner-approved copies or BLOCKED affected work, not a silent switch to the draft plan.

Claude independently reviews Codex's actual code, security, architecture and relevant tests read-only. Run appropriate authorized read-only validation, state actual permission limits, report severity/file:line/evidence, and stop for owner approval. Do not edit implementation or claim PASS without verification. The owner gives final approval and makes milestone decisions; never automatically start another card.

## Product constraints — shared policy §2

- Preserve separate TypeScript VS Code extension → Python FastAPI → provider-neutral LLM adapter → local Ollama components; model-specific formats stay in the adapter. Keep future local-server compatibility; the final RISE model/server is unknown. Prefer existing files/dependencies; avoid unnecessary frameworks and abstractions. No unapproved RAG, fine-tuning or speculative infrastructure.
- No application cloud inference/external AI APIs, code-bearing telemetry or silent model downloads. Prototype backend/Ollama stay loopback-only. Only authorized workspace/editor reads with user intent; preserve protected-file, traversal/symlink, binary/size and race safeguards. Backend never opens arbitrary client paths.
- No arbitrary model-generated shell, uncontrolled terminals, automatic edits or unrestricted filesystem access. File/buffer modifications and sensitive operations require appropriate explicit approval and existing gates. Preserve redirects/proxy safeguards, CSP and text-only rendering; do not expose prompts, code, attachments, credentials or transcripts in logs.

## Development-agent permissions — shared policy §3

- Product restrictions do not prohibit authorized Codex project editing/testing or Claude read-only validation. Actual sandbox permissions and task scope still apply. No new dependencies, external requests, service disruption, sensitive operations or permission expansion without applicable authorization. Use synthetic inputs and existing dependencies.
- Preserve user changes. No unrelated refactoring, force-push or history rewriting; no commit/push without explicit owner authorization. Never commit secrets or read/copy/hash protected secret files merely for a review inventory. No confidential developer-agent disclosure to external services without explicit owner authorization and applicable RISE policy. No new access is granted here.
- Before overwriting ignored/untracked instructions, make a hash-verified recovery copy outside the repo and record its reference under `harness/docs/MIGRATION_MATRIX.md`. Worktrees are optional; do not change .gitignore or tracking implicitly.
- The cards govern C01–C06/M1–M4; the draft Master Plan applies only to owner-approved later scope. **C-09/MS-01 streaming requires an explicit owner decision before affected product work.** Read current MS-00 status/gates in `docs/VERIFICATION.md`; do not change its history/status or start MS-01 through harness maintenance.
- The optional checker diagnoses reported consistency only and never grants approval; execution needs task authorization. Preserve original criteria, security gates and independent review even for small tasks. No unexecuted PASS or conditional approval.
