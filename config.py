import re

# Diccionario de reemplazos (Comandos de voz)
# Puedes añadir todos los que quieras aquí
TEXT_REPLACEMENTS = {
    "punto": ".",
    "coma": ",",
    "punto y coma": ";",
    "dos puntos": ":",
    "nueva línea": "\n",
    "enter": "\n",
    "abrir paréntesis": "(",
    "cerrar paréntesis": ")",
    "abrir llaves": "{",
    "cerrar llaves": "}",
    "espacio": " ",
}

def nerd_dictation_process(text):
    if not text:
        return text

    # Convertimos a minúsculas para que sea más fácil comparar
    text_lower = text.lower().strip()

    # Si la palabra exacta está en nuestro diccionario, la reemplazamos
    if text_lower in TEXT_REPLACEMENTS:
        return TEXT_REPLACEMENTS[text_lower]

    # También podemos hacer reemplazos dentro de frases largas
    for word, replacement in TEXT_REPLACEMENTS.items():
        # Usamos regex para reemplazar palabras completas
        text = re.sub(r'\b' + re.escape(word) + r'\b', replacement, text, flags=re.IGNORECASE)

    # Limpieza: Si el texto termina en punto o coma, quitamos el espacio extra
    text = text.replace(" .", ".").replace(" ,", ",").replace(" ;", ";").replace(" :", ":")

    return text
