
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def test_validate_release_reports_identity_status_valid():
    proc = subprocess.run(
        [sys.executable, "-m", "veritas_aegis_cyber.validate_release"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    payload = json.loads(proc.stdout)
    assert payload["artifact_identity_status"] == "VALID"


def test_manifest_includes_pyproject_hash():
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "EVIDENCE_MANIFEST.json").read_text())
    assert "pyproject.toml" in manifest["artifacts"]

def test_manifest_includes_governing_basis_and_bridge_contract():
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "EVIDENCE_MANIFEST.json").read_text())
    assert "GOVERNING_BASIS.md" in manifest["artifacts"]
    assert "BRIDGE_CONTRACT.md" in manifest["artifacts"]


def test_manifest_includes_substrate_interface():
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "EVIDENCE_MANIFEST.json").read_text())
    assert manifest["substrate_interface"] == "stable_governing_basis_exposure"
    assert "SUBSTRATE_INTERFACE.md" in manifest["artifacts"]


def test_manifest_includes_operational_bridge():
    import json
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    manifest = json.loads((root / "EVIDENCE_MANIFEST.json").read_text())
    assert manifest["operational_bridge"] == "lawful_replay_under_identical_law_state_input"
    assert "OPERATIONAL_BRIDGE.md" in manifest["artifacts"]
