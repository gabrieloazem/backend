from fastapi import APIRouter, Depends, HTTPException
from supabase import Client
from supabase_client import get_supabase_client

router = APIRouter()

@router.get("/katalog")
def listar_katalog(supabase: Client = Depends(get_supabase_client)):
    try:
        response = supabase.table("katalog").select("*").execute()
        return {"data": response.data}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))
