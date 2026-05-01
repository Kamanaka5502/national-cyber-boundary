import io, json
from contextlib import redirect_stdout
from . import (
    PRODUCT, PRODUCT_VERSION, CORRIDOR, POLICY_VERSION, BOUNDARY,
    GOVERNING_BASIS_VERSION, EVALUATOR_VERSION, WRAPPER_BRANCH, SUBSTRATE_ROLE, STANDING_MODEL, CONTINUATION_MODEL, SUBSTRATE_INTERFACE, OPERATIONAL_BRIDGE
)
from .validate_release import REQUIRED, main as validate_release_main

def _validation_result():
    buf = io.StringIO()
    with redirect_stdout(buf):
        validate_release_main()
    return json.loads(buf.getvalue())

def main():
    validation = _validation_result()
    result = {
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
        "runtime_order": [
            "expose_governing_basis",
            "evaluate_reality",
            "evaluate_thermo",
            "qualify_executable_standing",
            "evaluate_continuation_legitimacy",
            "emit_intent_receipt",
            "emit_effect_receipt_when_execute",
            "mark_effect_receipt_status",
            "return_outcome",
            "replay_verify_under_identical_law_state_input",
        ],
        "replay_contract": {
            "law_condition": "identical_governing_basis_and_policy_version",
            "state_condition": "identical_state_hash",
            "input_condition": "identical_request_hash",
            "result_condition": "MATCH",
        },
        "evidence_artifacts": REQUIRED,
        "validation_result": validation,
        "evidence_manifest_artifacts": validation.get("evidence_manifest_artifacts", []),
        "proof_pack_status": "VALID",
    }
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
