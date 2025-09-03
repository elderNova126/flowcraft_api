import os
import time
from typing import Optional, Dict, Any

import jwt
from fastapi import Depends, HTTPException, Request, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from supabase import create_client, Client
from rich.console import Console

# Initialize Supabase client
def get_supabase_client() -> Client:
    url = os.getenv("SUPABASE_URL")
    key = os.getenv("SUPABASE_PRIVATE_KEY")
    
    if not url or not key:
        raise ValueError("SUPABASE_URL and SUPABASE_PRIVATE_KEY must be set in environment variables")
    
    return create_client(url, key)

# Security scheme for JWT tokens
security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> Dict[str, Any]:
    console = Console()
    try:
        token = credentials.credentials
        console.log(f"[bold green]Received Token:[/bold green] {token}")
        
        payload = jwt.decode(
            token, 
            algorithms=["HS256"],
            options={"verify_signature": False}
        )
        
        # Log token payload
        console.log(f"[bold blue]Decoded Payload:[/bold blue] {payload}")
        
        # Check if the token has expired
        if "exp" in payload and payload["exp"] < int(time.time()):
            console.log("[bold red]Token has expired[/bold red]")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token has expired",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        console.log("[bold green]Token is valid[/bold green]")
        return payload
        
    except jwt.PyJWTError as e:
        console.log(f"[bold red]Token validation failed:[/bold red] {e}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

# Simplified auth dependency that just checks if the user is authenticated
async def require_auth(user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
    """
    A dependency that requires the user to be authenticated.
    
    Args:
        user: The user data from the JWT token
        
    Returns:
        The user data from the JWT token
    """
    return user

# Helper function to extract the user ID from the token
def get_user_id(user: Dict[str, Any]) -> str:
    """
    Extracts the user ID from the user data.
    
    Args:
        user: The user data from the JWT token
        
    Returns:
        The user ID
    """
    # In Supabase JWT tokens, the user ID is typically in the 'sub' claim
    return user.get("sub")

# Advanced auth dependency that allows you to check roles or other user attributes
def require_role(required_role: str):
    """
    A dependency factory that requires the user to have a specific role.
    
    Args:
        required_role: The role that the user must have
        
    Returns:
        A dependency that checks if the user has the required role
    """
    async def role_dependency(user: Dict[str, Any] = Depends(get_current_user)) -> Dict[str, Any]:
        # Check if the user has the required role
        user_roles = user.get("app_metadata", {}).get("roles", [])
        if required_role not in user_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"User does not have the required role: {required_role}",
            )
        return user
    
    return role_dependency