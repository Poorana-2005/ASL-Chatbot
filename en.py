import pyttsx3

engine = pyttsx3.init()
engine.setProperty('rate', 130)  # Set slower speed for clarity

# Phonetic Tamil
engine.say("Vanaakkam, yeppadi irukkeenga?")
engine.runAndWait()

# Phonetic Hindi
engine.say("Namasthay, aap kaay-say hain?")
engine.runAndWait()


