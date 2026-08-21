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

#Function to wish a either good morning, good afternoon, or good evening to the user based on the current time of day
def wish():
    #Get timestamp of current time and extract the hour from it
    hour = int(datetime.datetime.now().hour)
    #Check the hour and wish the user accordingly
    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    #Greet the user afterwards and ask how you can help them
    speak("I am your voice assistant, How can I help you today?")

#Function to take command from the user to do what they want the assistant to do
def takeCommand():
    #Use the input function to take command from the user 
    return input("You(Type your command): ").lower()
