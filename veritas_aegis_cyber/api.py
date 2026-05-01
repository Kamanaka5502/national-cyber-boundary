from fastapi import FastAPI
from . import (
    PRODUCT, PRODUCT_VERSION, CORRIDOR, POLICY_VERSION, BOUNDARY,
    GOVERNING_BASIS_VERSION, EVALUATOR_VERSION, WRAPPER_BRANCH, SUBSTRATE_ROLE,
    STANDING_MODEL, CONTINUATION_MODEL, SUBSTRATE_INTERFACE, OPERATIONAL_BRIDGE
)
from .models import AccessRequest, DecisionResult, ReplayVerificationRequest, ReplayVerificationResult
from .resolver import evaluate

app = FastAPI(title=f"{PRODUCT} — {CORRIDOR}")

def _identity():
    return {
        "product": PRODUCT,
        "product_version": PRODUCT_VERSION,
        "corridor": CORRIDOR,
        "policy_version": POLICY_VERSION,
        "governing_basis_version": GOVERNING_BASIS_VERSION,
        "evaluator_version": EVALUATOR_VERSION,
        "wrapper_branch": WRAPPER_BRANCH,
        "substrate_role": SUBSTRATE_ROLE,
        "standing_model": STANDING_MODEL,
        "continuation_model": CONTINUATION_MODEL,
        "operational_bridge": OPERATIONAL_BRIDGE,
        "substrate_interface": SUBSTRATE_INTERFACE,
        "boundary": BOUNDARY,
    }

@app.get("/")
def root():
    return _identity()

@app.get("/healthz")
def healthz():
    data = _identity()
    data["service_status"] = "VALID"
    return data

@app.get("/readyz")
def readyz():
    data = _identity()
    data["readiness_status"] = "VALID"
    return data

@app.post("/evaluate/access", response_model=DecisionResult)
def evaluate_access(req: AccessRequest):
    return evaluate(req)

@app.post("/replay/verify", response_model=ReplayVerificationResult)
def replay_verify(payload: ReplayVerificationRequest):
    rebuilt = evaluate(payload.request)
    valid = (
        payload.receipt.request_hash == rebuilt.intent_receipt.request_hash and
        payload.receipt.state_hash == rebuilt.intent_receipt.state_hash and
        payload.receipt.policy_version == rebuilt.intent_receipt.policy_version and
        payload.receipt.governing_basis_version == rebuilt.intent_receipt.governing_basis_version and
        payload.receipt.evaluator_version == rebuilt.intent_receipt.evaluator_version and
        payload.receipt.boundary == rebuilt.intent_receipt.boundary
    )
    return ReplayVerificationResult(
        **_identity(),
        standing_status=rebuilt.standing_status,
        continuation_legitimacy=rebuilt.continuation_legitimacy,
        manifold_preservation_status=rebuilt.manifold_preservation_status,
        receipt_verification="VALID" if valid else "INVALID",
        replay_status="MATCH" if valid else "MISMATCH",
    )
