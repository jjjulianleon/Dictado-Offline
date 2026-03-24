#!/bin/bash
# Script de Toggle para Dictado Offline (nerd-dictation)
# Versión FINAL: Con comandos de puntuación (punto, coma, etc.)

PYTHON_BIN="/home/jjulianleon/miniconda3/bin/python3"
DIR="/home/jjulianleon/Coding/nerd-dictation"
cd "$DIR"

# Detectar si ya está corriendo
if pgrep -f "nerd-dictation begin" > /dev/null; then
    $PYTHON_BIN ./nerd-dictation end
    notify-send "Dictado" "Micrófono APAGADO" -i microphone-sensitivity-low-symbolic
else
    # Iniciamos con --config config.py para activar tus comandos de voz
    $PYTHON_BIN ./nerd-dictation begin --vosk-model-dir model --input PAREC --simulate-input-tool XDOTOOL --config config.py > dictado.log 2>&1 &
    
    sleep 2
    if pgrep -f "nerd-dictation begin" > /dev/null; then
        notify-send "Dictado" "Escuchando... (Español)" -i microphone-sensitivity-high-symbolic
    else
        notify-send "Dictado" "ERROR. Revisa dictado.log" -i dialog-error
    fi
fi
