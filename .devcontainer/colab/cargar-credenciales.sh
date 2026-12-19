# Se carga en cada terminal (desde ~/.bashrc). No guarda nada en disco:
# copia el secreto cifrado COLAB_ADC_JSON de Codespaces a memoria (/dev/shm), legible solo por tu usuario.
export PATH="$HOME/.local/bin:$PATH"
_colab_f="/dev/shm/colab-adc-$(id -u).json"
if [ -n "${COLAB_ADC_JSON:-}" ] && [ ! -s "$_colab_f" ]; then
  (umask 077; printf '%s' "$COLAB_ADC_JSON" > "$_colab_f")
fi
unset COLAB_ADC_JSON
if [ -s "$_colab_f" ]; then
  export GOOGLE_APPLICATION_CREDENTIALS="$_colab_f"
fi
unset _colab_f
