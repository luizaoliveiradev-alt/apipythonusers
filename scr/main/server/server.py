from fastapi import FastAPI
from scr.main.routes.users_routers import users_routers

app = FastAPI()

app.include_router(users_routers)
