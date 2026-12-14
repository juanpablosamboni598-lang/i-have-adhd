#!/bin/bash
# Comprime la salida de comandos Bash con rtk. Si rtk no está, no hace nada.
command -v rtk >/dev/null 2>&1 || exit 0
exec rtk hook claude
