import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty("voices")

for i, voice in enumerate (voices):
    print (f"VOICE{i}:")
    print (f"- ID: {voice.id}")
    print (f"- NAME: {voice.name}")
    print (f"- LANGUAGES: {voice.languages}")
    print (f"- GENDER: {voice.gender}")
    print (f"- AGE: {voice.age}")
    print()