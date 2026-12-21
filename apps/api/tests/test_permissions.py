from types import SimpleNamespace
import pytest
from fastapi import HTTPException
from app.core.permissions import require_general_supervisor, ensure_employee_cannot_mutate_official_data


def test_only_general_supervisor_can_approve():
    supervisor = SimpleNamespace(is_active=True, role="GENERAL_SUPERVISOR", is_supervisor=True)
    require_general_supervisor(supervisor)


def test_employee_cannot_mutate_official_data():
    employee = SimpleNamespace(is_active=True, role="EMPLOYEE", is_supervisor=False)
    with pytest.raises(HTTPException) as exc:
        ensure_employee_cannot_mutate_official_data(employee)
    assert exc.value.status_code == 403


def test_system_admin_does_not_get_business_approval_rights():
    admin = SimpleNamespace(is_active=True, role="SYSTEM_ADMIN", is_supervisor=False)
    with pytest.raises(HTTPException):
        require_general_supervisor(admin)
