import streamlit as st
import cv2
import mediapipe as mp
import pygame
import os
import time

# ==============================
# Configuración de la página
# ==============================
st.set_page_config(page_title="🎧 Control Musical Futurista", page_icon="🎵", layout="wide")

# ==============================
# CSS estilo Spotify
# ==============================
st.markdown("""
    <style>
       /* Ocultar header, footer y padding predeterminado */
    .stApp header { display: none; }
    .stApp footer { display: none; }
    .stApp .block-container {
        padding-top: 0 !important;
        max-width: 100% !important;
    }
    /* Ajustar el body para que ocupe toda la pantalla */
    .stApp {
        margin: 0;
        padding: 0;
        overflow: hidden;
    }
    body {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        color: white;
        font-family: 'Arial Rounded MT', sans-serif;
    }
    .stButton button {
        background-color: #1DB954;
        color: white;
        border-radius: 20px;
        padding: 10px 24px;
        font-size: 16px;
        width: 200px;
        transition: 0.3s;
    }
    .stButton button:hover {
        background-color: #1ed760;
        transform: scale(1.1);
    }
         /* Estilo para la imagen de la cámara */
        img {
            border-radius: 20px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.5);
            border: 2px solid rgba(255, 255, 255, 0.1);
            transition: transform 0.3s ease;
            height: 400px;
        }

        img:hover {
            transform: scale(1.02);
        }
    .info-box {
        background-color: #1c1c1c;
        width: 100%;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 0px 15px rgba(0,0,0,0.5);
        height: 400px;
    }
    .info-title {
        font-size: 18px;
        font-weight: bold;
        margin-bottom: 14px;
        color: #1DB954;
    }
    .info-text {
        font-size: 16px;
        color: #ffffff;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# ==============================
# Inicializar pygame mixer
# ==============================
pygame.mixer.init()
music_folder = "musica"
playlist = [os.path.join(music_folder, song) for song in os.listdir(music_folder) if song.endswith(".mp3")]

if not playlist:
    st.error("⚠️ No hay canciones en la carpeta 'musica'. Agrega archivos MP3 para probar.")
    st.stop()

current_song = 0
volume = 0.5
pygame.mixer.music.set_volume(volume)
pygame.mixer.music.load(playlist[current_song])
pygame.mixer.music.play()

# ==============================
# Layout: 3 columnas
# ==============================
col1, col2, col3 = st.columns([1,2,1])

# --- Columna izquierda: Botones ---
with col1:
    st.subheader("🎛 Controles")
    if st.button("👆 Play/Pausa"):
        if pygame.mixer.music.get_busy():
            pygame.mixer.music.pause()
        else:
            pygame.mixer.music.unpause()
    if st.button("✌️ Siguiente"):
        current_song = (current_song + 1) % len(playlist)
        pygame.mixer.music.load(playlist[current_song])
        pygame.mixer.music.play()
    if st.button("✊ Vol -"):
        volume = max(0, volume - 0.05)
        pygame.mixer.music.set_volume(volume)
    if st.button("🖐️ Vol +"):
        volume = min(1, volume + 0.05)
        pygame.mixer.music.set_volume(volume)

# --- Columna central: Cámara ---
with col2:
    st.subheader("📷 Cámara en vivo")
    FRAME_WINDOW = st.image([])

# --- Columna derecha: Info canción + acción ---
with col3:
    st.subheader("ℹ️ Información")
    info_box = st.empty()

# ==============================
# Cámara + Gestos
# ==============================
cap = cv2.VideoCapture(0)
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
mp_drawing = mp.solutions.drawing_utils

last_action_time = 0
cooldown = 1.5  # segundos
ultima_accion = "Esperando gesto..."

def count_fingers(hand_landmarks):
    tips = [4, 8, 12, 16, 20]
    fingers = []
    if hand_landmarks.landmark[tips[0]].x < hand_landmarks.landmark[tips[0] - 1].x:
        fingers.append(1)
    else:
        fingers.append(0)
    for tip in tips[1:]:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)
    return fingers.count(1)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    current_time = time.time()
    action = ""

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            fingers_up = count_fingers(hand_landmarks)

            if fingers_up == 0 and current_time - last_action_time > cooldown:
                volume = max(0, volume - 0.05)
                pygame.mixer.music.set_volume(volume)
                action = "✊ Volumen -"
                last_action_time = current_time
            elif fingers_up == 1 and current_time - last_action_time > cooldown:
                if pygame.mixer.music.get_busy():
                    pygame.mixer.music.pause()
                    action = "⏸ Pausa"
                else:
                    pygame.mixer.music.unpause()
                    action = "▶️ Play"
                last_action_time = current_time
            elif fingers_up == 2 and current_time - last_action_time > cooldown:
                current_song = (current_song + 1) % len(playlist)
                pygame.mixer.music.load(playlist[current_song])
                pygame.mixer.music.play()
                action = "✌️ Siguiente canción"
                last_action_time = current_time
            elif fingers_up == 5 and current_time - last_action_time > cooldown:
                volume = min(1, volume + 0.05)
                pygame.mixer.music.set_volume(volume)
                action = "🖐️ Volumen +"
                last_action_time = current_time

    if action:
        ultima_accion = action

    FRAME_WINDOW.image(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

    # --- Actualizar cuadro de información ---
    info_box.markdown(f"""
    <div class="info-box">
        <div class="info-title">🎵 Reproduciendo ahora:</div>
        <div class="info-text">{os.path.basename(playlist[current_song])}</div>
        <div class="info-title">✋ Última acción:</div>
        <div class="info-text">{ultima_accion}</div>
        <div class="info-title">🔊 Volumen: </div>
        <div class="info-text">{int(volume*100)}%</div>
        <div class="info-title">🔀 Canción actual:</div>
        <div class="info-text">{current_song + 1}/{len(playlist)}</div>
    
        <div class="Barra"></div>
    </div>
    """, unsafe_allow_html=True)

cap.release()