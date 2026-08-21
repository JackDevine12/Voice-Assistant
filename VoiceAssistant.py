#import statements for speech recognition, text to speech, date and time, wikipedia, web browsing, operating system interaction, and jokes
import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import os
import pyjokes

#Function to convert text to speech
def speak(text):
    #print the text to console and use pyttsx3 to convert text to speech
    print(f"Assistant: {text}")
    #Try the following code and catch any exceptions that may occur
    try:
        #Initialize the pyttsx3 engine and use it to say the text
        engine = pyttsx3.init()
        #Make engine say the text and wait for it to finish
        engine.say(text)
        #Run the engine and wait for it to finish
        engine.runAndWait()
    #Stop execution and print the error message if an exception occurs
    except Exception as e:
        #Print the error message to console
        print(f"Error in text-to-speech: {e}")