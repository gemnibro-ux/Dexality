import numpy as np
import sounddevice as sd

def beep(hertz, duration=0.9, sample_rate=44100):
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    wave = 0.5 * np.sin(2 * np.pi * hertz * t)
    sd.play(wave, samplerate=sample_rate)