## QA Gates

At the QA gate, the gatekeeper reviews each issue and risk against:

- Severity definitions: `ssot/standards/severity-scale.md`
- Deliverable policy: `ssot/policies/deliverable-policy.md`

### Gate outcomes

- **Red**: any Critical issue remains open → stop sign-off, escalate, and reflect it in exec summary + negotiation asks.
- **Amber**: Major issues remain but are clearly tracked with an owner/decision path → deliverable can proceed with caveats.
- **Green**: no Critical issues; Major issues are tracked and mitigations are actionable.

The gatekeeper should publish a short checklist report (see `_factory/_agents/qa-gatekeeper.md`). A Red gate must be closed before signing off.

