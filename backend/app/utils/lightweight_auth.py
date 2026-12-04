"""
Simple authentication for HSE Lightweight.
No enterprise RBAC - just a basic dependency placeholder.
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Dict

security = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> Dict:
    """Simple auth - returns a default user if no token provided (lightweight mode)."""
    if credentials is None:
        # Lightweight mode: allow access without auth for single-user desktop app
        return {
            "user_email": "admin@hse.local",
            "user_name": "Administrator",
            "role_name": "Super Admin",
            "site_access": ["ALL"],
            "can_export": True,
            "can_edit": True,
            "is_active": True,
        }
    # If token provided, accept it (simplified for lightweight)
    return {
        "user_email": "user@hse.local",
        "user_name": "User",
        "role_name": "User",
        "site_access": ["ALL"],
        "can_export": True,
        "can_edit": True,
        "is_active": True,
    }


def require_permission(permission: str):
    """Decorator placeholder - always allows in lightweight mode."""
    async def dependency(current_user: Dict = Depends(get_current_user)):
        return current_user
    return Depends(dependency)
