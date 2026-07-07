from fastapi import FastAPI
from dotenv import load_dotenv
from supabase import create_client
import os

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")


supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/test-db")
def test_db():
    response = supabase.table("test").select("*").execute()
    return {"data": response.data}