import streamlit as st
import speech_recognition as sr
import sounddevice as sd
import soundfile as sf
import tempfile
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from gtts import gTTS
from io import BytesIO

# Configuración de la página
st.set_page_config(
    page_title="Traductor de Voz Español-Inglés",
    page_icon="🌍",
    layout="centered"
)

# Título
st.title("🎤 Traductor de Voz Español → Inglés")
st.markdown("Habla en español y el sistema lo traducirá a inglés automáticamente.")

# Función para capturar voz y transcribir
def capturar_voz(duracion=5):
    st.info(f"🎙️ Di algo en español... (grabando {duracion} segundos)")
    fs = 44100  # Frecuencia de muestreo
    try:
        recording = sd.rec(int(duracion * fs), samplerate=fs, channels=1)
        sd.wait()
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmpfile:
            sf.write(tmpfile.name, recording, fs)
            r = sr.Recognizer()
            with sr.AudioFile(tmpfile.name) as source:
                audio = r.record(source)
                texto = r.recognize_google(audio, language="es-ES")
                return texto
    except sr.UnknownValueError:
        st.warning("⚠️ No se entendió lo que dijiste.")
    except sr.RequestError as e:
        st.error(f"❌ Error al solicitar resultados: {str(e)}")
    except Exception as e:
        st.error(f"❌ Error al procesar el audio: {str(e)}")
    return None

# Función para traducir texto
@st.cache_resource
def cargar_modelo():
    model_name = "facebook/nllb-200-distilled-600M"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    # Forzar códigos de idioma
    tokenizer.lang_code_to_id = {
        "spa_Latn": tokenizer.convert_tokens_to_ids("spa_Latn"),
        "eng_Latn": tokenizer.convert_tokens_to_ids("eng_Latn")
    }
    return tokenizer, model

def traducir_texto(texto_es):
    if not texto_es:
        return None
    try:
        tokenizer, model = cargar_modelo()
        inputs = tokenizer(texto_es, return_tensors="pt", truncation=True)
        salida = model.generate(
            **inputs,
            forced_bos_token_id=tokenizer.lang_code_to_id["eng_Latn"]
        )
        return tokenizer.decode(salida[0], skip_special_tokens=True)
    except Exception as e:
        st.error(f"❌ Error en traducción: {str(e)}")
        return None

# Función para reproducir texto como audio
def texto_a_voz(texto, idioma="en"):
    try:
        tts = gTTS(text=texto, lang=idioma)
        buffer = BytesIO()
        tts.write_to_fp(buffer)
        buffer.seek(0)
        return buffer
    except Exception as e:
        st.error(f"❌ Error al generar audio: {str(e)}")
        return None

# Interfaz principal
def main():
    if st.button("🎤 Presiona para hablar", type="primary"):
        with st.spinner("🎧 Escuchando..."):
            texto_es = capturar_voz()

        if texto_es:
            st.success(f"**Texto en español:** {texto_es}")

            with st.spinner("🌐 Traduciendo..."):
                texto_en = traducir_texto(texto_es)

            if texto_en:
                st.success(f"**Traducción al inglés:** {texto_en}")

                buffer = texto_a_voz(texto_en)
                if buffer:
                    st.audio(buffer, format="audio/mp3")

                    if st.button("🔁 Repetir pronunciación"):
                        st.audio(buffer, format="audio/mp3")

if __name__ == "__main__":
    main()
