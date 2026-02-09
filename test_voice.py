import pyttsx3

# Force Windows Voice Driver (sapi5)
engine = pyttsx3.init('sapi5')

print("Testing voice...")
engine.say("Hello Manu. Can you hear me?")
engine.runAndWait()
print("Test complete.")