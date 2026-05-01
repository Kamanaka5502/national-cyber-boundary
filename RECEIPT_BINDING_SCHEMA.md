# Elyria Systems — National Cyber Boundary System

## Receipt Binding Schema for Critical Access Boundary v1.0.0

## Artifact identity

- Product: Elyria Systems — National Cyber Boundary System
- Corridor: Critical Access Boundary v1.0.0
- Product version: 1.0.0
- Policy version: critical-access-boundary-v1.0.0
- Governing basis version: national-cyber-governing-basis-v1.0.0
- Evaluator version: critical-access-evaluator-v1.0.0
- Wrapper branch: visible_ai_domain_wrapper
- Substrate role: derivative_of_governing_substrate
- Standing model: explicit_executable_standing
- Continuation model: receipt_bound_continuation_legitimacy
- Operational bridge: lawful_replay_under_identical_law_state_input
- Substrate interface: stable_governing_basis_exposure
- Boundary: privileged_action_commit

Each wrapper decision binds to:
- governing_basis_version
- evaluator_version
- continuation_state
- parent_receipt_continuity
- boundary
- replay_status

Binding rules:
- INTENT receipt is emitted for every evaluated action.
- EFFECT receipt is emitted only for EXECUTE.
- INTENT receipt continuation_state must be ROOT.
- EFFECT receipt continuation_state must be CONTINUING.
- EFFECT parent_receipt_continuity must bind to the INTENT request_hash.
- Replay is valid only under identical law, identical state, and identical input.
