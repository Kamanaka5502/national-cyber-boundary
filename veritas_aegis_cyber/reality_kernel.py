from .models import AccessRequest

def evaluate_reality(req: AccessRequest):
    reasons = []
    fix = []
    # REFUSE
    if not req.actor.authority_valid:
        reasons.append("AUTHORITY_INVALID")
    if not req.actor.scope_valid:
        reasons.append("SCOPE_INVALID")
    if not req.infra_state.policy_compliant:
        reasons.append("POLICY_NONCOMPLIANT")
    if req.infra_state.contradictory_condition:
        reasons.append("CONTRADICTORY_CONDITION")
    if not req.infra_state.target_eligible:
        reasons.append("TARGET_INELIGIBLE")
    if reasons:
        return "REFUSE", reasons, fix

    # REDIRECT
    if not req.actor.approval_present:
        fix.append("Obtain required approval")
        reasons.append("APPROVAL_MISSING")
    if not req.actor.credential_fresh:
        fix.append("Refresh credential")
        reasons.append("CREDENTIAL_STALE")
    if not req.infra_state.sequencing_correct:
        fix.append("Correct execution sequencing")
        reasons.append("SEQUENCING_INCORRECT")
    if fix:
        return "REDIRECT", reasons, fix

    return "VALID", reasons, fix
