
import speech_recognition as sr

# text to speech
def text_to_speech(text):
    text_speech=pyttsx3.init()
    text_speech.setProperty("rate",150)
    text_speech.setProperty("volume",1)
    voices= text_speech.getProperty('voices')
    text_speech.setProperty('voice', voices[1].id)
    text_speech.say(text)
    text_speech.runAndWait()

def read_file_text():
        file_path = "a.txt"
        if file_path:
            with open(file_path, "r", encoding="utf-8") as file:
                text = file.read()
                print("File Content:", text)
                text_to_speech(text)
        else:
            print("file not found")
#speech to text
def speech_to_text():
    recognizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("listening ....say something")
        recognizer.adjust_for_ambient_noise(source)
        audio=recognizer.listen(source)
        try:
            text=recognizer.recognize_google(audio)
            print("you said: ",text)
            return text;
        except sr.UnknownValueError:
            print("Sorry can't understand")
        except sr.RequestError as e:
            print("could not request result".format(e))

choice=input("enter 1 for Text_to_speech\nenter 2 for Speech_to_Text: ")
if choice == "1":
    text_choice=input("press 1 for write text\npress 2 for upload a document")
    if(text_choice)=="1":
        text=input("enter the text to convert: ")
        text_to_speech(text)
    else:
        print("select a file to upload")
        read_file_text() 
   
elif choice == "2":
    speech_to_text()
else:
    print("invalid choice")