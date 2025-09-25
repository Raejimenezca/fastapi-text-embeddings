from typing import Union
from fastapi import FastAPI
from controllers.text_embeddings_controller import router

app = FastAPI()

app.include_router(router)
