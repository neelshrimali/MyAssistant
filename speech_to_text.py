from faster_whisper import WhisperModel
import sounddevice as sd
from scipy.io.wavfile import write

model = WhisperModel(
    "base",
    compute_type="int8"
)

def listen():

    sample_rate = 16000
    duration = 3

    print("Listening...")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    write(
        "input.wav",
        sample_rate,
        recording
    )

    segments, _ = model.transcribe(
        "input.wav",
        beam_size=1
    )

    text = " ".join(
        segment.text
        for segment in segments
    )

    return text.strip()