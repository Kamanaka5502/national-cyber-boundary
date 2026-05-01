
from veritas_aegis_cyber.api import root
from veritas_aegis_cyber import STANDING_MODEL, CONTINUATION_MODEL

def test_root_exposes_standing_and_continuation_models():
    data = root()
    assert data["standing_model"] == STANDING_MODEL
    assert data["continuation_model"] == CONTINUATION_MODEL
