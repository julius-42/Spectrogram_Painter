import numpy as np
import wave

def generate_tone(filename, freq, duration, fs=44100, amplitude=0.5):
    t = np.arange(int(fs * duration)) / fs           # time axis in seconds
    signal = amplitude * np.sin(2 * np.pi * freq * t) + amplitude * np.sin(2 * np.pi * 0.3 * freq * t) + 0.06 * np.sin(2 * np.pi * 0.6 * freq * t)
    signal2 = amplitude * np.sin(2 * np.pi * 2 * freq * t)

    # convert from float (-1..1) to 16-bit integers
    data = (signal * 32767).astype(np.int16)

    with wave.open(filename, "wb") as f:
        f.setnchannels(1)        # mono
        f.setsampwidth(2)        # 2 bytes = 16 bit
        f.setframerate(fs)
        f.writeframes(data.tobytes())

generate_tone("wave-test1.wav", freq=440, duration=2.0)   # A4 for 2 seconds