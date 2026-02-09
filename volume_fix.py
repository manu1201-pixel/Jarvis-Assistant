import pyttsx3
import time

# Force the driver
engine = pyttsx3.init('sapi5')
engine.setProperty('rate', 150)

print("I am speaking now! Go change my volume!")

while True:
    try:
        engine.say("Testing Volume. Please slide me up.")
        engine.runAndWait()
        time.sleep(0.5) # Short breath
    except:
        pass