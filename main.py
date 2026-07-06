# Imports
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
import uuid
import time

# FastAPI
app = FastAPI()

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://dash-fa07hg.example.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request Middleware
class RequestMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start = time.time()
        response = await call_next(request)
        process_time = time.time() - start
        response.headers["X-Request-ID"] = str(uuid.uuid4())
        response.headers["X-Process-Time"] = str(process_time)
        return response
    
app.add_middleware(RequestMiddleware)

# Endpoint
@app.get("/stats")
def stats(values: str = Query(...)):
    numbers = [int(x) for x in values.split(",")]
    count = len(numbers)
    total = sum(numbers)
    minimum = min(numbers)
    maximum = max(numbers)
    mean = total / count
    return {
    "email": "22f3001283@ds.study.iitm.ac.in",
    "count": count,
    "sum": total,
    "min": minimum,
    "max": maximum,
    "mean": mean
    }

