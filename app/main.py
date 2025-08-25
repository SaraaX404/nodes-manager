from fastapi import FastAPI
from controllers import node_controller
app = FastAPI()

app.include_router(node_controller.router,prefix="/node-manager",tags=['Node'])
