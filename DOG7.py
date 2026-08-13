#Text to Speech Convertor
import pyttsx3
from time import sleep
b=open("demo.txt","r")
book=b.readlines()
engine=pyttsx3.init()
for i in book:
    engine.say(i)
    engine.runAndWait()
    sleep(1)
b.close()