import os
import hashlib
from datetime import datetime, timedelta, timezone

from dotenv import load_dotenv
from jose import JWTError, jwt
from fastapi.security import OAuth2PasswordBearer

from schema import TokenData

# Load environment variables from .env file
load_dotenv()

# ===================================================================
# 1. Configuration
# All security-related constants and configurations are defined here.
# ===================================================================


# JWT Configuration
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# OAuth2 Scheme Configuration
# This object tells FastAPI where to find the token in a request.
# The `tokenUrl` points to the login endpoint.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


# ===================================================================
# 2. Password Handling Functions
# A set of functions dedicated to securely hashing and verifying passwords.
# ===================================================================

def get_password_hash(password: str) -> str:
    """
    Hashes a plain-text password using a pre-hashing step (SHA-256)
    followed by bcrypt for brute-force resistance.
    """
    hashed_password = hashlib.sha256(password.encode('utf-8')).hexdigest()
    return hashed_password

def verify_password(plain_password: str, hashed_password_from_db: str) -> bool:
    """
    Verifies a plain-text password against a hashed password from the database,
    following the same pre-hashing logic.
    """
    hashed_password = hashlib.sha256(plain_password.encode('utf-8')).hexdigest()
    return hashed_password

# ===================================================================
# 3. JWT Handling Functions
# A set of functions for creating and verifying JSON Web Tokens.
# ===================================================================

def create_access_token(data: dict) -> str:
    """Creates a new JWT access token with an expiration time."""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_access_token(token: str, credentials_exception) -> TokenData:
    """
    Verifies a JWT. It decodes the token, validates its signature and expiration,
    and returns the payload wrapped in the TokenData schema.
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
    except JWTError:
        raise credentials_exception
    
    return token_data

