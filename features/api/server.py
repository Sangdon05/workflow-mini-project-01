from fastapi import FastAPI

from .contacts.router import router as contact_router

app = FastAPI(title="주소록 관리")

app.include_router(contact_router)
