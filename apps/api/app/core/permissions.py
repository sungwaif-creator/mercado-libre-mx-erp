from fastapi import HTTPException, status

GENERAL_SUPERVISOR = "GENERAL_SUPERVISOR"
EMPLOYEE = "EMPLOYEE"
SYSTEM_ADMIN = "SYSTEM_ADMIN"

def require_general_supervisor(user) -> None:
    if not user or not getattr(user, "is_active", False) or getattr(user, "role", None) != GENERAL_SUPERVISOR or not getattr(user, "is_supervisor", False):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="General Supervisor approval required")

def require_employee_or_supervisor(user) -> None:
    if not user or not getattr(user, "is_active", False) or getattr(user, "role", None) not in {EMPLOYEE, GENERAL_SUPERVISOR}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Operational user access required")

def ensure_employee_cannot_mutate_official_data(user) -> None:
    require_general_supervisor(user)
