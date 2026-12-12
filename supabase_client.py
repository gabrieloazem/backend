import os
from dotenv import load_dotenv
from fastapi import Header
from supabase import Client, create_client

load_dotenv()

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_ANON_KEY = os.environ["SUPABASE_ANON_KEY"]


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
