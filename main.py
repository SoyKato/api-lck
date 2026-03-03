from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import subprocess

app = FastAPI()

ALLOWED_COMMANDS = {
    "uptime": [],
    "whoami": [],
    "date": []
}

class CommandRequest(BaseModel):
    command: str
    params: List[str] = []

@app.post("/system/execute")
def execute_command(request: CommandRequest):

    if request.command not in ALLOWED_COMMANDS:
        raise HTTPException(status_code=403, detail="Comando no permitido")

    if request.params:
        raise HTTPException(status_code=403, detail="Parámetros no permitidos")

    try:
        result = subprocess.run(
            [request.command],
            capture_output=True,
            text=True,
            check=True,
            timeout=5
        )

        return {
            "output": result.stdout.strip(),
            "error": result.stderr.strip()
        }

    except subprocess.CalledProcessError as e:
        raise HTTPException(status_code=500, detail=str(e))
