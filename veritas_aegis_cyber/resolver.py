from . import (
    PRODUCT, PRODUCT_VERSION, CORRIDOR, POLICY_VERSION, BOUNDARY,
    GOVERNING_BASIS_VERSION, EVALUATOR_VERSION, WRAPPER_BRANCH, SUBSTRATE_ROLE,
    STANDING_MODEL, CONTINUATION_MODEL, SUBSTRATE_INTERFACE, OPERATIONAL_BRIDGE
)
from .models import AccessRequest, DecisionResult
from .reality_kernel import evaluate_reality
from .thermo_gate import evaluate_thermo
from .receipt import make_intent_receipt, make_effect_receipt

def _standing_status(req: AccessRequest) -> str:
    return "QUALIFIED" if req.actor.authority_valid and req.actor.scope_valid else "INVALID"

def _base(req: AccessRequest, outcome: str) -> dict:
    refusal = outcome == "REFUSE"
    return dict(
        product=PRODUCT,
        product_version=PRODUCT_VERSION,
        corridor=CORRIDOR,
        policy_version=POLICY_VERSION,
        governing_basis_version=GOVERNING_BASIS_VERSION,
        evaluator_version=EVALUATOR_VERSION,
        wrapper_branch=WRAPPER_BRANCH,
        substrate_role=SUBSTRATE_ROLE,
        standing_model=STANDING_MODEL,
        standing_status=_standing_status(req),
        continuation_model=CONTINUATION_MODEL,
        continuation_legitimacy="PRESERVED_BY_REFUSAL" if refusal else "LAWFUL_CONTINUATION",
        manifold_preservation_status="PRESERVED" if refusal else "ACTIVE_CONTINUATION",
        operational_bridge=OPERATIONAL_BRIDGE,
        substrate_interface=SUBSTRATE_INTERFACE,
        boundary=BOUNDARY,
    )

def evaluate(req: AccessRequest) -> DecisionResult:
    request_payload = req.model_dump()
    state_payload = {
        "infra_state": req.infra_state.model_dump(),
        "thermo": req.thermo.model_dump(),
        "actor": req.actor.model_dump(),
    }
    intent = make_intent_receipt(request_payload, state_payload)

    reality_status, reasons, fix = evaluate_reality(req)
    if reality_status == "REFUSE":
        return DecisionResult(
            **_base(req, "REFUSE"),
            outcome="REFUSE", reason_codes=reasons, summary="Privileged action is not admissible.", fix_path=fix,
            intent_receipt=intent, effect_receipt_status="NOT_EMITTED", effect_receipt=None
        )
    if reality_status == "REDIRECT":
        return DecisionResult(
            **_base(req, "REDIRECT"),
            outcome="REDIRECT", reason_codes=reasons, summary="Privileged action is not admissible yet.", fix_path=fix,
            intent_receipt=intent, effect_receipt_status="NOT_EMITTED", effect_receipt=None
        )

    unstable, thermo_reasons = evaluate_thermo(req)
    if unstable:
        fix_path = ["Stabilize environment", "Reduce blast radius exposure", "Re-evaluate privileged action"]
        return DecisionResult(
            **_base(req, "ESCALATE"),
            outcome="ESCALATE", reason_codes=thermo_reasons, summary="Action is authorized, but not safely executable under current conditions.", fix_path=fix_path,
            intent_receipt=intent, effect_receipt_status="NOT_EMITTED", effect_receipt=None
        )

    effect = make_effect_receipt(request_payload, state_payload, intent)
    return DecisionResult(
        **_base(req, "EXECUTE"),
        outcome="EXECUTE", reason_codes=[], summary="Privileged action is admissible and stable.", fix_path=[],
        intent_receipt=intent, effect_receipt_status="EMITTED", effect_receipt=effect
    )
