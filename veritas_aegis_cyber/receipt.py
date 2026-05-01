import json, hashlib
from . import POLICY_VERSION, BOUNDARY, GOVERNING_BASIS_VERSION, EVALUATOR_VERSION
from .models import Receipt

def _stable_hash(value) -> str:
    data = json.dumps(value, sort_keys=True, separators=(",", ":")).encode()
    return "sha256:" + hashlib.sha256(data).hexdigest()

def make_intent_receipt(request_payload: dict, state_payload: dict) -> Receipt:
    return Receipt(
        receipt_type="INTENT",
        state_hash=_stable_hash(state_payload),
        request_hash=_stable_hash(request_payload),
        policy_version=POLICY_VERSION,
        governing_basis_version=GOVERNING_BASIS_VERSION,
        evaluator_version=EVALUATOR_VERSION,
        continuation_state="ROOT",
        parent_receipt_continuity=None,
        boundary=BOUNDARY,
        replay_status="MATCH",
    )

def make_effect_receipt(request_payload: dict, state_payload: dict, parent_receipt: Receipt) -> Receipt:
    return Receipt(
        receipt_type="EFFECT",
        state_hash=_stable_hash(state_payload),
        request_hash=_stable_hash(request_payload),
        policy_version=POLICY_VERSION,
        governing_basis_version=GOVERNING_BASIS_VERSION,
        evaluator_version=EVALUATOR_VERSION,
        continuation_state="CONTINUING",
        parent_receipt_continuity=parent_receipt.request_hash,
        boundary=BOUNDARY,
        replay_status="MATCH",
    )
