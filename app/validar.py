"""
Valida la estructura del workflow de n8n antes de importarlo: `python validar.py`.

n8n se ejecuta en su propia app (no en Python), así que el "self-check" apropiado para
este artefacto de configuración es comprobar que el JSON está bien formado y tiene la
forma que n8n espera (nodos + conexiones), no ejecutar lógica.
"""
import json
import os

RUTA = os.path.join(os.path.dirname(__file__), "workflow_clasificar.json")

with open(RUTA, encoding="utf-8") as f:
    wf = json.load(f)

tipos = {n["type"] for n in wf["nodes"]}
nombres = {n["name"] for n in wf["nodes"]}

assert len(wf["nodes"]) >= 3, "se esperaban al menos 3 nodos"
assert "n8n-nodes-base.webhook" in tipos, "falta el nodo Webhook (trigger)"
assert "n8n-nodes-base.code" in tipos, "falta el nodo Code (la lógica)"
assert "n8n-nodes-base.respondToWebhook" in tipos, "falta el nodo de respuesta"

# Cada conexión debe apuntar a un nodo que exista.
for origen, salidas in wf["connections"].items():
    assert origen in nombres, f"conexión desde nodo inexistente: {origen}"
    for rama in salidas["main"]:
        for destino in rama:
            assert destino["node"] in nombres, f"conexión hacia nodo inexistente: {destino['node']}"

print(f"OK - workflow valido: {len(wf['nodes'])} nodos ({', '.join(sorted(nombres))}), conexiones correctas.")
