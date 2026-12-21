from datetime import datetime, timezone
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.dependencies import get_current_user
from app.core.permissions import require_general_supervisor, require_employee_or_supervisor
from app.db.session import get_db
from app.models.governance import ApprovalDecision, AuditEvent, CorrectionRequest
from app.models.identity import User
from app.schemas.corrections import CorrectionCreate, CorrectionPublic, CorrectionReview

router = APIRouter(prefix="/corrections", tags=["correction requests"])


@router.post("", response_model=CorrectionPublic, status_code=status.HTTP_201_CREATED)
def create_correction(payload: CorrectionCreate, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    require_employee_or_supervisor(user)
    request = CorrectionRequest(
        tenant_id=user.tenant_id,
        requester_user_id=user.id,
        entity_type=payload.entity_type,
        entity_id=payload.entity_id,
        field_name=payload.field_name,
        original_value=payload.original_value,
        proposed_value=payload.proposed_value,
        reason=payload.reason,
    )
    db.add(request)
    db.commit()
    db.refresh(request)
    return request


@router.get("", response_model=list[CorrectionPublic])
def list_corrections(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    require_general_supervisor(user)
    return db.query(CorrectionRequest).filter(CorrectionRequest.tenant_id == user.tenant_id).order_by(CorrectionRequest.created_at.desc()).all()


@router.post("/{request_id}/review", response_model=CorrectionPublic)
def review_correction(request_id: UUID, payload: CorrectionReview, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    require_general_supervisor(user)
    request = db.query(CorrectionRequest).filter(
        CorrectionRequest.id == request_id,
        CorrectionRequest.tenant_id == user.tenant_id,
    ).with_for_update().first()
    if not request:
        raise HTTPException(status_code=404, detail="Correction request not found")
    if request.status != "PENDING":
        raise HTTPException(status_code=409, detail="Correction request has already been reviewed")

    request.status = payload.decision
    request.reviewed_by_user_id = user.id
    request.reviewed_at = datetime.now(timezone.utc)
    db.add(ApprovalDecision(
        tenant_id=user.tenant_id,
        approver_user_id=user.id,
        subject_type="CORRECTION_REQUEST",
        subject_id=str(request.id),
        decision=payload.decision,
        comments=payload.comments,
    ))
    db.add(AuditEvent(
        tenant_id=user.tenant_id,
        actor_user_id=user.id,
        action=f"CORRECTION_{payload.decision}",
        entity_type="CORRECTION_REQUEST",
        entity_id=str(request.id),
        reason=payload.comments,
        before_data={"status": "PENDING"},
        after_data={"status": payload.decision},
    ))
    db.commit()
    db.refresh(request)
    return request
