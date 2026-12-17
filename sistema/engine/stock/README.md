# Biblioteca visual (Pixabay + Pexels)

MCP propio, solo API oficiales. Busca, puntúa (resolución, vertical, duración, popularidad, variedad de autores),
descarga por escena y registra autor/fuente/licencia.

Herramientas: buscar_recursos, detalle_recurso, descargar_recurso, dividir_guion, crear_proyecto, resumen_proyecto.

Carpetas: PROYECTOS/<proyecto>/ESCENA_xx/{FONDOS,IMAGENES,VIDEOS,OVERLAYS,_miniaturas} + FUENTES_Y_LICENCIAS/{fuentes.csv,indice.json,CREDITOS.md}

Claves (nunca en el repo): PIXABAY_KEY, PEXELS_API_KEY (variables de entorno o secreto de red).

## Claude Code (nube)
    claude mcp add -s user biblioteca-visual -- python3 /home/user/tiktok-marcas/engine/stock/stock_mcp.py

## Claude Desktop (tu computador)
Requisitos: Python 3.10+ y `pip install "mcp>=2"`. Copia esta carpeta y añade dentro de "mcpServers" en
claude_desktop_config.json (Mac: ~/Library/Application Support/Claude/, Windows: %APPDATA%\Claude\), sin borrar lo que haya:

    "biblioteca-visual": {
      "command": "python3",
      "args": ["/RUTA/stock/stock_mcp.py"],
      "env": {"PIXABAY_KEY": "TU_CLAVE", "PEXELS_API_KEY": "TU_CLAVE", "PROYECTOS_DIR": "/RUTA/PROYECTOS"}
    }
Reinicia Claude Desktop.

Límites: Pixabay 100 peticiones/60 s, fotos por API hasta 1280 px. Pexels 200/hora y 20.000/mes.
