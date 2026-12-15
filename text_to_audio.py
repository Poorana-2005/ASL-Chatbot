import multiprocessing
import pyttsx3
from gtts import gTTS
import os
import keyboard
from deep_translator import GoogleTranslator
from pynput.keyboard import Key, Listener
from deep_translator import GoogleTranslator
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate
from playsound import playsound


def sayFunc(phrase):
    engine = pyttsx3.init()
    engine.setProperty('rate', 350)
    engine.say(phrase)
    engine.runAndWait()

def say(phrase):
	
    p = multiprocessing.Process(target=sayFunc, args=(phrase,))
    p.start()
    while p.is_alive():
        if keyboard.is_pressed('q') or keyboard.is_pressed("space") or keyboard.is_pressed("enter"):
            p.terminate()
        else:
            continue
    p.join()
#def speak_text_gtts(text, lang_code):
    #try:
        #tts = gTTS(text=text, lang=lang_code)
        #tts.save("temp_audio.mp3")
        #os.system("start temp_audio.mp3")  # for Windows
    #except Exception as e:
        #print("gTTS Error:", e)
def speak_text_gtts(text, lang_code):
    try:
        # Define the path where the MP3 file will be saved
        file_path = r"C:\Users\Asus\OneDrive\Desktop\audioss\temp_audio.mp3"

        # Create the TTS audio file and save it
        tts = gTTS(text=text, lang=lang_code)
        tts.save(file_path)

        # Play the saved MP3 file
        playsound(file_path)
        
    except Exception as e:
        print(f"gTTS Error for language {lang_code}:", e)

# say("this process is running  right now")
 #def translate_text(text, target_lang='ta'):
    #try:
        #translated_text = GoogleTranslator(source='auto', target=target_lang).translate(text)
        #return translated_text
    #except Exception as e:
        #print("Translation error:", e)
        #return "Translation failed."
    
def translate_text(text, lang_code):
    try:
        # Sanitize input
        clean_text = text.strip()
        translated = GoogleTranslator(source='auto', target=lang_code).translate(clean_text)
        return translated
    except Exception as e:
        print("Translation Error:", e)
        return text  # fallback to original
