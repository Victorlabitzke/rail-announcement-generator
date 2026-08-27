# Multilingual Rail Announcement Generator
This is a rail announcement generator that generates announcements for train stations in German and English. It uses ElevenLabs text-to-speech API. I taught myself Python this week specifically to build against ElevenLabs API.

## How it works

This script asks for the line, destination and delay to build a professional announcement in German and English, with the tone depending on how big the delay is. It will send both texts to the ElevenLabs API and saves two MP3 files. In total this script has two functions, one to build the text and one that speaks.

## How to run it

You will need Python 3. Then install the library `pip install requests`. For the script to work, create your own config.py with your ELEVENLABS_API_KEY and voice_id_announcement - My key is deliberately not in this public repo. Then the command `python announcement_generator.py`.

## Example

````
python announcement_generator.py
What line? S3
What destination? Erkner
How many minutes of delay? 12
Ihr S3 - Zug nach Erkner hat 12 Minuten Verspätung, wir bitten um Entschuldigung. Um eine Alternativverbindung zu finden, sprechen Sie bitte unsere Kundenberater vor Ort an oder benutzen Sie die BVG-App
Your S3 train to Erkner is 12 minutes late, we apologize for the inconvenience. To find an alternative route please approach our customer support employees on site or use the BVG-App
````
The repo contains two sample MP3s to listen to.

## What I would build next

For big train stations it is important to know the platform, this I would build in next. Also it would be helpful to have more language options to make this generator applicable to other countries.