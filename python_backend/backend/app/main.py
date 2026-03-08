from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer
from . import database, schemas, seguridad

app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Middleware simple para validar el token en rutas protegidas
def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = seguridad.decode_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")
    return payload

@app.post("/api/auth/login")
def login(user_data: dict):
    user = database.autenticarUsuario(user_data['username'])
    if not user or not seguridad.verify_password(user_data['password'], user['password']):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    
    token = seguridad.create_access_token({"sub": user['username']})
    return {"access_token": token, "token_type": "bearer"}

@app.get("/api/clientes", response_model=list[schemas.ClienteSchema])
def read_clientes(current_user: dict = Depends(get_current_user)):
    return database.getClientes()

@app.post("/api/clientes", status_code=201)
def create_cliente(cliente: schemas.ClienteSchema, current_user: dict = Depends(get_current_user)):
    # Aquí iría la lógica de inserción en BD
    return {"message": "Cliente creado exitosamente"}