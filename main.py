import sys
import datetime
import webbrowser
import os
import senses  # Your ears and mouth
import brain   # Your new AI brain

def run_jarvis():
    # 1. Wake Up Call
    senses.speak("System is online. I am ready, Manu.")
    
    while True:
        # 2. Listen for a command
        print("Listening...")
        command = senses.listen()

        if command == "":
            continue # If silence, listen again

        print(f"You said: {command}")

        # --- COMMANDER MODE (Fast Actions) ---
        if "stop" in command or "exit" in command:
            senses.speak("Goodnight, sir.")
            sys.exit() # Kills the program

        # --- APP OPENER COMMANDS ---
        elif "open notepad" in command:
            senses.speak("Opening Notepad.")
            os.system("start notepad") # Works because Windows knows where Notepad is

        elif "open calculator" in command:
            senses.speak("Opening Calculator.")
            os.system("start calc")

        elif "open whatsapp" in command:
            # This works IF you have the WhatsApp Desktop App installed from Microsoft Store
            senses.speak("Opening WhatsApp App.")
            os.system("start whatsapp:") 

        elif "open code" in command or "open vs code" in command:
            senses.speak("Opening Visual Studio Code.")
            # "code" is the magic word for VS Code
            os.system("code") 

        elif "open chrome" in command:
            senses.speak("Opening Chrome.")
            # We use the full path because "start chrome" doesn't always work
            path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            os.startfile(path)

        elif "open capcut" in command:
            senses.speak("Opening CapCut.")
            path = r"C:\Users\Manu\AppData\Local\CapCut\Apps\CapCut.exe"
            os.startfile(path)

        elif "open notion" in command:
            senses.speak("Opening notion.")
            path = r"C:\Users\Manu\AppData\Local\Programs\Notion\Notion.exe"
            os.startfile(path)

        elif "open youtube" in command:
            senses.speak("Opening YouTube App.")
            # We use single quotes ' ' on the outside so the double quotes " " inside work
            os.system(r'"C:\Program Files\Google\Chrome\Application\chrome_proxy.exe" --profile-directory=Default --app-id=agimnkijcaahngcdmfeangaknmldooml')
        
        elif "time" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            print(f"DEBUG: The time is {current_time}") # Prints to terminal to prove it worked
            senses.speak(f"The time is {current_time}")

        # --- CLOSE COMMANDS ---
        
        elif "close notepad" in command:
            senses.speak("Closing Notepad.")
            # /f = force close, /im = image name (the app's real name)
            os.system("taskkill /f /im notepad.exe")

        elif "close calculator" in command:
            senses.speak("Closing Calculator.")
            # detailed check for both old and new calculator names
            os.system("taskkill /f /im calculator.exe") 
            os.system("taskkill /f /im calculatorapp.exe")

        elif "close notion" in command:
            senses.speak("Closing Notion.")
            os.system("taskkill /f /im Notion.exe")

        elif "close youtube" in command:
            senses.speak("Closing YouTube.")
            # WARNING: This closes ALL Chrome tabs, not just YouTube
            os.system("taskkill /f /im chrome.exe")

        elif "close capcut" in command:
            senses.speak("Closing CapCut.")
            os.system("taskkill /f /im CapCut.exe")

        elif "close whatsapp" in command:
            senses.speak("Closing WhatsApp.")
            os.system("taskkill /f /im WhatsApp.root.exe")

        elif "close code" in command or "close vs code" in command:
            senses.speak("Closing Visual Studio Code.")
            os.system("taskkill /f /im Code.exe")

        elif "close chrome" in command:
            senses.speak("Closing Chrome.")
            os.system("taskkill /f /im chrome.exe")

        # --- THINKER MODE (AI Brain) ---
        else:
            # If it's not a simple command, ask the Brain
            reply = brain.think(command)
            print(f"JARVIS: {reply}") # Print it so you can see it
            senses.speak(reply)

if __name__ == "__main__":
    run_jarvis()