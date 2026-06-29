import sounddevice as sd
from scipy.io.wavfile import write

fs=16000

print("Speak...")
audio=sd.rec(
    int(3*fs),
    samplerate=fs,
    channels=1,
    dtype="float32",
    device=2
)

sd.wait()
write("test.wav",fs,audio)
print("Done")