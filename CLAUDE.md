**Lee HANDOFF.md antes de todo.**

# Reglas de ahorro de tokens (las 3 sesiones)
1. Responde corto: resultado + lo mínimo. Sin narrar el proceso ni resúmenes largos al final.
2. Haz solo lo pedido. Nada de extras, refactors ni archivos "por si acaso".
3. No explores carpetas sin razón: usa Grep/Glob con patrón concreto antes de abrir archivos.
4. Lee solo el rango necesario (offset/limit). No releas un archivo que ya leíste o editaste.
5. No repitas comandos ni búsquedas ya hechas; reutiliza el resultado anterior.
6. Junta comandos independientes en una sola llamada; filtra salidas largas (head, tail, grep).
7. La salida de Bash pasa por `rtk` (hook): tómala como completa; `rtk bypass <cmd>` solo si sale vacía o rota.
8. Subagentes (.claude/agents/) solo para tareas grandes o en paralelo; para lo pequeño, hazlo tú.
9. Tareas simples: sugiere `/model sonnet` o `haiku` y `/effort low`. Cambio de tema: `/clear`. Contexto lleno: `/compact`.
10. Video: `vk` (ver/oír), `scripts/av/render_shorts.sh` (export), `scripts/av/upscale.py`, sonidos en `assets/sfx/`.
11. Nunca gastes créditos (ElevenLabs, fal, vidIQ, NexLev) sin decir el precio y tener un sí.
12. Medir gasto: `npx -y ccusage@latest session` y `rtk gain`.
13. Canales (todo en `videos-geopolitica/`): Shorts → `referencias/shorts.md`; jxseng → `referencias/jxseng.md`; Sin resolver → `referencias/sin-resolver.md`.
14. En esta rama no se usan plantillas viejas: el estilo lo define `videos-geopolitica/analisis/guia_estilo.md` y las reglas están al inicio de `videos-geopolitica/CLAUDE.md`.
15. Shorts de Roblox o Minecraft: usa las skills `roblox-video` y `minecraft-video`.
