from piper import PiperVoice
import wave
import winsound

voice = PiperVoice.load(
    "voices/en_US-hfc_female-medium.onnx"
)


def speak(text):

    with wave.open("response.wav", "wb") as wav_file:
        voice.synthesize_wav(text, wav_file)

    winsound.PlaySound(
        "response.wav",
        winsound.SND_FILENAME
    )