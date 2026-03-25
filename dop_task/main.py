from fastapi import FastAPI

from api.router import common_router
from core.handlers import register_exception_handlers
from core.database import Base, engine

app = FastAPI()
app.include_router(common_router)
register_exception_handlers(app)


@app.on_event("startup")
async def on_startup() -> None:
	async with engine.begin() as conn:
		await conn.run_sync(Base.metadata.create_all)