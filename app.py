"""
FluentUp - Aprende Inglés Jugando
------------------------------------------------------------
App interactiva construida con Streamlit para practicar inglés
con preguntas de opción múltiple, 3 niveles de dificultad y
mecánicas de gamificación (XP, niveles, vidas, rachas) inspiradas
en las apps de idiomas mejor evaluadas (Duolingo, Babbel, Busuu).

Ejecutar localmente:
    streamlit run app.py
"""

import random
from dataclasses import dataclass, field

import streamlit as st

# =============================================================================
# CONFIGURACIÓN GENERAL
# =============================================================================

st.set_page_config(
    page_title="FluentUp · Aprende Inglés",
    page_icon="🚀",
    layout="centered",
    initial_sidebar_state="expanded",
)

VIDAS_INICIALES = 5
PREGUNTAS_POR_RONDA = 8

DIFICULTAD_INFO = {
    "Fácil":   {"emoji": "🌱", "color": "#22C55E", "xp": 10, "descripcion": "Vocabulario y frases esenciales"},
    "Medio":   {"emoji": "🔥", "color": "#F59E0B", "xp": 20, "descripcion": "Verbos, tiempos y conectores"},
    "Difícil": {"emoji": "⚡", "color": "#EF4444", "xp": 35, "descripcion": "Phrasal verbs, modismos y gramática avanzada"},
}


# =============================================================================
# MODELO DE DATOS
# =============================================================================

@dataclass
class Pregunta:
    enunciado: str
    opciones: list
    correcta: int
    explicacion: str = ""


# =============================================================================
# BANCO DE PREGUNTAS
# =============================================================================

def construir_banco():
    banco = {"Fácil": {}, "Medio": {}, "Difícil": {}}

    # ---------------------- FÁCIL ----------------------
    banco["Fácil"]["Vocabulario básico"] = [
        Pregunta("¿Cómo se dice 'casa' en inglés?", ["House", "Horse", "Hose", "Hour"], 0),
        Pregunta("¿Qué significa 'apple'?", ["Pera", "Manzana", "Naranja", "Uva"], 1),
        Pregunta("¿Cómo se dice 'perro' en inglés?", ["Cat", "Bird", "Dog", "Fish"], 2),
        Pregunta("¿Qué significa 'book'?", ["Mesa", "Silla", "Libro", "Puerta"], 2),
        Pregunta("¿Cómo se dice 'agua' en inglés?", ["Water", "Fire", "Earth", "Air"], 0),
        Pregunta("¿Qué significa 'friend'?", ["Enemigo", "Amigo", "Familia", "Vecino"], 1),
        Pregunta("¿Cómo se dice 'trabajo' en inglés?", ["Play", "Work", "Rest", "Sleep"], 1),
        Pregunta("¿Qué significa 'car'?", ["Bicicleta", "Avión", "Auto", "Barco"], 2),
    ]
    banco["Fácil"]["Números y colores"] = [
        Pregunta("¿Cómo se dice 'tres' en inglés?", ["Two", "Three", "Four", "Five"], 1),
        Pregunta("¿Qué color es 'blue'?", ["Rojo", "Verde", "Azul", "Amarillo"], 2),
        Pregunta("¿Cómo se dice 'diez' en inglés?", ["Nine", "Eleven", "Ten", "Twelve"], 2),
        Pregunta("¿Qué color es 'red'?", ["Rojo", "Negro", "Blanco", "Café"], 0),
        Pregunta("¿Cómo se dice 'siete' en inglés?", ["Six", "Seven", "Eight", "Nine"], 1),
        Pregunta("¿Qué color es 'green'?", ["Gris", "Verde", "Morado", "Rosado"], 1),
        Pregunta("¿Cómo se dice 'uno' en inglés?", ["One", "Won", "On", "Un"], 0),
        Pregunta("¿Qué color es 'yellow'?", ["Amarillo", "Naranja", "Café", "Azul"], 0),
    ]
    banco["Fácil"]["Saludos y frases cortas"] = [
        Pregunta("¿Cómo se dice 'Buenos días' en inglés?", ["Good night", "Good morning", "Good bye", "Good luck"], 1),
        Pregunta("¿Qué significa 'How are you?'?", ["¿Cómo te llamas?", "¿Cómo estás?", "¿De dónde eres?", "¿Cuántos años tienes?"], 1),
        Pregunta("¿Cómo se dice 'Gracias' en inglés?", ["Please", "Sorry", "Thanks", "Welcome"], 2),
        Pregunta("¿Qué significa 'My name is...'?", ["Yo vivo en...", "Yo tengo...", "Mi nombre es...", "Yo quiero..."], 2),
        Pregunta("¿Cómo se dice 'Por favor' en inglés?", ["Sorry", "Please", "Excuse me", "Thanks"], 1),
        Pregunta("¿Qué significa 'See you later'?", ["Buenos días", "Hasta luego", "Buenas noches", "Bienvenido"], 1),
        Pregunta("¿Cómo se dice 'Lo siento' en inglés?", ["Sorry", "Please", "Excuse me", "Thanks"], 0),
        Pregunta("¿Qué significa 'Nice to meet you'?", ["Nos vemos pronto", "Mucho gusto", "Buen viaje", "Cuídate"], 1),
    ]

    # ---------------------- MEDIO ----------------------
    banco["Medio"]["Verbos: presente y pasado"] = [
        Pregunta("¿Cuál es el pasado de 'go'?", ["Goed", "Gone", "Went", "Going"], 2),
        Pregunta("Completa: 'She ___ a teacher.'", ["am", "is", "are", "be"], 1),
        Pregunta("¿Cuál es el pasado de 'eat'?", ["Eated", "Ate", "Eaten", "Eating"], 1),
        Pregunta("Completa: 'They ___ playing football right now.'", ["is", "am", "are", "be"], 2),
        Pregunta("¿Cuál es el pasado de 'have'?", ["Haved", "Have", "Had", "Having"], 2),
        Pregunta("Completa: 'I ___ my homework yesterday.'", ["finish", "finished", "finishes", "finishing"], 1),
        Pregunta("¿Cuál es el pasado de 'buy'?", ["Buyed", "Bought", "Buys", "Buying"], 1),
        Pregunta("Completa: 'We ___ to the beach every summer.'", ["go", "goes", "went", "going"], 0),
    ]
    banco["Medio"]["Preposiciones y conectores"] = [
        Pregunta("Completa: 'The keys are ___ the table.'", ["in", "on", "at", "for"], 1),
        Pregunta("Completa: 'I usually wake up ___ 7 AM.'", ["in", "on", "at", "by"], 2),
        Pregunta("Completa: 'She lives ___ Santiago.'", ["at", "on", "in", "to"], 2),
        Pregunta("Completa: 'This gift is ___ you.'", ["for", "of", "at", "with"], 0),
        Pregunta("Completa: 'I'm afraid ___ spiders.'", ["of", "for", "with", "at"], 0),
        Pregunta("Completa: 'We arrived ___ the airport late.'", ["in", "at", "on", "to"], 1),
        Pregunta("Completa: 'He's good ___ playing chess.'", ["in", "for", "at", "on"], 2),
        Pregunta("Completa: 'I'll call you ___ the meeting.'", ["during", "while", "for", "since"], 0),
    ]
    banco["Medio"]["Vocabulario intermedio"] = [
        Pregunta("¿Qué significa 'to improve'?", ["Empeorar", "Mejorar", "Repetir", "Olvidar"], 1),
        Pregunta("¿Qué significa 'deadline'?", ["Fecha límite", "Vacaciones", "Descanso", "Reunión"], 0),
        Pregunta("¿Qué significa 'to achieve'?", ["Fallar", "Lograr", "Perder", "Esperar"], 1),
        Pregunta("¿Qué significa 'crowded'?", ["Vacío", "Lleno de gente", "Tranquilo", "Ordenado"], 1),
        Pregunta("¿Qué significa 'to borrow'?", ["Prestar (pedir prestado)", "Regalar", "Vender", "Comprar"], 0),
        Pregunta("¿Qué significa 'reliable'?", ["Confiable", "Peligroso", "Costoso", "Aburrido"], 0),
        Pregunta("¿Qué significa 'to avoid'?", ["Buscar", "Evitar", "Encontrar", "Aceptar"], 1),
        Pregunta("¿Qué significa 'worthwhile'?", ["Inútil", "Que vale la pena", "Aburrido", "Costoso"], 1),
    ]

    # ---------------------- DIFÍCIL ----------------------
    banco["Difícil"]["Phrasal verbs"] = [
        Pregunta("¿Qué significa 'give up'?", ["Entregar", "Rendirse", "Levantarse", "Subir"], 1),
        Pregunta("¿Qué significa 'look after'?", ["Buscar", "Cuidar de", "Mirar atrás", "Parecerse a"], 1),
        Pregunta("¿Qué significa 'run out of'?", ["Correr afuera", "Quedarse sin algo", "Salir corriendo", "Empezar algo"], 1),
        Pregunta("¿Qué significa 'come up with'?", ["Llegar tarde", "Proponer una idea", "Subir", "Rendirse"], 1),
        Pregunta("¿Qué significa 'put off'?", ["Apagar", "Posponer", "Ponerse ropa", "Quitar"], 1),
        Pregunta("¿Qué significa 'figure out'?", ["Dibujar", "Descubrir/entender", "Calcular precio", "Olvidar"], 1),
        Pregunta("¿Qué significa 'get along with'?", ["Llevarse bien con", "Pelear con", "Alejarse de", "Ayudar a"], 0),
        Pregunta("¿Qué significa 'break down'?", ["Romperse/dejar de funcionar", "Reparar", "Construir", "Bajar"], 0),
    ]
    banco["Difícil"]["Modismos y expresiones"] = [
        Pregunta("¿Qué significa 'It's raining cats and dogs'?", ["Hay una tormenta de animales", "Está lloviendo muy fuerte", "Hace mucho calor", "Está nevando"], 1),
        Pregunta("¿Qué significa 'break the ice'?", ["Romper algo frágil", "Iniciar una conversación en un ambiente tenso", "Enfriar una bebida", "Terminar una pelea"], 1),
        Pregunta("¿Qué significa 'piece of cake'?", ["Algo delicioso", "Algo muy fácil", "Algo caro", "Algo raro"], 1),
        Pregunta("¿Qué significa 'once in a blue moon'?", ["Muy frecuentemente", "Muy raramente", "Cada noche", "Nunca"], 1),
        Pregunta("¿Qué significa 'hit the books'?", ["Golpear algo", "Ponerse a estudiar intensamente", "Tirar libros", "Comprar libros"], 1),
        Pregunta("¿Qué significa 'under the weather'?", ["De buen humor", "Sintiéndose enfermo", "Muy ocupado", "Con mucho frío"], 1),
        Pregunta("¿Qué significa 'cost an arm and a leg'?", ["Ser gratis", "Ser muy costoso", "Ser peligroso", "Ser útil"], 1),
        Pregunta("¿Qué significa 'on the same page'?", ["Leyendo el mismo libro", "De acuerdo en algo", "En desacuerdo", "En la misma página web"], 1),
    ]
    banco["Difícil"]["Gramática avanzada"] = [
        Pregunta("Completa (condicional): 'If I ___ more time, I would travel more.'", ["have", "had", "will have", "having"], 1),
        Pregunta("Elige la voz pasiva de 'They built this house in 1990.'", ["This house built in 1990.", "This house was built in 1990.", "This house is building in 1990.", "This house has build in 1990."], 1),
        Pregunta("Completa: 'By next year, I ___ my degree.'", ["will finish", "will have finished", "finish", "am finishing"], 1),
        Pregunta("¿Cuál es el reported speech de 'I am tired', she said?", ["She said she is tired.", "She said she was tired.", "She says she was tired.", "She said I was tired."], 1),
        Pregunta("Completa: 'She wishes she ___ more languages.'", ["speaks", "spoke", "will speak", "spoken"], 1),
        Pregunta("Elige la forma correcta: 'This is the man ___ car was stolen.'", ["who", "which", "whose", "that"], 2),
        Pregunta("Completa: 'I would have called you if I ___ your number.'", ["had", "have", "had had", "would have"], 2),
        Pregunta("Completa: 'Not only ___ late, but he also forgot the documents.'", ["he was", "was he", "he is", "is he"], 1),
    ]

    return banco


BANCO = construir_banco()


# =============================================================================
# ESTILOS (CSS)
# =============================================================================

def inyectar_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Poppins', sans-serif;
        }

        .stApp {
            background: linear-gradient(160deg, #F5F3FF 0%, #EDE9FE 45%, #F5F3FF 100%);
        }

        /* Encabezado principal */
        .fu-hero {
            text-align: center;
            padding: 1.2rem 1rem 0.6rem 1rem;
        }
        .fu-hero h1 {
            font-size: 2.2rem;
            font-weight: 800;
            background: linear-gradient(90deg, #7C3AED, #4F46E5);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 0.1rem;
        }
        .fu-hero p {
            color: #6B7280;
            font-size: 1rem;
            margin-top: 0;
        }

        /* Tarjetas de estadísticas */
        .fu-stat {
            background: #FFFFFF;
            border-radius: 16px;
            padding: 0.8rem 0.5rem;
            text-align: center;
            box-shadow: 0 4px 14px rgba(124, 58, 237, 0.08);
            border: 1px solid #EDE9FE;
        }
        .fu-stat .valor {
            font-size: 1.4rem;
            font-weight: 800;
            color: #4F46E5;
        }
        .fu-stat .etiqueta {
            font-size: 0.75rem;
            color: #9CA3AF;
            text-transform: uppercase;
            letter-spacing: 0.03em;
        }

        /* Tarjeta de pregunta */
        .fu-card {
            background: #FFFFFF;
            border-radius: 20px;
            padding: 1.6rem 1.4rem;
            box-shadow: 0 8px 24px rgba(124, 58, 237, 0.12);
            border: 1px solid #EDE9FE;
            margin-bottom: 1rem;
        }
        .fu-pregunta {
            font-size: 1.25rem;
            font-weight: 700;
            color: #1E1B2E;
            text-align: center;
        }

        /* Badge de dificultad */
        .fu-badge {
            display: inline-block;
            padding: 0.25rem 0.9rem;
            border-radius: 999px;
            font-weight: 700;
            font-size: 0.8rem;
            color: white;
        }

        /* Vidas */
        .fu-vidas {
            font-size: 1.3rem;
            text-align: center;
        }

        /* Feedback */
        .fu-feedback-ok {
            background: #DCFCE7;
            border: 1px solid #86EFAC;
            color: #166534;
            border-radius: 14px;
            padding: 0.9rem 1rem;
            font-weight: 600;
            text-align: center;
        }
        .fu-feedback-mal {
            background: #FEE2E2;
            border: 1px solid #FCA5A5;
            color: #991B1B;
            border-radius: 14px;
            padding: 0.9rem 1rem;
            font-weight: 600;
            text-align: center;
        }

        /* Botones */
        .stButton > button {
            border-radius: 14px !important;
            font-weight: 600 !important;
            padding: 0.55rem 1rem !important;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
            border: 1px solid #E5E7EB !important;
        }
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 14px rgba(124, 58, 237, 0.18);
        }
        .stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #7C3AED, #4F46E5) !important;
            border: none !important;
            color: white !important;
        }

        /* Footer */
        .fu-footer {
            text-align: center;
            color: #9CA3AF;
            font-size: 0.8rem;
            margin-top: 2rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# =============================================================================
# ESTADO DE SESIÓN
# =============================================================================

def inicializar_estado():
    valores_por_defecto = {
        "pantalla": "inicio",
        "dificultad": "Fácil",
        "categoria": None,
        "preguntas_ronda": [],
        "indice": 0,
        "correctas": 0,
        "total_ronda": 0,
        "vidas": VIDAS_INICIALES,
        "racha_actual": 0,
        "mejor_racha_sesion": 0,
        "xp_total": 0,
        "respondida": False,
        "opcion_elegida": None,
        "es_correcta": None,
        "opciones_mezcladas": [],
        "rondas_completadas": 0,
        "xp_ganado_ronda": 0,
    }
    for clave, valor in valores_por_defecto.items():
        if clave not in st.session_state:
            st.session_state[clave] = valor


def calcular_nivel(xp):
    nivel = xp // 100 + 1
    xp_en_nivel = xp % 100
    return nivel, xp_en_nivel


def preparar_pregunta_actual():
    pregunta = st.session_state.preguntas_ronda[st.session_state.indice]
    opciones = list(enumerate(pregunta.opciones))
    random.shuffle(opciones)
    st.session_state.opciones_mezcladas = opciones
    st.session_state.respondida = False
    st.session_state.opcion_elegida = None
    st.session_state.es_correcta = None


def iniciar_ronda(dificultad, categoria):
    preguntas = BANCO[dificultad][categoria].copy()
    random.shuffle(preguntas)
    preguntas = preguntas[:PREGUNTAS_POR_RONDA]

    st.session_state.dificultad = dificultad
    st.session_state.categoria = categoria
    st.session_state.preguntas_ronda = preguntas
    st.session_state.total_ronda = len(preguntas)
    st.session_state.indice = 0
    st.session_state.correctas = 0
    st.session_state.vidas = VIDAS_INICIALES
    st.session_state.racha_actual = 0
    st.session_state.xp_ganado_ronda = 0
    st.session_state.pantalla = "quiz"
    preparar_pregunta_actual()


def responder(idx_seleccionado_original, es_correcta):
    st.session_state.respondida = True
    st.session_state.opcion_elegida = idx_seleccionado_original
    st.session_state.es_correcta = es_correcta

    if es_correcta:
        st.session_state.correctas += 1
        st.session_state.racha_actual += 1
        st.session_state.mejor_racha_sesion = max(
            st.session_state.mejor_racha_sesion, st.session_state.racha_actual
        )
        puntos = DIFICULTAD_INFO[st.session_state.dificultad]["xp"]
        st.session_state.xp_total += puntos
        st.session_state.xp_ganado_ronda += puntos
    else:
        st.session_state.racha_actual = 0
        st.session_state.vidas -= 1


def siguiente_pregunta():
    if st.session_state.vidas <= 0:
        st.session_state.rondas_completadas += 1
        st.session_state.pantalla = "resultados"
        return

    st.session_state.indice += 1
    if st.session_state.indice >= st.session_state.total_ronda:
        st.session_state.rondas_completadas += 1
        st.session_state.pantalla = "resultados"
    else:
        preparar_pregunta_actual()


# =============================================================================
# COMPONENTES DE INTERFAZ
# =============================================================================

def barra_lateral():
    with st.sidebar:
        st.markdown("### 🚀 FluentUp")
        st.caption("Aprende inglés jugando")
        nivel, xp_en_nivel = calcular_nivel(st.session_state.xp_total)
        st.metric("Nivel", nivel)
        st.progress(xp_en_nivel / 100)
        st.caption(f"{xp_en_nivel}/100 XP para el siguiente nivel")
        st.markdown("---")
        c1, c2 = st.columns(2)
        c1.metric("XP total", st.session_state.xp_total)
        c2.metric("Mejor racha", st.session_state.mejor_racha_sesion)
        st.metric("Rondas completadas", st.session_state.rondas_completadas)
        st.markdown("---")
        if st.button("🔄 Reiniciar progreso", use_container_width=True):
            for clave in list(st.session_state.keys()):
                del st.session_state[clave]
            st.rerun()
        st.caption(
            "💡 El progreso se guarda solo durante esta sesión del navegador."
        )


def pantalla_inicio():
    st.markdown(
        """
        <div class="fu-hero">
            <h1>🚀 FluentUp</h1>
            <p>Practica inglés con preguntas rápidas, sube de nivel y mantén tu racha 🔥</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    nivel, _ = calcular_nivel(st.session_state.xp_total)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(
            f'<div class="fu-stat"><div class="valor">{nivel}</div>'
            f'<div class="etiqueta">Nivel</div></div>',
            unsafe_allow_html=True,
        )
    with col2:
        st.markdown(
            f'<div class="fu-stat"><div class="valor">{st.session_state.xp_total}</div>'
            f'<div class="etiqueta">XP total</div></div>',
            unsafe_allow_html=True,
        )
    with col3:
        st.markdown(
            f'<div class="fu-stat"><div class="valor">{st.session_state.mejor_racha_sesion} 🔥</div>'
            f'<div class="etiqueta">Mejor racha</div></div>',
            unsafe_allow_html=True,
        )

    st.write("")
    st.markdown("#### 1️⃣ Elige tu nivel de dificultad")
    dificultad = st.radio(
        "Dificultad",
        options=list(DIFICULTAD_INFO.keys()),
        format_func=lambda d: f"{DIFICULTAD_INFO[d]['emoji']} {d} — {DIFICULTAD_INFO[d]['descripcion']}",
        horizontal=False,
        label_visibility="collapsed",
        key="selector_dificultad",
    )

    st.markdown("#### 2️⃣ Elige una categoría")
    categorias_disponibles = list(BANCO[dificultad].keys())
    categoria = st.selectbox(
        "Categoría",
        options=categorias_disponibles,
        label_visibility="collapsed",
        key="selector_categoria",
    )

    st.write("")
    if st.button("🚀 Comenzar ronda", type="primary", use_container_width=True):
        iniciar_ronda(dificultad, categoria)
        st.rerun()

    st.markdown(
        '<div class="fu-footer">Hecho con Python + Streamlit 🐍 · '
        'Cada ronda tiene 8 preguntas y 5 vidas ❤️</div>',
        unsafe_allow_html=True,
    )


def pantalla_quiz():
    info = DIFICULTAD_INFO[st.session_state.dificultad]

    col_a, col_b = st.columns([3, 1])
    with col_a:
        st.progress(
            st.session_state.indice / st.session_state.total_ronda
            if st.session_state.total_ronda
            else 0
        )
        st.caption(
            f"Pregunta {st.session_state.indice + 1} de {st.session_state.total_ronda}"
            f" · {st.session_state.categoria}"
        )
    with col_b:
        st.markdown(
            f'<span class="fu-badge" style="background:{info["color"]}">'
            f'{info["emoji"]} {st.session_state.dificultad}</span>',
            unsafe_allow_html=True,
        )

    vidas_txt = "❤️" * st.session_state.vidas + "🖤" * (VIDAS_INICIALES - st.session_state.vidas)
    racha_txt = f" · Racha: {st.session_state.racha_actual} 🔥" if st.session_state.racha_actual >= 2 else ""
    st.markdown(f'<div class="fu-vidas">{vidas_txt}{racha_txt}</div>', unsafe_allow_html=True)

    st.write("")
    pregunta = st.session_state.preguntas_ronda[st.session_state.indice]

    st.markdown(
        f'<div class="fu-card"><div class="fu-pregunta">{pregunta.enunciado}</div></div>',
        unsafe_allow_html=True,
    )

    letras = ["A", "B", "C", "D"]

    if not st.session_state.respondida:
        fila1 = st.columns(2)
        fila2 = st.columns(2)
        columnas = fila1 + fila2

        for letra, columna, (idx_original, texto) in zip(letras, columnas, st.session_state.opciones_mezcladas):
            with columna:
                if st.button(f"{letra}) {texto}", key=f"op_{st.session_state.indice}_{letra}", use_container_width=True):
                    responder(idx_original, idx_original == pregunta.correcta)
                    st.rerun()
    else:
        if st.session_state.es_correcta:
            st.markdown(
                '<div class="fu-feedback-ok">✅ ¡Correcto! Sigue así.</div>',
                unsafe_allow_html=True,
            )
            st.balloons()
        else:
            respuesta_correcta_texto = pregunta.opciones[pregunta.correcta]
            st.markdown(
                f'<div class="fu-feedback-mal">❌ Incorrecto. La respuesta correcta era: '
                f'<b>{respuesta_correcta_texto}</b></div>',
                unsafe_allow_html=True,
            )
        if pregunta.explicacion:
            st.caption(f"💡 {pregunta.explicacion}")

        st.write("")
        if st.session_state.vidas <= 0:
            st.warning("Te quedaste sin vidas ❤️ para esta ronda.")
            if st.button("Ver resultados ➜", type="primary", use_container_width=True):
                siguiente_pregunta()
                st.rerun()
        else:
            texto_boton = (
                "Siguiente ➜"
                if st.session_state.indice + 1 < st.session_state.total_ronda
                else "Ver resultados ➜"
            )
            if st.button(texto_boton, type="primary", use_container_width=True):
                siguiente_pregunta()
                st.rerun()


def pantalla_resultados():
    total = st.session_state.total_ronda
    correctas = st.session_state.correctas
    porcentaje = (correctas / total * 100) if total else 0

    st.markdown(
        '<div class="fu-hero"><h1>🏁 Resultados</h1></div>',
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)
    col1.markdown(
        f'<div class="fu-stat"><div class="valor">{correctas}/{total}</div>'
        f'<div class="etiqueta">Correctas</div></div>',
        unsafe_allow_html=True,
    )
    col2.markdown(
        f'<div class="fu-stat"><div class="valor">{porcentaje:.0f}%</div>'
        f'<div class="etiqueta">Precisión</div></div>',
        unsafe_allow_html=True,
    )
    col3.markdown(
        f'<div class="fu-stat"><div class="valor">+{st.session_state.xp_ganado_ronda}</div>'
        f'<div class="etiqueta">XP ganado</div></div>',
        unsafe_allow_html=True,
    )

    st.write("")

    if porcentaje == 100:
        st.success("🏆 ¡Perfecto! Dominas esta categoría por completo.")
    elif porcentaje >= 70:
        st.success("🎉 ¡Muy bien hecho! Vas por muy buen camino.")
    elif porcentaje >= 40:
        st.info("💪 Buen intento. Repite la ronda para reforzar lo que falló.")
    else:
        st.warning("📖 Sigue practicando, la constancia es la clave.")

    if st.session_state.mejor_racha_sesion >= 5:
        st.markdown("🔥 **Insignia desbloqueada: Racha de Fuego** (5+ respuestas correctas seguidas)")

    st.write("")
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("🔁 Repetir esta ronda", use_container_width=True):
            iniciar_ronda(st.session_state.dificultad, st.session_state.categoria)
            st.rerun()
    with col_b:
        if st.button("🏠 Elegir otro nivel", type="primary", use_container_width=True):
            st.session_state.pantalla = "inicio"
            st.rerun()


# =============================================================================
# PUNTO DE ENTRADA
# =============================================================================

def main():
    inicializar_estado()
    inyectar_css()
    barra_lateral()

    if st.session_state.pantalla == "inicio":
        pantalla_inicio()
    elif st.session_state.pantalla == "quiz":
        pantalla_quiz()
    elif st.session_state.pantalla == "resultados":
        pantalla_resultados()


if __name__ == "__main__":
    main()
