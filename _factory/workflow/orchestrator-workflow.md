## Orchestrator Workflow

0. If requirements are unclear, run `_factory/mode/intake.md` to produce a clean brief for `00-intake/deal-brief.md`.
0b. Use `_factory/workflow/workflow-router.md` (via Intake) to select scenario steps (single vs bundle, bilingual, urgent, missing attachments).
0c. Follow the 5-step operating loop: `_factory/workflow/engagement-steps.md`.
0d. Enforce mode ordering gates: `_factory/workflow/mode-protocol.md`.
1. Intake/triage the contract to classify the type (refer to `_factory/workflow/contract-types.md`), language profile, governing law, and available internal frameworks; write the JSON handoff and suggest agents.
2. Optionally run the doc mapper and terminologist (especially for bilingual files) to describe the structure, identify terminology gaps, and note where translation review is needed.
3. Launch the legal risk reviewer plus any specialized agents (dispute, tax, SLA, data, commercial) called out in triage; capture outputs in the deal artifacts (based on `ssot/templates/issue-log.md` and `ssot/templates/risk-register.md`).
4. If the deal needs clause improvement, the redline drafter or translation QA can propose cleaner language, and the commercial/tax agents can confirm numerical accuracy.
5. QA gatekeeper reviews the issue log, risk register, exec summary, and negotiation asks (based on `ssot/templates/exec-summary.md`) using `ssot/standards/severity-scale.md` and quality gates in `_factory/workflow/qa-gates.md`.
6. The orchestrator compiles final deliverables (memo, commentary, negotiation asks) and records which gates were open or closed in the final report thread.
