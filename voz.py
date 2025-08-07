import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate",150)
engine.setProperty("volume",0.8)

voices =engine.getProperty("voices")
engine.setProperty("voice",voices[0].id)

text = "Hola bienvenido este es un programa de sintesis de voz"
text2 = "Hello welcome to this voice synthesis test"

engine.say(text)
engine.runAndWait()