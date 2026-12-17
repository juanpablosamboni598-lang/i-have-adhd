#!/usr/bin/env python3
"""Servidor MCP (stdio) de la biblioteca visual Pixabay + Pexels. Envuelve stock.py.
Registrar:  claude mcp add -s user biblioteca-visual -- python3 /ruta/engine/stock/stock_mcp.py
Claves: PIXABAY_KEY (o PIXABAY_API_KEY) y PEXELS_API_KEY en el entorno del servidor.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stock
from mcp.server.mcpserver import MCPServer

app = MCPServer('biblioteca-visual', instructions=(
    'Busca y descarga fotos y videos con licencia libre (Pixabay, Pexels) y los organiza por escena en '
    'PROYECTOS/<proyecto>/ESCENA_xx/{FONDOS,IMAGENES,VIDEOS,OVERLAYS}, registrando autor, fuente y licencia. '
    'Flujo: dividir_guion -> buscar_recursos por escena (varias consultas, compara score, encaje y variedad) -> '
    'descargar_recurso -> resumen_proyecto.'))


def _wrap(fn, *a, **k):
    try:
        return fn(*a, **k)
    except stock.StockError as e:
        return {'error': str(e)}


@app.tool(description='Busca fotos o videos en Pixabay y/o Pexels. Devuelve resultados puntuados por resolución, '
                      'encaje vertical, duración y popularidad, con máximo 2 por autor. kind: photo|video|illustration|vector '
                      '(illustration/vector solo Pixabay). source: todas|pixabay|pexels. orientation: vertical|horizontal|all. '
                      'mood: "oscuro" favorece imágenes oscuras cuando la fuente da color medio.')
def buscar_recursos(query: str, kind: str = 'photo', source: str = 'todas', orientation: str = 'vertical',
                    n: int = 10, mood: str = '') -> dict:
    if kind in ('illustration', 'vector'):
        source = 'pixabay'
    return _wrap(stock.search, query, kind, source, orientation, max(1, min(n, 30)), mood or None)


@app.tool(description='Detalle de un recurso (resolución, duración, formatos disponibles, página original, autor, licencia). '
                      'ref = "fuente:tipo:id", p. ej. pixabay:video:12345')
def detalle_recurso(ref: str) -> dict:
    it = _wrap(stock.get_item, ref)
    if 'error' not in it:
        it['license'], it['license_url'] = stock.LIC[it['source']]
    return it


@app.tool(description='Descarga un recurso autorizado a PROYECTOS/<project>/ESCENA_xx/<category>/. category: '
                      'FONDOS|IMAGENES|VIDEOS|OVERLAYS (por defecto VIDEOS o IMAGENES). Evita duplicados, crea miniatura '
                      'y registra fuente, autor y licencia en FUENTES_Y_LICENCIAS.')
def descargar_recurso(ref: str, project: str, scene: int, category: str = '', note: str = '') -> dict:
    return _wrap(stock.download, ref, project, scene, category or None, note)


@app.tool(description='Divide un guion en escenas (por párrafos y frases) con duración aproximada de voz.')
def dividir_guion(script: str, max_words: int = 28) -> list:
    return stock.split_scenes(script, max_words)


@app.tool(description='Crea la estructura de carpetas de un proyecto con N escenas.')
def crear_proyecto(project: str, scenes: int) -> dict:
    pr = _wrap(stock.ensure_project, project, scenes)
    return pr if isinstance(pr, dict) else {'path': str(pr), 'scenes': scenes}


@app.tool(description='Resumen de lo descargado en un proyecto, por escena y categoría.')
def resumen_proyecto(project: str) -> dict:
    return _wrap(stock.project_summary, project)


if __name__ == '__main__':
    app.run()
