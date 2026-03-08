from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from .. import database, schemas, seguridad
from fastapi.security import OAuth2PasswordBearer

# Definimos el esquema de seguridad para estas rutas
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

router = APIRouter(
    prefix="/api/clientes",
    tags=["Clientes"]
)

# Dependencia para proteger las rutas
def verificarAcceso(token: str = Depends(oauth2_scheme)):
    payload = seguridad.decode_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Token inválido o expirado"
        )
    return payload

@router.get("/", response_model=List[schemas.ClienteSchema])
def obtenerTodos(current_user: dict = Depends(verificarAcceso)):
    return database.getClientes()

@router.post("/", status_code=status.HTTP_201_CREATED)
def crearNuevo(cliente: schemas.ClienteSchema, current_user: dict = Depends(verificarAcceso)):
    return {"message": "Cliente registrado correctamente", "data": cliente}