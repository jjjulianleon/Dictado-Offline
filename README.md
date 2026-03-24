# 🎙️ Offline Dictation for Fedora (Spanish)
Un sistema de dictado por voz 100% offline para Fedora Linux, optimizado para programadores. 

Este proyecto es una configuración personalizada de [nerd-dictation](https://github.com/ideasman42/nerd-dictation) que permite dictar puntuación compleja (como `;`, `{`, `}`) en español usando **Vosk**.

## ✨ Características
- **100% Privado:** No se envía audio a la nube. Todo se procesa localmente con Vosk.
- **Optimizado para Programar:** Puedes dictar símbolos como "punto y coma", "dos puntos", "abrir llaves", etc.
- **Wayland Ready:** Probado en Fedora con GNOME y soporte para `xdotool`.
- **Toggle Script:** Un solo script para encender/apagar el dictado con notificaciones visuales.

## 🚀 Instalación Rápida
1. Clonar este repo y `nerd-dictation`.
2. Descargar el modelo de español de [Vosk Models](https://alphacephei.com/vosk/models).
3. Configurar el atajo de teclado a `dictar_toggle.sh`.

## ⌨️ Comandos de Voz Incluidos
- "Punto" → `.`
- "Coma" → `,`
- "Punto y coma" → `;`
- "Abrir/Cerrar llaves" → `{ }`
- "Enter / Nueva línea" → `\n`

## 👨‍💻 Autor
Hecho por jjulianleon (Estudiante de Ciencias de la Computación).
*Basado en el motor de nerd-dictation.*
