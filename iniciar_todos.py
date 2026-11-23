"""Inicia os 4 serviços de uma vez (alternativa ao botão do VS Code).
Uso: py iniciar_todos.py   (Ctrl+C encerra todos)"""
import subprocess
import sys

SERVICOS = ["servico_tutores", "servico_pets", "servico_veterinarios", "servico_consultas"]
procs = [subprocess.Popen([sys.executable, "app.py"], cwd=s) for s in SERVICOS]
try:
    for p in procs:
        p.wait()
except KeyboardInterrupt:
    for p in procs:
        p.terminate()
