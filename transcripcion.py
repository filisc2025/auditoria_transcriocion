import whisper
import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
import warnings
import os

# Ignora el warning de FP16
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU; using FP32 instead")

# Inicializa modelo
model = whisper.load_model("base")

# Configuración
samplerate = 16000  # Frecuencia de muestreo
duration = 5        # Duración en segundos

# Nombre del archivo de transcripción
transcripcion_file = "transcripcion.txt"

# Si ya existe una transcripción anterior, opcionalmente la borra
if os.path.exists(transcripcion_file):
    os.remove(transcripcion_file)

while True:
    print(f"\nHabla ahora durante {duration} segundos...")
    recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='int16')
    sd.wait()  # Espera a que termine la grabación

    # Guarda el archivo temporalmente
    filename = "grabacion.wav"
    write(filename, samplerate, recording)

    print("Transcribiendo...")
    result = model.transcribe(filename)
    texto = result["text"]
    print("Texto:", texto)

    # Guarda la transcripción en el archivo
    with open(transcripcion_file, "a", encoding="utf-8") as f:
        f.write(texto.strip() + "\n")

    # Pregunta si desea continuar
    continuar = input("¿Quieres grabar otra vez? (s/n): ")
    if continuar.lower() != 's':
        break

print(f"\nTranscripción completa guardada en: {transcripcion_file}")
