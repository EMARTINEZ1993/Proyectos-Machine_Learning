# 🎮 Juego Machine - Proyectos de Inteligencia Artificial

Este repositorio contiene **5 proyectos** de inteligencia artificial y visión por computadora, cada uno demostrando diferentes capacidades tecnológicas.

---

## 📁 Proyectos Incluidos

### 1. 🎭 Filtros de Rostros ([`filtros/`](filtros/))
Aplicación de filtros en tiempo real sobre rostros detectados.

**Descripción:** Utiliza OpenCV y el clasificador Haar Cascade para detectar rostros y superponer filtros gráficos como gafas, bigotes, sombreros, coronas y caretas de payaso.

**Tecnologías:** OpenCV, NumPy

**Archivos principales:**
- [`filtros/main.py`](filtros/main.py) - Código principal de la aplicación
- [`filtros/filters/`](filtros/filters/) - Imágenes de los filtros (PNG con transparencia)

**Instalación:**
```bash
pip install opencv-python numpy
```

---

### 2. 🎤 Karaoke con Evaluación ([`Karaoke/`](Karaoke/))
Sistema de karaoke con evaluación de rendimiento en tiempo real.

**Descripción:** Aplicación web construida con Streamlit que permite cantar canciones con letras sincronizadas, graba la voz del usuario y evalúa su desempeño comparando con el tono original.

**Tecnologías:** Streamlit, Librosa, Sounddevice, NumPy, SciPy

**Canciones incluidas:**
- Beéle - quédate
- La Vaca Lola
- Parranda

**Archivos principales:**
- [`Karaoke/karaoke.py`](Karaoke/karaoke.py) - Aplicación principal
- [`Karaoke/lyrics/`](Karaoke/lyrics/) - Letras en formato .lrc
- [`Karaoke/audio/original/`](Karaoke/audio/original/) - Archivos de audio

**Instalación:**
```bash
pip install streamlit librosa sounddevice numpy scipy matplotlib pyaudio
```

---

### 3. ✊ Piedra-Papel-Tijera CONTRA IA ([`Piedra-Papel-Tijera-CONTRA-IA/`](Piedra-Papel-Tijera-CONTRA-IA/))
Juego clásico de piedra, papel o tijera contra la computadora usando seguimiento de manos.

**Descripción:** Juego interactivo que utiliza MediaPipe para el seguimiento de manos en tiempo real. El jugador hace gestos con la mano para jugar contra la IA, que selecciona aleatoriamente su movimiento.

**Tecnologías:** OpenCV, MediaPipe, imutils

**Controles:**
- Gestos de mano para seleccionar piedra, papel o tijera
- Interfaz visual concontador de victorias

**Archivos principales:**
- [`Piedra-Papel-Tijera-CONTRA-IA/Juego.py`](Piedra-Papel-Tijera-CONTRA-IA/Juego.py) - Juego principal
- [`Piedra-Papel-Tijera-CONTRA-IA/SeguimientoManos.py`](Piedra-Papel-Tijera-CONTRA-IA/SeguimientoManos.py) - Módulo de seguimiento de manos
- [`Piedra-Papel-Tijera-CONTRA-IA/Imagenes/`](Piedra-Papel-Tijera-CONTRA-IA/Imagenes/) - Recursos gráficos

**Instalación:**
```bash
pip install opencv-python==4.6.0.66 imutils==0.5.4 mediapipe==0.8.10.1
```

---

### 4. 🎵 Reconocimiento de Dedos para Música ([`Reconocimiento_dedos_musica/`](Reconocimiento_dedos_musica/))
Reproductor de música controlado por gestos de los dedos.

**Descripción:** Aplicación web con interfaz estilo Spotify que permite controlar la reproducción de música mediante gestos de la mano detectados por MediaPipe. Diferentes configuraciones de dedos representan diferentes comandos.

**Tecnologías:** Streamlit, OpenCV, MediaPipe, Pygame, Streamlit-WebRTC

**Canciones incluidas:**
- Ayer y Hoy - Julio Jaramillo
- BTBT - B.I, Soulja Boy, DeVita
- Ego - Indila
- Senderito De Amor - Julio Jaramillo
- UH VEI VEI

**Archivos principales:**
- [`Reconocimiento_dedos_musica/main.py`](Reconocimiento_dedos_musica/main.py) - Aplicación principal
- [`Reconocimiento_dedos_musica/musica/`](Reconocimiento_dedos_musica/musica/) - Archivos de audio

**Instalación:**
```bash
pip install streamlit streamlit-webrtc opencv-python mediapipe pygame mutagen
```

---

### 5. 🌐 Traductor de Voz Español-Inglés ([`Traductor2/`](Traductor2/))
Traductor de voz en tiempo real que convierte español a inglés.

**Descripción:** Aplicación web que captura voz del micrófono, la transcribe, traduce usando modelos transformer de Hugging Face, y reproduce la traducción en voz sintética.

**Tecnologías:** Streamlit, SpeechRecognition, Transformers, gTTS

**Funcionalidades:**
- Reconocimiento de voz en español
- Traducción automática a inglés
- Síntesis de voz en inglés

**Archivos principales:**
- [`Traductor2/App.py`](Traductor2/App.py) - Aplicación principal
- [`Traductor2/pages/1-Evaluar Pronunciacion.py`](Traductor2/pages/1-Evaluar Pronunciacion.py) - Evaluación de pronunciación
- [`Traductor2/pages/2-Traductor.py`](Traductor2/pages/2-Traductor.py) - Traductor

**Instalación:**
```bash
pip install streamlit sounddevice soundfile gTTS SpeechRecognition transformers torch
```

---

## 🚀 Instalación Global

Para ejecutar todos los proyectos, instala las dependencias principales:

```bash
pip install streamlit sounddevice soundfile gTTS SpeechRecognition transformers torch opencv-python imutils mediapipe pygame librosa pyaudio numpy scipy matplotlib
```

## 📋 Requisitos del Sistema

- Python 3.8+
- Micrófono (para proyectos de audio y voz)
- Cámara web (para proyectos de visión por computadora)

## 🎯 Uso

Cada proyecto se ejecuta de forma independiente. Por ejemplo:

```bash
# Para ejecutar el traductor
cd Traductor2
streamlit run App.py

# Para ejecutar el karaoke
cd Karaoke
streamlit run karaoke.py

# Para ejecutar el control de música
cd Reconocimiento_dedos_musica
streamlit run main.py

# Para ejecutar los filtros (solo terminal)
cd filtros
python main.py

# Para ejecutar el juego
cd Piedra-Papel-Tijera-CONTRA-IA
python Juego.py
```

---

¡Explora cada proyecto para descubrir las posibilidades de la IA y la visión por computadora! 🤖
