from fastapi import APIRouter, HTTPException, status
from .. import database, seguridad

router = APIRouter(
    prefix="/api/auth",
    tags=["Autenticación"]
)

@router.post("/login")
def login(user_data: dict):
    # Buscamos al usuario en la base de datos de usuarios
    user = database.autenticarUsuario(user_data.get('username'))
    
    if not user or not seguridad.verify_password(user_data.get('password'), user['password']):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Usuario o contraseña incorrectos"
        )
    
    # Si es correcto, generamos el JWT
    token = seguridad.create_access_token({"sub": user['username']})
    return {"access_token": token, "token_type": "bearer"}