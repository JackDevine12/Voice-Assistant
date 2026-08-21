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

#Function to run the voice assistant and listen for commands from the user
def run_voice_assistant():
    #Greet the user and wish them based on the time of day
    wish()
    #Start an infinite loop to continuously listen for commands from the user
    while True:
        #Take command from the user and store it in a variable
        command = takeCommand()
        #Check if the command contains the word 'wikipedia' and if so, search for the query on Wikipedia and read out the summary
        if 'wikipedia' in command:
            #Speak a message indicating that the assistant is searching Wikipedia
            speak('Searching Wikipedia...')
            #Remove the word 'wikipedia' from the command and extract the query to search for
            query = " ".join(command.replace("wikipedia", "", 1).split())
            #For loop to check for different prefixes in the query and remove them if found
            for prefix in ("search for ", "search ", "look up ", "tell me about "):
                #Check if the query starts with the prefix and if so, remove it from the query
                if query.startswith(prefix):
                    #Remove the prefix from the query and strip any leading or trailing whitespace
                    query = query[len(prefix):].strip()
                    #Break out of the loop since the prefix has been found and removed
                    break
            #Try to search for the query on Wikipedia and read out the summary, catching any exceptions that may occur
            try:
                #Search for the query on Wikipedia and get the first result
                search_results = wikipedia.search(query, results=1)
                #Check if there are any search results and raise a PageError if not
                if not search_results:
                    #Raise a PageError if no search results are found
                    raise wikipedia.PageError(query)
                #Get the summary of the first search result and read it out
                results = wikipedia.summary(search_results[0], sentences=2, auto_suggest=False)
                #Speak a message indicating that the assistant is reading out the results from Wikipedia
                speak("According to Wikipedia: ")
                #Speak the results of the Wikipedia summary
                speak(results)
            #Catch a DisambiguationError if the query is ambiguous and ask the user to be more specific
            except wikipedia.DisambiguationError:
                #Speak a message indicating that there are multiple results for the search and ask the user to be more specific
                speak("There are multiple results for that search. Please be more specific.")
            #Catch a PageError or HTTPTimeoutError if the page is not found or there is a timeout and inform the user
            except Exception:
                #Speak a message indicating that no results were found for the search
                speak("Sorry, I couldn't find any results for that search.")
                    
        #Check if the command contains the word 'open youtube' and if so, open YouTube in the default web browser
        elif 'open youtube' in command:
            #Open YouTube in the default web browser and speak a message indicating that YouTube is being opened
            webbrowser.open("https://www.youtube.com")
            speak("Opening YouTube.")
        #Check if the command contains the word 'open google' and if so, open Google in the default web browser
        elif 'open google' in command:
            #Open Google in the default web browser and speak a message indicating that Google is being opened
            webbrowser.open("https://www.google.com")
            speak("Opening Google.")
        #Check if the command contains the word 'joke' and if so, tell a joke
        elif 'joke' in command:
            #Get a random joke from the pyjokes library and speak it out
            joke = pyjokes.get_joke()
            speak(joke)
        #Check if the command contains the word 'time' and if so, tell the current time
        elif 'time' in command:
            #Get the current time and format it as a string, then speak it out
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {strTime}")

        #Check if the command contains the word 'exit' or 'quit' and if so, exit the program
        elif 'exit' in command or 'quit' in command:
            speak("Goodbye!")
            break
        #Check if the command contains the word 'open' and if so, open the specified application
        else:
            speak("I didn't understand that command. Please try again.")

        #other commands can be added here for additional functionality(May need to add more import statements for additional functionality)

#Run the voice assistant when the script is executed
run_voice_assistant()
