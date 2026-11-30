from fastapi import APIRouter, Depends, HTTPException, Response
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioResponse
from app.core.auth import verify_password, hash_password, issue_token, current_user

router = APIRouter()

class Login(BaseModel):
    email: str = Field(max_length=255)
    password: str = Field(min_length=1, max_length=1024)

@router.post('/login')
def login(data: Login, response: Response, db: Session = Depends(get_db)):
    response.headers['Cache-Control'] = 'no-store'
    user = db.query(Usuario).filter(Usuario.email == data.email.strip().lower()).first()
    if not user or user.estado != 'ACTIVO' or not verify_password(data.password, user.password_hash):
        raise HTTPException(401, 'Correo o contraseña incorrectos')
    if not user.password_hash.startswith('pbkdf2_sha256$'):
        user.password_hash = hash_password(data.password)
        db.commit()
    return {'access_token': issue_token(user), 'token_type': 'bearer', 'usuario': UsuarioResponse.model_validate(user)}


@router.post('/renovar')
def renew_session(response: Response, user=Depends(current_user)):
    """Explicit extension; an expired, altered or blocked session cannot renew."""
    response.headers['Cache-Control'] = 'no-store'
    return {'access_token': issue_token(user), 'token_type': 'bearer', 'usuario': UsuarioResponse.model_validate(user)}
