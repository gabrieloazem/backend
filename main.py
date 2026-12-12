import os
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import jwt
from supabase import create_client, Client

load_dotenv()

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_SERVICE_KEY = os.environ["SUPABASE_SERVICE_KEY"]
SUPABASE_JWT_SECRET = os.environ["SUPABASE_JWT_SECRET"]

supabase: Client = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)

app = FastAPI()

# Restrinja ao domínio real do seu frontend em produção
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://seu-front.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_current_user(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token ausente ou inválido")
    token = authorization.split(" ", 1)[1]
    try:
        payload = jwt.decode(
            token,
            SUPABASE_JWT_SECRET,
            algorithms=["HS256"],
            audience="authenticated",
        )
        return payload
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Token expirado ou inválido")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/itens")
def listar_itens(user=Depends(get_current_user)):
    user_id = user["sub"]
    response = supabase.table("itens").select("*").eq("user_id", user_id).execute()
    return {"data": response.data}
