
from config import ELEVENLABS_API_KEY
from config import voice_id_announcement
import requests
headers = {"xi-api-key" : ELEVENLABS_API_KEY}
line = input("What line?")
destination = input("What destination?")
delay = int(input("How many minutes of delay?"))
def build_announcement (line, destination, delay, language):
    if language == "German":
        if delay == 0: 
            return f"Ihr {line} - Zug nach {destination} fährt pünktlich vom Gleis ab."
        elif delay <= 10:
            return f"Ihr {line} - Zug nach {destination} hat {delay} Minuten Verspätung, wir bitten um Entschuldigung."
        else:
            return f"Ihr {line} - Zug nach {destination} hat {delay} Minuten Verspätung, wir bitten um Entschuldigung. Um eine Alternativverbindung zu finden, sprechen Sie bitte unsere Kundenberater vor Ort an oder benutzen Sie die BVG-App"
    elif language == "English":
        if delay == 0: 
            return f"Your {line} train to {destination} will depart on time"
        elif delay <=10:
            return f"Your {line} train to {destination} is {delay} minutes late, we apologize for the inconvenience."
        else:
            return f"Your {line} train to {destination} is {delay} minutes late, we apologize for the inconvenience. To find an alternative route please approach our customer support employees on site or use the BVG-App "
announcement_german = build_announcement(line, destination, delay, "German")
announcement_english = build_announcement(line, destination, delay, "English")
print(announcement_german)
print(announcement_english)
def text_to_speech (text, filename):
    body_dictionary = {"text" : text, "model_id" : "eleven_multilingual_v2"}
    response = requests.post(f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id_announcement}", headers=headers, json=body_dictionary)
    if response.status_code == 200: 
        with open(filename,"wb") as f:
            f.write(response.content)
    else:
        print(response.status_code)
        print(response.json())
text_to_speech(announcement_german, "announcement_de.mp3")
text_to_speech(announcement_english, "announcement_en.mp3")


