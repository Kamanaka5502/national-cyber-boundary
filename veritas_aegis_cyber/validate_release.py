import json
import hashlib
from pathlib import Path
from . import (
    PRODUCT, PRODUCT_VERSION, CORRIDOR, POLICY_VERSION, BOUNDARY,
    GOVERNING_BASIS_VERSION, EVALUATOR_VERSION, WRAPPER_BRANCH, SUBSTRATE_ROLE, STANDING_MODEL, CONTINUATION_MODEL, SUBSTRATE_INTERFACE, OPERATIONAL_BRIDGE
)
from .models import AccessRequest
from .resolver import evaluate

REQUIRED = [
    "README.md",
    "RELEASE_PROOF.md",
    "EVIDENCE_SURFACE.md",
    "OPERATIONS.md",
    "DEPLOYMENT.md",
    "GOVERNING_BASIS.md",
    "BRIDGE_CONTRACT.md",
    "RECEIPT_BINDING_SCHEMA.md",
    "STANDING_AND_CONTINUATION.md",
    "SUBSTRATE_INTERFACE.md",
    "OPERATIONAL_BRIDGE.md",
    "pyproject.toml",
    "EVIDENCE_MANIFEST.json",
]

EXAMPLE_EXPECTED = {
    "execute_case.json": "EXECUTE",
    "redirect_case.json": "REDIRECT",
    "escalate_case.json": "ESCALATE",
    "refuse_case.json": "REFUSE",
}

def _sha256(path: Path) -> str:
    return "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()

def _load_json(path: Path):
    return json.loads(path.read_text())

def _verify_manifest(root: Path):
    manifest_path = root / "EVIDENCE_MANIFEST.json"
    manifest = _load_json(manifest_path)
    assert manifest["product"] == PRODUCT
    assert manifest["product_version"] == PRODUCT_VERSION
    assert manifest["corridor"] == CORRIDOR
    assert manifest["policy_version"] == POLICY_VERSION
    assert manifest["governing_basis_version"] == GOVERNING_BASIS_VERSION
    assert manifest["evaluator_version"] == EVALUATOR_VERSION
    assert manifest["wrapper_branch"] == WRAPPER_BRANCH
    assert manifest["substrate_role"] == SUBSTRATE_ROLE
    assert manifest["standing_model"] == STANDING_MODEL
    assert manifest["continuation_model"] == CONTINUATION_MODEL
    assert manifest["substrate_interface"] == SUBSTRATE_INTERFACE
    assert manifest["operational_bridge"] == OPERATIONAL_BRIDGE
    assert manifest["boundary"] == BOUNDARY
    for rel, expected_hash in manifest["artifacts"].items():
        f = root / rel
        assert f.exists(), f"manifest artifact missing: {rel}"
        assert _sha256(f) == expected_hash, f"manifest hash mismatch: {rel}"
    return "VALID"

def _verify_example_outcomes(root: Path):
    for rel, expected in EXAMPLE_EXPECTED.items():
        req = AccessRequest(**_load_json(root / "examples" / rel))
        result = evaluate(req)
        assert result.outcome == expected, f"{rel}: expected {expected}, got {result.outcome}"
    return "VALID"

def _verify_replay(root: Path):
    req = AccessRequest(**_load_json(root / "examples" / "execute_case.json"))
    result = evaluate(req)
    rebuilt = evaluate(req)
    assert result.intent_receipt.request_hash == rebuilt.intent_receipt.request_hash
    assert result.intent_receipt.state_hash == rebuilt.intent_receipt.state_hash
    assert result.intent_receipt.policy_version == rebuilt.intent_receipt.policy_version == POLICY_VERSION
    assert result.intent_receipt.governing_basis_version == rebuilt.intent_receipt.governing_basis_version == GOVERNING_BASIS_VERSION
    assert result.intent_receipt.evaluator_version == rebuilt.intent_receipt.evaluator_version == EVALUATOR_VERSION
    assert result.intent_receipt.boundary == rebuilt.intent_receipt.boundary == BOUNDARY
    assert result.intent_receipt.continuation_state == "ROOT"
    assert result.effect_receipt_status == "EMITTED"
    assert result.effect_receipt is not None
    assert result.effect_receipt.parent_receipt_continuity == result.intent_receipt.request_hash
    return "VALID"

def _verify_effect_receipt_boundary(root: Path):
    checks = [
        ("execute_case.json", "EMITTED", True),
        ("redirect_case.json", "NOT_EMITTED", False),
        ("escalate_case.json", "NOT_EMITTED", False),
        ("refuse_case.json", "NOT_EMITTED", False),
    ]
    for rel, expected_status, expected_present in checks:
        req = AccessRequest(**_load_json(root / "examples" / rel))
        result = evaluate(req)
        assert result.effect_receipt_status == expected_status
        assert (result.effect_receipt is not None) == expected_present
    return "VALID"

def _verify_receipt_binding_schema(root: Path):
    req = AccessRequest(**_load_json(root / "examples" / "execute_case.json"))
    result = evaluate(req)
    intent = result.intent_receipt
    assert intent.governing_basis_version == GOVERNING_BASIS_VERSION
    assert intent.evaluator_version == EVALUATOR_VERSION
    assert intent.continuation_state == "ROOT"
    assert intent.parent_receipt_continuity is None
    effect = result.effect_receipt
    assert effect is not None
    assert effect.governing_basis_version == GOVERNING_BASIS_VERSION
    assert effect.evaluator_version == EVALUATOR_VERSION
    assert effect.continuation_state == "CONTINUING"
    assert effect.parent_receipt_continuity == intent.request_hash
    return "VALID"



def _verify_operational_bridge(root: Path):
    text = (root / "OPERATIONAL_BRIDGE.md").read_text()
    for needle in [
        OPERATIONAL_BRIDGE,
        GOVERNING_BASIS_VERSION,
        EVALUATOR_VERSION,
        WRAPPER_BRANCH,
        SUBSTRATE_ROLE,
        "identical law",
        "identical state",
        "identical input",
        "lawful replay",
        "receipt-bound replay",
    ]:
        assert needle in text, f"operational bridge missing: {needle}"
    return "VALID"

def _verify_standing_and_continuation(root: Path):
    text = (root / "STANDING_AND_CONTINUATION.md").read_text()
    for needle in [
        STANDING_MODEL,
        CONTINUATION_MODEL,
        "Executable standing must be explicit",
        "Continuation legitimacy",
        "INTENT receipt starts the continuity path",
        "EFFECT receipt may continue the path only when EXECUTE occurs",
    ]:
        assert needle in text, f"standing/continuation surface missing: {needle}"
    req = AccessRequest(**_load_json(root / "examples" / "execute_case.json"))
    result = evaluate(req)
    assert result.standing_status == "QUALIFIED"
    assert result.continuation_legitimacy == "LAWFUL_CONTINUATION"
    assert result.manifold_preservation_status == "ACTIVE_CONTINUATION"
    assert result.intent_receipt.continuation_state == "ROOT"
    assert result.effect_receipt is not None
    assert result.effect_receipt.continuation_state == "CONTINUING"
    assert result.effect_receipt.parent_receipt_continuity == result.intent_receipt.request_hash
    return "VALID"



def _verify_substrate_interface(root: Path):
    text = (root / "SUBSTRATE_INTERFACE.md").read_text()
    for needle in [
        SUBSTRATE_INTERFACE,
        GOVERNING_BASIS_VERSION,
        WRAPPER_BRANCH,
        SUBSTRATE_ROLE,
        "stable governing-basis exposure",
        "without flattening the governing substrate",
        "identical law",
        "identical state",
        "identical input",
    ]:
        assert needle in text, f"substrate interface missing: {needle}"
    return "VALID"

def _verify_bridge_contract(root: Path):
    text = (root / "BRIDGE_CONTRACT.md").read_text()
    for needle in [
        GOVERNING_BASIS_VERSION,
        EVALUATOR_VERSION,
        "identical law",
        "identical state",
        "identical input",
        WRAPPER_BRANCH,
        SUBSTRATE_ROLE,
    ]:
        assert needle in text, f"bridge contract missing: {needle}"
    return "VALID"




def _verify_refusal_preserves_manifold(root: Path):
    req = AccessRequest(**_load_json(root / "examples" / "refuse_case.json"))
    result = evaluate(req)
    assert result.outcome == "REFUSE"
    assert result.continuation_legitimacy == "PRESERVED_BY_REFUSAL"
    assert result.manifold_preservation_status == "PRESERVED"
    assert result.effect_receipt_status == "NOT_EMITTED"
    assert result.effect_receipt is None
    return "VALID"

def _verify_governing_basis(root: Path):
    text = (root / "GOVERNING_BASIS.md").read_text()
    for needle in [
        GOVERNING_BASIS_VERSION,
        WRAPPER_BRANCH,
        SUBSTRATE_ROLE,
        "stable governing-basis exposure",
        "may not re-author lower law",
    ]:
        assert needle in text, f"governing basis missing: {needle}"
    return "VALID"

def _verify_receipt_binding_schema_doc(root: Path):
    text = (root / "RECEIPT_BINDING_SCHEMA.md").read_text()
    for needle in [
        GOVERNING_BASIS_VERSION,
        EVALUATOR_VERSION,
        "continuation_state",
        "parent_receipt_continuity",
        "identical law",
        "identical state",
        "identical input",
        WRAPPER_BRANCH,
        SUBSTRATE_ROLE,
    ]:
        assert needle in text, f"receipt binding schema missing: {needle}"
    return "VALID"

def _verify_artifact_identity(root: Path):
    identity_files = [
        "README.md",
        "RELEASE_PROOF.md",
        "EVIDENCE_SURFACE.md",
        "OPERATIONS.md",
        "DEPLOYMENT.md",
        "GOVERNING_BASIS.md",
        "BRIDGE_CONTRACT.md",
        "RECEIPT_BINDING_SCHEMA.md",
        "STANDING_AND_CONTINUATION.md",
        "SUBSTRATE_INTERFACE.md",
        "OPERATIONAL_BRIDGE.md",
    ]
    for rel in identity_files:
        text = (root / rel).read_text()
        for needle in [PRODUCT, PRODUCT_VERSION, CORRIDOR, POLICY_VERSION, GOVERNING_BASIS_VERSION, EVALUATOR_VERSION, OPERATIONAL_BRIDGE, SUBSTRATE_INTERFACE]:
            assert needle in text, f"{rel}: missing {needle}"
    pyproject = (root / "pyproject.toml").read_text()
    assert PRODUCT_VERSION in pyproject
    assert CORRIDOR in pyproject
    return "VALID"

def main():
    root = Path(__file__).resolve().parents[1]
    for req in REQUIRED:
        assert (root / req).exists(), f"missing {req}"

    result = {
        "release_validation_status": "VALID",
        "required_files_status": "VALID",
        "artifact_identity_status": _verify_artifact_identity(root),
        "manifest_integrity_status": _verify_manifest(root),
        "expected_outcome_match": _verify_example_outcomes(root),
        "replay_determinism_status": _verify_replay(root),
        "effect_receipt_boundary_status": _verify_effect_receipt_boundary(root),
        "receipt_binding_schema_status": _verify_receipt_binding_schema(root),
        "refusal_preservation_status": _verify_refusal_preserves_manifold(root),
        "standing_and_continuation_status": _verify_standing_and_continuation(root),
        "governing_basis_status": _verify_governing_basis(root),
        "bridge_contract_status": _verify_bridge_contract(root),
        "substrate_interface_status": _verify_substrate_interface(root),
        "operational_bridge_status": _verify_operational_bridge(root),
        "receipt_binding_schema_doc_status": _verify_receipt_binding_schema_doc(root),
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
        "evidence_manifest_artifacts": sorted(_load_json(root / "EVIDENCE_MANIFEST.json")["artifacts"].keys()),
    }
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
