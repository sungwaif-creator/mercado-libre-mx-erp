"""Create the first tenant, company and General Supervisor from environment variables.
Run once in a trusted environment; never commit the actual credentials.
"""
import os
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.identity import Tenant, Company, User
from app.core.security import hash_password


def main():
    slug = os.environ["INITIAL_TENANT_SLUG"]
    tenant_name = os.environ["INITIAL_TENANT_NAME"]
    company_name = os.environ["INITIAL_COMPANY_NAME"]
    email = os.environ["INITIAL_SUPERVISOR_EMAIL"].lower()
    full_name = os.environ["INITIAL_SUPERVISOR_NAME"]
    password = os.environ["INITIAL_SUPERVISOR_PASSWORD"]
    if len(password) < 14:
        raise SystemExit("Initial supervisor password must contain at least 14 characters.")

    db: Session = SessionLocal()
    try:
        if db.query(Tenant).filter_by(slug=slug).first():
            raise SystemExit("Tenant slug already exists; refusing to create a duplicate bootstrap.")
        tenant = Tenant(name=tenant_name, slug=slug)
        db.add(tenant)
        db.flush()
        company = Company(tenant_id=tenant.id, legal_name=company_name)
        db.add(company)
        db.flush()
        user = User(tenant_id=tenant.id, company_id=company.id, email=email, full_name=full_name,
                    password_hash=hash_password(password), role="GENERAL_SUPERVISOR",
                    is_supervisor=True, is_active=True)
        db.add(user)
        db.commit()
        print(f"Created initial supervisor {email} for tenant {slug}. Store credentials securely.")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()
