# 🚀 FluentUp — Aprende Inglés Jugando

App interactiva en Python (Streamlit) para practicar inglés con preguntas
de opción múltiple, 3 niveles de dificultad y gamificación (XP, niveles,
vidas ❤️ y rachas 🔥), inspirada en el diseño de apps como Duolingo y Babbel.

## 📂 Archivos

- `app.py` — código de la aplicación (toda la lógica y las preguntas)
- `.streamlit/config.toml` — tema visual (colores morados/modernos)
- `requirements.txt` — dependencias

## ▶️ Cómo correrla en tu computador

1. Instala Python 3.9 o superior.
2. Abre una terminal en esta carpeta e instala las dependencias:
   ```
   pip install -r requirements.txt
   ```
3. Ejecuta la app:
   ```
   streamlit run app.py
   ```
4. Se abrirá automáticamente en tu navegador (normalmente en
   `http://localhost:8501`).

## 🌐 Cómo publicarla gratis con un link (para compartir en Instagram/Facebook)

La forma más simple y gratuita es **Streamlit Community Cloud**:

1. Crea una cuenta gratuita en https://streamlit.io/cloud
2. Sube esta carpeta a un repositorio de GitHub (puede ser público o privado).
3. En Streamlit Community Cloud, elige "New app", selecciona el repositorio
   y el archivo `app.py`.
4. En un par de minutos obtendrás un link público (tipo
   `https://tu-app.streamlit.app`) que puedes poner en tu bio de Instagram
   o compartir directamente en publicaciones/historias.

Alternativas si más adelante necesitas más control o tráfico: Render,
Railway o un VPS propio (todas soportan apps Streamlit/Python).

## 🎨 Cómo personalizar la marca

- Cambia el nombre "FluentUp" y el emoji 🚀 en `st.set_page_config(...)`
  y en el bloque `fu-hero` de `app.py` por tu propio nombre/logo.
- Los colores del tema están en `.streamlit/config.toml`
  (`primaryColor`, `backgroundColor`, etc.) y en el CSS dentro de
  `inyectar_css()` en `app.py`.

## ➕ Cómo agregar más preguntas

Todas las preguntas están en la función `construir_banco()` de `app.py`,
organizadas por dificultad y categoría. Para agregar una pregunta nueva:

```python
Pregunta("Enunciado de la pregunta", ["Opción A", "Opción B", "Opción C", "Opción D"], indice_correcto, "explicación opcional")
```

`indice_correcto` es la posición (empezando en 0) de la opción correcta
dentro de la lista.

## ⚠️ Nota sobre el progreso de los usuarios

Actualmente el progreso (XP, nivel, rachas) se guarda solo en la sesión
del navegador — se pierde si la persona cierra la pestaña o recarga desde
otro dispositivo. Si más adelante quieres cuentas de usuario con progreso
guardado permanentemente (por ejemplo, para un modelo freemium o un
ranking entre usuarios), se necesitaría agregar una base de datos y login
— puedo ayudarte con eso cuando quieras dar ese paso.
