import os
from dotenv import load_dotenv
from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from supabase import Client, create_client

load_dotenv()

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_ANON_KEY = os.environ["SUPABASE_ANON_KEY"]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "https://seu-front.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_supabase_client(authorization: str | None = Header(default=None)) -> Client:
    """
    Cria o client com a ANON_KEY.
    Se o frontend enviar um Bearer token (JWT do usuário logado),
    anexa o token na requisição para o PostgREST/RLS identificar auth.uid().
    """
    client = create_client(SUPABASE_URL, SUPABASE_ANON_KEY)
    if authorization and authorization.startswith("Bearer "):
        token = authorization.split(" ", 1)[1].strip()
        if token:
            client.postgrest.auth(token)
    return client


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/itens")
def listar_itens(authorization: str | None = Header(default=None)):
    try:
        supabase = get_supabase_client(authorization)
        response = supabase.table("itens").select("*").execute()
        return {"data": response.data}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))
