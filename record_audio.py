import sounddevice as sd
from scipy.io.wavfile import write

fs = 16000      # sample rate
seconds = 30     # recording duration

print("Recording...")
audio = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
sd.wait()

write("audio.wav", fs, audio)

print("Audio saved as audio.wav")
