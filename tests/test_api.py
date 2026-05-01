def test_app_title_is_canonical():
    from veritas_aegis_cyber.api import app
    assert app.title == "Elyria Systems — National Cyber Boundary System — Critical Access Boundary v1.0.0"

def test_root_includes_governing_basis_and_wrapper_lane():
    from veritas_aegis_cyber.api import root
    data = root()
    assert data["governing_basis_version"] == "national-cyber-governing-basis-v1.0.0"
    assert data["wrapper_branch"] == "visible_ai_domain_wrapper"
    assert data["substrate_role"] == "derivative_of_governing_substrate"


def test_root_includes_substrate_interface():
    from veritas_aegis_cyber.api import root
    data = root()
    assert data["substrate_interface"] == "stable_governing_basis_exposure"


def test_root_includes_operational_bridge():
    from veritas_aegis_cyber.api import root
    data = root()
    assert data["operational_bridge"] == "lawful_replay_under_identical_law_state_input"


def test_refuse_surface_preserves_manifold():
    import json
    from pathlib import Path
    from veritas_aegis_cyber.models import AccessRequest
    from veritas_aegis_cyber.resolver import evaluate
    root = Path(__file__).resolve().parents[1]
    req = AccessRequest(**json.loads((root / "examples" / "refuse_case.json").read_text()))
    result = evaluate(req)
    assert result.continuation_legitimacy == "PRESERVED_BY_REFUSAL"
    assert result.manifold_preservation_status == "PRESERVED"
