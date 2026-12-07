"""---AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO--"""
import json
from pathlib import Path

ruta = Path("config_practica.json")
ruta.write_text('{"curso": }', encoding="utf-8")
texto = ruta.read_text(encoding="utf-8")

try:
    config = json.loads(texto)
except json.JSONDecodeError:
    print("JSON inválido")
else:
    print(config["curso"])