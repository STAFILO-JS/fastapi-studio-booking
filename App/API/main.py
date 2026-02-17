from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from App.API.Routes.resources import router as resources_router
from App.API.Routes.booking import router as bookings_router

app = FastAPI(title="Studio Booking API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev only
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(resources_router)
app.include_router(bookings_router)

@app.get("/health")
def health():
    return {"status": "ok"}
