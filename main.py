from fastapi import FastAPI
from pydantic import BaseModel
import asyncio, subprocess

app = FastAPI()

class Command(BaseModel):
    command: str

# whitelist commands by name
ALLOWED = {
    "status": "echo Backend status: OK",
    "npc_memory_count": "dir npc_memory",  # Windows example
    "restart_backend": "echo Restarting backend... && timeout /t 2 && echo Done"
}

@app.post("/run")
async def run_command(cmd: Command):
    if cmd.command not in ALLOWED:
        return {"stdout": "", "stderr": "Command not allowed."}

    proc = await asyncio.create_subprocess_shell(
        ALLOWED[cmd.command],
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )
    out, err = await proc.communicate()
    return {"stdout": out.decode().strip(), "stderr": err.decode().strip()}