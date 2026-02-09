import pyttsx3
import speech_recognition as sr

# --- GLOBAL SETUP ---
r = sr.Recognizer()
mic = sr.Microphone()

# ONE-TIME SETUP
with mic as source:
    # We force the threshold LOW (150). 
    # Standard is 300. 150 captures whispers and short words.
    r.energy_threshold = 150  
    r.dynamic_energy_threshold = False # LOCK IT so it doesn't get deaf
    r.pause_threshold = 0.5 # Snappy response

def speak(text):
    if not text: return
    print(f"JARVIS: {text}")
    clean_text = text.replace("*", "").replace("#", "")

    try:
        engine = pyttsx3.init('sapi5')
        engine.setProperty('rate', 170)
        engine.setProperty('volume', 1.0)
        engine.say(clean_text)
        engine.runAndWait()
    except Exception as e:
        print(f"Voice Error: {e}")

def listen():
    with mic as source:
        try:
            # timeout=None: Wait forever
            # phrase_time_limit=5: Don't record static forever
            audio = r.listen(source, timeout=None, phrase_time_limit=5)
            
            # Print specifically to debug if he heard SOMETHING
            print("Processing...") 
            query = r.recognize_google(audio, language='en-in')
            return query.lower()
            
        except Exception:
            return ""