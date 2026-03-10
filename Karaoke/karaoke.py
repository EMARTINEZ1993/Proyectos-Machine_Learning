import streamlit as st
import librosa
import numpy as np
import sounddevice as sd
import os
import time
import re
import json

# --- CONFIGURACIÓN ---
SAMPLE_RATE = 22050
DURATION = 45  # Aumentamos el tiempo para probar mejor
RANKING_FILE = "ranking.json"

# --- FUNCIONES DE LETRAS Y AUDIO ---

def load_lyrics(song_name):
    """Carga y parsea el archivo .lrc"""
    # Buscamos el archivo con el mismo nombre que el audio pero extensión .lrc
    lrc_path = f"lyrics/{os.path.splitext(song_name)[0]}.lrc"
    lyrics_data = []
    if os.path.exists(lrc_path):
        pattern = re.compile(r"\[(\d+):(\d+(\.\d+)?)\](.*)")
        with open(lrc_path, "r", encoding="utf-8") as f:
            for line in f:
                match = pattern.match(line)
                if match:
                    # Convertir min:seg a segundos totales
                    sec = int(match.group(1)) * 60 + float(match.group(2))
                    text = match.group(4).strip()
                    if text: lyrics_data.append({"time": sec, "text": text})
    return sorted(lyrics_data, key=lambda x: x["time"])

def get_current_lyric(lyrics, elapsed):
    """Devuelve la letra que corresponde al tiempo actual"""
    current = "🎶 (Instrumental)"
    for item in lyrics:
        if elapsed >= item["time"]:
            current = item["text"]
        else:
            break
    return current

def estimate_pitch(audio_segment, sr):
    """Extrae la frecuencia fundamental (Hz) predominante"""
    f0, voiced_flag, voiced_probs = librosa.pyin(
        audio_segment, fmin=librosa.note_to_hz('C2'), fmax=librosa.note_to_hz('C7'), sr=sr
    )
    # Retornamos el promedio de las frecuencias donde se detectó voz
    valid_pitches = f0[voiced_flag]
    return np.nanmean(valid_pitches) if len(valid_pitches) > 0 else 0

# --- INTERFAZ ---

st.set_page_config(page_title="Karaoke AI Master", layout="wide")
st.title("🎤 Karaoke AI: Evaluación por Pitch y Letras Sincronizadas")

# Asegurar carpetas
os.makedirs("audio/original", exist_ok=True)
os.makedirs("lyrics", exist_ok=True)

with st.sidebar:
    st.header("🎵 Selección")
    songs = [f for f in os.listdir("audio/original") if f.endswith(('.mp3', '.wav'))]
    if not songs:
        st.error("⚠️ No hay canciones en 'audio/original/'")
        st.stop()
    selected_song = st.selectbox("Canción", songs)
    user_name = st.text_input("Cantante", "Estrella")

# --- PROCESAMIENTO ---
lyrics = load_lyrics(selected_song)

col_left, col_right = st.columns([2, 1])

with col_left:
    st.markdown("### 📝 Letra")
    lyric_display = st.empty() # Aquí se mostrará la letra
    st.markdown("---")
    visualizer = st.empty()

with col_right:
    st.markdown("### 📊 Tu Afinación")
    score_metric = st.empty()
    bar_display = st.empty()
    msg_display = st.empty()

if st.button("🔥 ¡COMENZAR AHORA!", use_container_width=True):
    # Carga de audio
    path = f"audio/original/{selected_song}"
    y_full, sr = librosa.load(path, sr=SAMPLE_RATE)
    
    scores = []
    lyric_display.write("### Preparando motores...")
    
    # Iniciar flujo
    with sd.InputStream(samplerate=SAMPLE_RATE, channels=1) as stream:
        sd.play(y_full[:DURATION*SAMPLE_RATE], SAMPLE_RATE)
        start_t = time.time()
        
        while time.time() - start_t < DURATION:
            elapsed = time.time() - start_t
            
            # 1. Actualizar LETRA
            current_text = get_current_lyric(lyrics, elapsed)
            lyric_display.markdown(f"""
                <div style="background:#121212; padding:30px; border-radius:15px; text-align:center; border:2px solid #1E88E5;">
                    <h1 style="color:white; font-family:Arial; font-size:40px;">{current_text}</h1>
                </div>
            """, unsafe_allow_html=True)
            
            # 2. Capturar audio (ventana de 0.4 seg para respuesta rápida)
            data, _ = stream.read(int(SAMPLE_RATE * 0.4))
            user_audio = data.flatten()
            
            # 3. Evaluar (Comparar pitch usuario vs original)
            idx_s = int(elapsed * SAMPLE_RATE)
            ref_audio = y_full[idx_s : idx_s + len(user_audio)]
            
            pitch_u = estimate_pitch(user_audio, SAMPLE_RATE)
            pitch_r = estimate_pitch(ref_audio, SAMPLE_RATE)
            
            # Cálculo de precisión (si ambos tienen sonido)
            current_accuracy = 0
            if pitch_u > 0 and pitch_r > 0:
                # Comparamos la diferencia en semitonos para que sea musical
                diff = abs(12 * np.log2(pitch_u / pitch_r))
                current_accuracy = max(0, 100 - (diff * 10)) # -10 puntos por cada semitono de error
                scores.append(current_accuracy)
            
            # 4. Actualizar UI de Score
            avg_total = np.mean(scores) if scores else 0
            score_metric.metric("Puntos de Afinación", f"{int(current_accuracy)}%", f"Media: {avg_total:.1f}")
            
            # Barra de progreso visual
            color = "#FF4B4B" if current_accuracy < 50 else "#00C853"
            bar_display.markdown(f"""
                <div style="width:100%; background:#333; height:25px; border-radius:5px;">
                    <div style="width:{current_accuracy}%; background:{color}; height:25px; border-radius:5px; transition:0.2s;"></div>
                </div>
            """, unsafe_allow_html=True)
            
            time.sleep(0.05)

#agregar boton de detener audiocd

    
    st.balloons()
    st.success(f"¡Sesión terminada, {user_name}! Puntuación: {np.mean(scores):.1f}")