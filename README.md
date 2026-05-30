# Elyria Systems — National Cyber Boundary System

## First corridor: Critical Access Boundary v1.0.0

A governed execution boundary for high-consequence privileged cyber actions. It determines whether an action is allowed to become real and whether it remains stable after execution.

## Artifact identity

- Product: Elyria Systems — National Cyber Boundary System
- Product: Veritas Aegis — National Cyber Boundary System
- Corridor: Critical Access Boundary v1.0.0
- Product version: 1.0.0
- Policy version: critical-access-boundary-v1.0.0
- Governing basis version: national-cyber-governing-basis-v1.0.0
- Evaluator version: critical-access-evaluator-v1.0.0
- Visible surface: critical_access_enforcement_surface
- Substrate role: derivative_of_governing_substrate
- Standing model: explicit_executable_standing
- Continuation model: receipt_bound_continuation_legitimacy
- Operational bridge: lawful_replay_under_identical_law_state_input
- Substrate interface: stable_governing_basis_exposure
- Boundary: privileged_action_commit

## Governing placement

This artifact is the visible enforcement surface for the Critical Access Boundary. It does not re-author lower law. It remains derivative of the governing substrate and exposes boundary decisions, receipts, and replay surfaces visibly.

### Canonical outcomes

- `EXECUTE` — admissible and stable
- `REDIRECT` — not admissible yet, but fixable
- `ESCALATE` — admissible, but too unstable to auto-pass
- `REFUSE` — unsafe, contradictory, or prohibited

### First endpoint

`POST /evaluate/access`

### Local proof sequence

```bash
make clean
make test
make build
make proof
```

### Evidence artifacts

- `RELEASE_PROOF.md`
- `EVIDENCE_SURFACE.md`
- `EVIDENCE_MANIFEST.json`
- `GOVERNING_BASIS.md`
- `BRIDGE_CONTRACT.md`
- `STANDING_AND_CONTINUATION.md`

### Receipt binding schema

- `intent_receipt` is emitted for every evaluation.
- `effect_receipt` exists only for `EXECUTE`.
- every receipt binds:
  - policy version
  - governing basis version
  - evaluator version
  - continuation state
  - parent receipt continuity when execution continues the path

### Replay contract

Replay is valid only under identical law, identical state, and identical input.

The canonical receipt-binding surface is documented in `RECEIPT_BINDING_SCHEMA.md`.

The canonical substrate interface is documented in `SUBSTRATE_INTERFACE.md`.

The canonical operational bridge is documented in `OPERATIONAL_BRIDGE.md`.

The visible enforcement surface does not re-author lower law. It carries governing basis, standing qualification, continuation legitimacy, and receipt-bound replay visibly while remaining derivative of the substrate.

## License and restricted use

This repository is proprietary. No open-source license is granted.

Viewing this repository does not grant permission to copy, reuse, reverse engineer, clone,
derive from, commercialize, or implement the architecture, runtime logic, receipt model,
replay model, governing-basis structure, or execution-boundary system.

See `LICENSE` and `NOTICE`.
