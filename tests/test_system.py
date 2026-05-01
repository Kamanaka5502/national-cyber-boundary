from veritas_aegis_cyber.models import AccessRequest, Actor, ProposedAction, InfraState, Thermo
from veritas_aegis_cyber.resolver import evaluate
from veritas_aegis_cyber.api import root, healthz, readyz
from veritas_aegis_cyber.validate_release import main as validate_main

def mk(**kwargs):
    actor = Actor(id="u1", role="admin", authority_valid=True, scope_valid=True, approval_present=True, credential_fresh=True)
    action = ProposedAction(target="prod-control-plane")
    infra = InfraState(policy_compliant=True, target_eligible=True, contradictory_condition=False, sequencing_correct=True, dependency_degraded=False)
    thermo = Thermo(blast_radius=0.2, downstream_instability=0.2, recovery_difficulty=0.2, carryable=True)
    payload = dict(request_id="req-1", actor=actor, proposed_action=action, infra_state=infra, thermo=thermo)
    payload.update(kwargs)
    return AccessRequest(**payload)

def test_execute():
    r = evaluate(mk())
    assert r.outcome == "EXECUTE"
    assert r.effect_receipt_status == "EMITTED"
    assert r.effect_receipt is not None

def test_redirect():
    actor = Actor(id="u1", role="admin", authority_valid=True, scope_valid=True, approval_present=False, credential_fresh=True)
    r = evaluate(mk(actor=actor))
    assert r.outcome == "REDIRECT"
    assert "APPROVAL_MISSING" in r.reason_codes

def test_escalate():
    thermo = Thermo(blast_radius=0.8, downstream_instability=0.2, recovery_difficulty=0.2, carryable=True)
    r = evaluate(mk(thermo=thermo))
    assert r.outcome == "ESCALATE"
    assert r.effect_receipt_status == "NOT_EMITTED"

def test_refuse():
    actor = Actor(id="u1", role="admin", authority_valid=False, scope_valid=True, approval_present=True, credential_fresh=True)
    r = evaluate(mk(actor=actor))
    assert r.outcome == "REFUSE"
    assert "AUTHORITY_INVALID" in r.reason_codes

def test_root_identity():
    data = root()
    assert data["policy_version"] == "critical-access-boundary-v1.0.0"

def test_health_ready():
    assert healthz()["service_status"] == "VALID"
    assert readyz()["readiness_status"] == "VALID"

def test_validate_release_runs():
    validate_main()


from veritas_aegis_cyber.validate_release import _load_json, _sha256
from pathlib import Path

def test_manifest_present_and_valid():
    root = Path(__file__).resolve().parents[1]
    manifest = _load_json(root / "EVIDENCE_MANIFEST.json")
    assert manifest["policy_version"] == "critical-access-boundary-v1.0.0"
    for rel, expected_hash in manifest["artifacts"].items():
        assert _sha256(root / rel) == expected_hash

def test_proof_pack_runs():
    import json, subprocess, sys
    proc = subprocess.run([sys.executable, "-m", "veritas_aegis_cyber.proof_pack"], capture_output=True, text=True, check=True)
    data = json.loads(proc.stdout)
    assert data["proof_pack_status"] == "VALID"
    assert "EVIDENCE_MANIFEST.json" in data["evidence_artifacts"]


def test_validate_release_checks_effect_receipt_boundary():
    import json, subprocess, sys
    proc = subprocess.run([sys.executable, "-m", "veritas_aegis_cyber.validate_release"], capture_output=True, text=True, check=True)
    data = json.loads(proc.stdout)
    assert data["effect_receipt_boundary_status"] == "VALID"

def test_proof_pack_embeds_validation_result():
    import json, subprocess, sys
    proc = subprocess.run([sys.executable, "-m", "veritas_aegis_cyber.proof_pack"], capture_output=True, text=True, check=True)
    data = json.loads(proc.stdout)
    assert data["validation_result"]["release_validation_status"] == "VALID"
    assert data["validation_result"]["effect_receipt_boundary_status"] == "VALID"


def test_receipt_binding_schema_in_manifest():
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "EVIDENCE_MANIFEST.json").read_text())
    assert "RECEIPT_BINDING_SCHEMA.md" in manifest["artifacts"]
