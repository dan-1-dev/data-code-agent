from fastapi import FastAPI
from pydantic import BaseModel

class CodeAgent:
    def __init__(self):
        self.correct_code = "010203"  # Defina aqui o código correto

    def process(self, command: str) -> str:
        cmd = command.lower()
        if "qual o código" in cmd:
            return f"O código correto é {self.correct_code}."
        return "Desculpe, não entendi a pergunta."

app = FastAPI()
agent = CodeAgent()

class Command(BaseModel):
    command: str

@app.post("/process")
def process_command(cmd: Command):
    return {"response": agent.process(cmd.command)}
