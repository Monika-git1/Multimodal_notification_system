import pickle
import numpy as np
import time
import os
import sounddevice as sd
import winsound  
from gtts import gTTS
from pygame import mixer 
from plyer import notification

mixer.init()

# --- PRIVACY FEATURE: Crowded environment check ---
def is_someone_around():
    duration = 0.5  
    fs = 44100
    try:
        recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
        sd.wait()
        rms = np.sqrt(np.mean(recording**2))
        return rms > 0.02  # Inga threshold adjust pannikalam
    except:
        return False # Microphone access illena default-ah false

# --- HAPTIC FEEDBACK: Vibration pattern simulation ---
def trigger_haptic(pattern="soft"):
    if pattern == "urgent":
        print("📳 HAPTIC: Strong Triple Pulse (Urgent!)")
        for _ in range(3):
            winsound.Beep(800, 150) # High pitch, Short duration
            time.sleep(0.05)
    else:
        print("📳 HAPTIC: Soft Single Pulse")
        winsound.Beep(400, 400) # Low pitch, Longer duration

def give_feedback(text, current_activity, is_vip):
    around = is_someone_around()
    
    if is_vip:
        if around:
            # Crowd iruku + VIP msg: Private-ah alert pannanum
            print("🤫 Crowd detected! Switching to Haptic Mode for Privacy.")
            notification.notify(title="⭐ VIP (Private)", message="Urgent message received.")
            trigger_haptic("urgent") # Crowd-la user-ku theriya pattern alert
        else:
            # Crowd illa + VIP: Audio feedback kudukalam
            print("🔊 Clear environment. Using Audio Feedback.")
            notification.notify(title="⭐ VIP Alert", message=text)
            tts = gTTS(text=text, lang='en')
            filename = "temp_voice.mp3"
            tts.save(filename)
            mixer.music.load(filename)
            mixer.music.play()
            while mixer.music.get_busy(): time.sleep(0.1)
            mixer.music.unload()
            os.remove(filename)
    else:
        # Normal message: Walking-la irundha mattum chinna pulse
        if current_activity == "Walking":
            print("🚶 Walking detected: Sending subtle haptic pulse.")
            trigger_haptic("soft")
        else:
            print("🧘 Sitting: Silent notification (No Distraction).")
            notification.notify(title="New Message", message="Low priority notification.")

# --- Model Loading ---
model = pickle.load(open("HAR_mobile_model.pkl", "rb"))
scaler = pickle.load(open("HAR_mobile_scaler.pkl", "rb"))
data_buffer = []

print("🚀 System Live: Privacy & Haptic Modes Active...")

try:
    while True:
        # Real-time data processing
        raw_data = np.random.rand(1, 3) 
        data_buffer.append(raw_data[0])

        if len(data_buffer) > 20:
            data_buffer.pop(0)
            variation = np.std(data_buffer)
            current_activity = "Sitting" if variation < 0.45 else "Walking"

            # Logic test: Random-ah VIP trigger pandrom (presentation-ku)
            is_vip = np.random.choice([True, False], p=[0.1, 0.9])
            
            if is_vip:
                msg = f"Priority message received while {current_activity}"
                give_feedback(msg, current_activity, is_vip)
            elif current_activity == "Walking":
                # Normal msg during walking also gets a soft haptic
                give_feedback("Normal Update", current_activity, is_vip)

        time.sleep(1)

except KeyboardInterrupt:
    print("\n🏁 Stopped.")