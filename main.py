from fastapi import FastAPI

from pythonproject import BaseDespesa

app = FastAPI()


@app.get("/")
async def root():
    return{"Message": "Mensagem de teste"}
