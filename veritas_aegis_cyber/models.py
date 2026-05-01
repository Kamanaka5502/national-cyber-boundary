from typing import Literal, Optional, List
from pydantic import BaseModel, Field

Outcome = Literal["EXECUTE", "REDIRECT", "ESCALATE", "REFUSE"]
StandingStatus = Literal["QUALIFIED", "INVALID"]
ContinuationLegitimacy = Literal["LAWFUL_CONTINUATION", "PRESERVED_BY_REFUSAL"]
ManifoldPreservationStatus = Literal["PRESERVED", "ACTIVE_CONTINUATION"]

class Actor(BaseModel):
    id: str
    role: str
    authority_valid: bool
    scope_valid: bool = True
    approval_present: bool = True
    credential_fresh: bool = True

class ProposedAction(BaseModel):
    type: str = "elevate_access"
    target: str
    environment: str = "production"

class InfraState(BaseModel):
    policy_compliant: bool = True
    target_eligible: bool = True
    contradictory_condition: bool = False
    sequencing_correct: bool = True
    dependency_degraded: bool = False

class Thermo(BaseModel):
    blast_radius: float = Field(ge=0, le=1)
    downstream_instability: float = Field(ge=0, le=1)
    recovery_difficulty: float = Field(ge=0, le=1)
    carryable: bool = True

class AccessRequest(BaseModel):
    request_id: str
    corridor: str = "critical_access_boundary"
    actor: Actor
    proposed_action: ProposedAction
    infra_state: InfraState
    thermo: Thermo

class Receipt(BaseModel):
    receipt_type: Literal["INTENT", "EFFECT"]
    state_hash: str
    request_hash: str
    policy_version: str
    governing_basis_version: str
    evaluator_version: str
    continuation_state: Literal["ROOT", "CONTINUING"]
    parent_receipt_continuity: Optional[str] = None
    boundary: str
    replay_status: Literal["MATCH", "MISMATCH"]

class DecisionResult(BaseModel):
    product: str
    product_version: str
    corridor: str
    policy_version: str
    governing_basis_version: str
    evaluator_version: str
    wrapper_branch: str
    substrate_role: str
    standing_model: str
    standing_status: StandingStatus
    continuation_model: str
    continuation_legitimacy: ContinuationLegitimacy
    manifold_preservation_status: ManifoldPreservationStatus
    operational_bridge: str
    substrate_interface: str
    boundary: str
    outcome: Outcome
    reason_codes: List[str]
    summary: str
    fix_path: List[str]
    intent_receipt: Receipt
    effect_receipt_status: Literal["EMITTED", "NOT_EMITTED"]
    effect_receipt: Optional[Receipt] = None

class ReplayVerificationRequest(BaseModel):
    request: AccessRequest
    receipt: Receipt

class ReplayVerificationResult(BaseModel):
    product: str
    product_version: str
    corridor: str
    policy_version: str
    governing_basis_version: str
    evaluator_version: str
    wrapper_branch: str
    substrate_role: str
    standing_model: str
    standing_status: StandingStatus
    continuation_model: str
    continuation_legitimacy: ContinuationLegitimacy
    manifold_preservation_status: ManifoldPreservationStatus
    operational_bridge: str
    substrate_interface: str
    boundary: str
    receipt_verification: Literal["VALID", "INVALID"]
    replay_status: Literal["MATCH", "MISMATCH"]
