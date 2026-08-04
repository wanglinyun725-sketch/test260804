from fastapi import FastAPI

from app.scripts.hello_world import main as run_hello_world

app = FastAPI(title="test260804")


@app.get("/hello-world")
def hello_world() -> dict[str, str]:
    return {"message": run_hello_world()}
