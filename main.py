from fastapi import FastAPI
from database import Base,engine
from routers.book_controller import router

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Library Management API" )

app.include_router(router)