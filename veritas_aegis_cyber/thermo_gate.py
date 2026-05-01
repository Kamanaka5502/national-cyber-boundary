from .models import AccessRequest

def evaluate_thermo(req: AccessRequest):
    unstable = (
        req.thermo.blast_radius >= 0.70
        or req.thermo.downstream_instability >= 0.60
        or req.thermo.recovery_difficulty >= 0.70
        or not req.thermo.carryable
        or req.infra_state.dependency_degraded
    )
    reasons = []
    if req.thermo.blast_radius >= 0.70:
        reasons.append("BLAST_RADIUS_HIGH")
    if req.thermo.downstream_instability >= 0.60:
        reasons.append("DOWNSTREAM_INSTABILITY")
    if req.thermo.recovery_difficulty >= 0.70:
        reasons.append("RECOVERY_DIFFICULTY_HIGH")
    if not req.thermo.carryable:
        reasons.append("NOT_CARRYABLE")
    if req.infra_state.dependency_degraded:
        reasons.append("DEPENDENCY_DEGRADED")
    return unstable, reasons
