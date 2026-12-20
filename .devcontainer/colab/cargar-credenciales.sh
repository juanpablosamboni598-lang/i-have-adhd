# Se carga en cada terminal (desde ~/.bashrc). No guarda nada en disco:
# copia el secreto cifrado COLAB_ADC_JSON de Codespaces a memoria (/dev/shm), legible solo por tu usuario.
export PATH="$HOME/.local/bin:$PATH"
_colab_f="/dev/shm/colab-adc-$(id -u).json"
if [ -n "${COLAB_ADC_JSON:-}" ]; then
  (umask 077; printf '%s' "$COLAB_ADC_JSON" > "$_colab_f")
fi
unset COLAB_ADC_JSON
if [ -s "$_colab_f" ]; then
  export GOOGLE_APPLICATION_CREDENTIALS="$_colab_f"
fi
# El CLI de Colab guarda tokens de sesión (cortos) e historial en ~/.config/colab-cli: se manda a memoria.
_colab_m="/dev/shm/colab-cli-$(id -u)"
(umask 077; mkdir -p "$_colab_m"); mkdir -p "$HOME/.config"
if [ ! -L "$HOME/.config/colab-cli" ]; then
  rm -rf "${HOME:?}/.config/colab-cli"; ln -s "$_colab_m" "${HOME:?}/.config/colab-cli"
fi
unset _colab_f _colab_m
