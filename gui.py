import tkinter as tk
import threading
import speech_recognition as sr
import time
import sys
import pyttsx3
import random
import math
import winsound
import os
import signal
import webbrowser
import subprocess
import shutil
import pyautogui
import winshell
import pywhatkit
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
import pywhatkit
import webbrowser
import screen_brightness_control as sbc
import wikipedia
from youtube_search import YoutubeSearch
import cv2
import platform
import datetime
import requests


# Initialize speech engine (remains the same)
engine = pyttsx3.init()
engine.setProperty('rate', 190)
engine.setProperty('volume', 1.0)
for voice in engine.getProperty('voices'):
    if "female" in voice.name.lower() or "zira" in voice.name.lower():
        engine.setProperty('voice', voice.id)
        break

# Welcome lines 
welcome_lines = [
    "SARANE is online. How may I assist you?",
    "welcome home master, how may I help you?"
]

def speak(text): # (remains the same)
    engine.say(text)
    engine.runAndWait()

def play_activation_sound(): # (remains the same)
    winsound.Beep(100, 200)
    winsound.Beep(1200, 250)

def pulse_glow_orb(): # (remains the same)
    angle = 0
    while orb_canvas.winfo_exists():
        glow = int((math.sin(angle) + 1) * 50) + 100
        color = f'#00{glow:02x}{glow:02x}'  # Teal glow
        orb_canvas.itemconfig(orb_id, fill=color)
        angle += 0.15
        time.sleep(0.05)

def show_response_window(speech_input="", task_response=""):
    response_window = tk.Toplevel(root)
    response_window.title("SARANE Activity")
    response_window.configure(bg='gray15') # A darker gray

    # --- Speech Input Container ---
    speech_frame = tk.Frame(response_window, bg='gray25', padx=10, pady=10)
    speech_frame.pack(pady=(10, 5), padx=10, fill='x') # Fill horizontally

    speech_label_title = tk.Label(speech_frame, text="Speech Input:", font=('tahoma', 12, 'bold'), fg='lightblue', bg='gray25', anchor='w')
    speech_label_title.pack(fill='x')

    speech_label = tk.Label(speech_frame, text=speech_input, font=('tahoma', 11), fg='white', bg='gray25', anchor='w', justify='left', wraplength=400)
    speech_label.pack(fill='x')

    # --- Task and Response Container ---
    response_frame = tk.Frame(response_window, bg='gray25', padx=10, pady=10)
    response_frame.pack(pady=(5, 10), padx=10, fill='both', expand=True) # Fill both and expand

    response_label_title = tk.Label(response_frame, text="Task & Response:", font=('tahoma', 12, 'bold'), fg='lightgreen', bg='gray25', anchor='w')
    response_label_title.pack(fill='x')

    response_text_label = tk.Label(response_frame, text=task_response, font=('tahoma', 11), fg='white', bg='gray25', anchor='nw', justify='left', wraplength=400)
    response_text_label.pack(fill='both', expand=True)





# Define task functions


def open_command_prompt(): os.system("start cmd")
def open_notepad(): os.system("start notepad")
def open_calculator(): os.system("start calc")
def open_control_panel(): os.system("control")
def open_task_manager(): os.system("taskmgr")
def take_screenshot():
    
    filename = f"screenshot_{int(time.time())}.png"
    pyautogui.screenshot(filename)
    speak("Screenshot taken.")
    show_response_window("take screenshot", f"Saved as {filename}")

def shutdown(): os.system("shutdown /s /t 1")
def restart(): os.system("shutdown /r /t 1")
def logout(): os.system("shutdown -l")
def empty_recycle_bin():
    
    winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=True)
    speak("Recycle bin emptied.")

def open_url(url): webbrowser.open(url)

def open_folder(path): os.startfile(path)

def tell_time():
    current_time = time.strftime("%H:%M:%S")
    response = f"The current time is {current_time}."
    speak(response)
    show_response_window("what is the time", response)

def tell_date():
    today = time.strftime("%Y-%m-%d")
    speak(f"Today's date is {today}")
    show_response_window("what is today's date", today)

def tell_day():
    day = time.strftime("%A")
    speak(f"Today is {day}")
    show_response_window("what day is it", day)


# NOTES 

memory_notes = []

def remember_note():
    speak("What should I remember?")
    with sr.Microphone() as source:
        audio = sr.Recognizer().listen(source)
        try:
            note = sr.Recognizer().recognize_google(audio)
            memory_notes.append(note)
            speak("Got it. I will remember that.")
        except: speak("Sorry, I didn’t catch that.")

def recall_note():
    if memory_notes:
        speak(f"You asked me to remember: {memory_notes[-1]}")
    else:
        speak("You haven’t told me anything to remember.")

def forget_notes():
    memory_notes.clear()
    speak("All memories cleared.")



# Custom phrase actions
def open_nasa(): open_url("https://www.nasa.gov")
def open_w3schools(): open_url("https://www.w3schools.com")
def open_steam(): open_url("https://store.steampowered.com")
def open_netflix(): open_url("https://www.netflix.com")

# === Close Current Active Window ===
def close_current_window():
    speak("Closing the current window.")
    pyautogui.hotkey("alt", "f4")

# def close_specific_app(command):
#     try:
#         if platform.system() != "Windows":
#             speak("This feature currently works only on Windows.")
#             return
        
#         # List of common app names and their process names
#         known_apps = {
#             "vs code": "Code.exe",
#             "visual studio code": "Code.exe",
#             "chrome": "chrome.exe",
#             "notepad": "notepad.exe",
#             "command prompt": "cmd.exe",
#             "terminal": "cmd.exe",
#             "python": "python.exe",
#             "explorer": "explorer.exe",
#             "task manager": "Taskmgr.exe",
#             "spotify": "Spotify.exe",
#             "edge": "msedge.exe",
#             "ChatGpt": "ChatGpt.exe"
#             # Add more known apps here if needed
#         }

    #     for app_keyword, process_name in known_apps.items():
    #         if app_keyword in command:
    #             os.system(f"taskkill /f /im {process_name}")
    #             speak(f"Closed {app_keyword}.")
    #             return
        
    #     speak("I couldn't recognize the app name. Please try again.")
    # except Exception as e:
    #     print("Close App Error:", e)
    #     speak("Something went wrong while closing the application.")

# Fun Facts List
fun_facts = [
    "Did you know? Honey never spoils. Archaeologists have found pots of honey in ancient tombs that are over 3,000 years old!",
    "The Eiffel Tower can be 15 cm taller during the summer because of the expansion of iron in the heat.",
    "A group of flamingos is called a 'flamboyance'."
]

# Mood-based Responses
def get_mood_response():
    hour = datetime.datetime.now().hour
    if hour < 12:
        return "Good morning! Ready to conquer the day?"
    elif hour < 18:
        return "Good afternoon! How's your day going?"
    else:
        return "Good evening! Hope you had a great day!"

# Easter Egg (Iron Man)
def handle_easter_eggs(command):
    if "i am iron man" in command:
        return "And I... am inevitable. 😎"
    return None  # No easter egg for this command

# Handle Personality
def introduce_personality(command):
    # Mood-based response
    if "how are you" in command:
        return get_mood_response()

    # Fun fact
    if "tell me a fun fact" in command:
        return random.choice(fun_facts)

    # Easter egg
    easter_egg_response = handle_easter_eggs(command)
    if easter_egg_response:
        return easter_egg_response

    return None  # No personality response


# search somthing on crome

def search_on_multiple_platforms(command):
    try:
        # Check if "search" is in the command
        if "search" in command:
            # Extract topic from the command
            topic = command.replace("search", "").strip()

            response_parts = []

            # 1. Search on Google (default)
            google_search_url = f"https://www.google.com/search?q={topic.replace(' ', '+')}"
            speak(f"Searching for {topic} on Google.")
            webbrowser.open(google_search_url)
            response_parts.append(f"Google search for: {topic}")

            # 2. Search on Wikipedia
            try:
                wikipedia_summary = wikipedia.summary(topic, sentences=2)
                speak(f"According to Wikipedia: {wikipedia_summary}")
                response_parts.append(f"Wikipedia summary: {wikipedia_summary}")
            except wikipedia.exceptions.PageError:
                wikipedia_summary = f"Sorry, I couldn't find a Wikipedia page for '{topic}'."
                speak(wikipedia_summary)
                response_parts.append(wikipedia_summary)
            except wikipedia.exceptions.DisambiguationError as e:
                wikipedia_summary = f"Wikipedia found multiple possible pages for '{topic}'. Could you be more specific? ({e})"
                speak(wikipedia_summary)
                response_parts.append(wikipedia_summary)
            except Exception as e:
                wikipedia_summary = f"An error occurred while searching Wikipedia: {e}"
                speak(wikipedia_summary)
                response_parts.append(wikipedia_summary)

            # 3. Search YouTube for videos related to the topic
            try:
                youtube_results = YoutubeSearch(topic, max_results=3).to_dict()
                if youtube_results:
                    top_video = youtube_results[0]['title']
                    youtube_url = f"https://www.youtube.com{youtube_results[0]['url_suffix']}"
                    speak(f"Top YouTube video for {topic}: {top_video}.")
                    webbrowser.open(youtube_url)
                    response_parts.append(f"YouTube video: {top_video}")
                else:
                    speak("I couldn't find any relevant videos on YouTube.")
                    response_parts.append("No relevant YouTube videos found.")
            except Exception as e:
                youtube_error = f"I encountered an error while searching YouTube: {e}"
                speak(youtube_error)
                response_parts.append(youtube_error)

            # Present combined results
            show_response_window(
                speech_input=command,
                task_response="\n".join(response_parts)
            )

        else:
            speak("Please specify what you'd like to search for.")
    except Exception as e:
        print("Error:", e)
        speak(f"Sorry, I encountered a general error during the search: {e}")

# === Open System Camera ===
def open_camera():
    speak("Opening camera.")
    if platform.system() == "Windows":
        subprocess.run("start microsoft.windows.camera:", shell=True)
    else:
        speak("Camera opening is supported only on Windows for now.")

# === Take Picture from Webcam ===
def take_picture():
    speak("Taking picture.")
    cap = cv2.VideoCapture(0)
    time.sleep(2)  # Let the camera warm up
    ret, frame = cap.read()
    if ret:
        filename = f"captured_image_{int(time.time())}.jpg"
        cv2.imwrite(filename, frame)
        speak("Picture taken.")
    else:
        speak("Failed to capture image.")
    cap.release()

# === Video Recording Variables ===
recording = False
video_writer = None
video_capture = None

# === Start Recording ===
def start_video_recording():
    global recording, video_writer, video_capture
    speak("Starting video recording.")
    video_capture = cv2.VideoCapture(0)
    
    if not video_capture.isOpened():
        speak("Camera could not be accessed.")
        return

    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    filename = f"recording_{int(time.time())}.avi"
    video_writer = cv2.VideoWriter(filename, fourcc, 20.0, (640, 480))
    recording = True

    def record():
        global recording
        while recording:
            ret, frame = video_capture.read()
            if ret:
                video_writer.write(frame)
            else:
                break
        video_capture.release()
        video_writer.release()
        speak("Recording stopped.")

    threading.Thread(target=record).start()

# === Stop Recording ===
def stop_video_recording():
    global recording
    if recording:
        recording = False
        speak("Stopping the video recording.")
    else:
        speak("No recording is currently active.")

#Volume Control Functions

def set_volume_level(level):
    if level % 2 != 0:
        return "Only even numbers are allowed."
    
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    volume_range = volume.GetVolumeRange()
    min_vol = volume_range[0]
    max_vol = volume_range[1]
    
    # Scale level from 0-100 to volume range
    scalar = (level / 100) * (max_vol - min_vol) + min_vol
    volume.SetMasterVolumeLevel(scalar, None)
    return f"Volume set to {level}%"

def increase_volume():
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    current = volume.GetMasterVolumeLevelScalar()
    new_volume = min(1.0, current + 0.05)
    volume.SetMasterVolumeLevelScalar(new_volume, None)
    return "Increased volume by 5%"

def decrease_volume():
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    current = volume.GetMasterVolumeLevelScalar()
    new_volume = max(0.0, current - 0.05)
    volume.SetMasterVolumeLevelScalar(new_volume, None)
    return "Decreased volume by 5%"

# Brightness Control Functions

def set_brightness_level(level):
    if level % 2 != 0:
        return "Only even numbers are allowed."
    
    sbc.set_brightness(level)
    return f"Brightness set to {level}%"

def increase_brightness():
    current = sbc.get_brightness()[0]
    new_level = min(100, current + 5)
    sbc.set_brightness(new_level)
    return "Increased brightness by 5%"

def decrease_brightness():
    current = sbc.get_brightness()[0]
    new_level = max(0, current - 5)
    sbc.set_brightness(new_level)
    return "Decreased brightness by 5%"


# play_song_on_yt   

def play_song_on_youtube(command=None):
    r = sr.Recognizer()

    try:
        if not command:
            speak("Which song would you like me to play?")
            with sr.Microphone() as source:
                audio = r.listen(source)
                command = r.recognize_google(audio).lower()
                print("Heard:", command)

        # Expected format: "play [song] by [artist]"
        if "play" in command and "by" in command:
            song = command.split("play")[1].split("by")[0].strip()
            artist = command.split("by")[1].strip()
            full_query = f"{song} by {artist}"

            speak(f"Playing {song} by {artist} on YouTube.")
            pywhatkit.playonyt(full_query)

            show_response_window(speech_input=command, task_response=f"Playing {full_query} on YouTube.")
        elif "play" in command:
            # If artist not mentioned, just play the song
            song = command.split("play")[1].strip()
            speak(f"Playing {song} on YouTube.")
            pywhatkit.playonyt(song)
            show_response_window(speech_input=command, task_response=f"Playing {song} on YouTube.")
        else:
            speak("Please say something like: play [song] by [artist].")
    except Exception as e:
        print("Error:", e)
        speak("I couldn't process your song request.")


#media control

def play_pause_video():
    pyautogui.press('k')  # toggles play/pause
    speak("Toggled play and pause.")

def next_video():
    pyautogui.hotkey('shift', 'n')
    speak("Skipping to next video.")

def previous_video():
    pyautogui.hotkey('shift', 'p')
    speak("Going back to previous video.")


#mistral 

def ask_mistral(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "mistral",
                "prompt": prompt,
                "stream": False
            }
        )
        if response.status_code == 200:
            data = response.json()
            return data.get("response", "Sorry, I couldn't understand that.")
        else:
            return "Failed to get a response from Mistral."
    except Exception as e:
        print("Mistral Error:", e)
        return "There was an error communicating with Mistral."

def ask_q5_k_m(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "mistral:Q5_K_M",
                "prompt": prompt,
                "stream": False
            }
        )
        if response.status_code == 200:
            data = response.json()
            return data.get("response", "Sorry, I couldn't understand that.")
        else:
            return "Failed to get a response from Marcus."
    except Exception as e:
        print("Marcus (Q5_K_M) Error:", e)
        return "There was an error communicating with Marcus."


# Command map


command_map = {
    # 🖥️ System Operations
    "open command prompt": open_command_prompt,
    "open notepad": open_notepad,
    "open calculator": open_calculator,
    "open control panel": open_control_panel,
    "open task manager": open_task_manager,
    "take screenshot": take_screenshot,
    # "shutdown system": shutdown,
    # "restart system": restart,
    # "log out": logout,
    "empty recycle bin": empty_recycle_bin,
   

    # 🌐 Browser
    "open google": lambda: open_url("https://www.google.com"),
    "open youtube": lambda: open_url("https://www.youtube.com"),
    "open facebook": lambda: open_url("https://www.facebook.com"),
    "open twitter": lambda: open_url("https://www.twitter.com"),
    "open instagram": lambda: open_url("https://www.instagram.com"),
    "open gmail": lambda: open_url("https://mail.google.com"),
    "open stack overflow": lambda: open_url("https://stackoverflow.com"),
    "open github": lambda: open_url("https://github.com"),
    "open linkedin": lambda: open_url("https://www.linkedin.com"),
    "open reddit": lambda: open_url("https://www.reddit.com"),

    # 📁 File Explorer
    "open downloads folder": lambda: open_folder(os.path.expanduser("~/Downloads")),
    "open documents folder": lambda: open_folder(os.path.expanduser("~/Documents")),
    "open pictures folder": lambda: open_folder(os.path.expanduser("~/Pictures")),
    "open music folder": lambda: open_folder(os.path.expanduser("~/Music")),
    "open videos folder": lambda: open_folder(os.path.expanduser("~/Videos")),

    # 🔊 Media Controls (Dummy for now)
    "pause music": lambda: speak("Pausing music."),
    "stop music": lambda: speak("Stopping music."),
    "next song": lambda: speak("Skipping to next song."),
    "previous song": lambda: speak("Going back to previous song."),

    # yt controls
    "pause the video": play_pause_video,
    "play the video": play_pause_video,
    "play the next video": next_video,
    "repeat previous video": previous_video,


    # 🕐 Time & Date
    "what's the time": tell_time,
    "what is the time": tell_time,
    "what's today’s date": tell_date,
    "what is today’s date": tell_date,
    "what day is it today": tell_day,

    # 🧠 Memory
    "remember this note": remember_note,
    "what did i tell you to remember": recall_note,
    "forget everything": forget_notes,

    # ✅ Custom Phrases
    "show me the galaxy": open_nasa,
    "let's learn coding": open_w3schools,
    "time to game": open_steam,
    "watch a movie": open_netflix,

    "open camera": open_camera,
    "take picture": take_picture,
    "start recording": start_video_recording,
    "stop recording": stop_video_recording,
    "increase the volume": increase_volume,
    "decrease the volume": decrease_volume,
    "increase the brightness": increase_brightness,
    "decrease the brightness": decrease_brightness,
    # Add more commands here as needed

   
}



last_command = None

def listen_for_commands():
    global last_command
    r = sr.Recognizer()
    r.energy_threshold = 500
    r.dynamic_energy_threshold = True
    r.pause_threshold = 1.0
    r.operation_timeout = 20

    with sr.Microphone() as source:
        while True:
            try:
                audio = r.listen(source)
                command = r.recognize_google(audio).lower()
                print("Heard:", command)

                if "arise" in command:
                    on_arise_detected()

                elif "close the window" in command:
                    close_current_window()

                elif "open camera" in command:
                    open_camera()

                elif "take picture" in command:
                    take_picture()

                elif "start recording" in command:
                    start_video_recording()

                elif "stop recording" in command:
                    stop_video_recording()

                elif "pirates in the house" in command:
                    on_emergency_shutdown()
                    break

                elif "until next time" in command:
                    on_normal_shutdown()
                    break

                elif "introduce yourself" in command:
                    introduce_yourself()

                elif "play" in command:
                    play_song_on_youtube(command)

                elif "increase the volume" in command:
                    speak(increase_volume())

                elif "decrease the volume" in command:
                    speak(decrease_volume())

                elif "increase the brightness" in command:
                    speak(increase_brightness())

                elif "decrease the brightness" in command:
                    speak(decrease_brightness())

                elif "set volume at" in command:
                    try:
                        level = [int(word) for word in command.split() if word.isdigit()][0]
                        speak(set_volume_level(level))
                    except:
                        speak("Please say a valid even number.")

                elif "set brightness at" in command:
                    try:
                        level = [int(word) for word in command.split() if word.isdigit()][0]
                        speak(set_brightness_level(level))
                    except:
                        speak("Please say a valid even number.")

                elif "tell me a joke" in command:
                    jokes = [
                        "Why don't scientists trust atoms? Because they make up everything!",
                        "What do you call a lazy kangaroo? Pouch potato!",
                        "Why did the scarecrow win an award? Because he was outstanding in his field!"
                    ]
                    joke = random.choice(jokes)
                    speak(joke)
                    show_response_window(speech_input=command, task_response=joke)

                elif "search" in command:
                    search_on_multiple_platforms(command)

                elif command == "do that again" and last_command:
                    print(f"Repeating last command: {last_command}")
                    last_command()
                    show_response_window(speech_input=command, task_response="Repeating the last command.")

                elif command in command_map:
                    command_map[command]()
                    last_command = command_map[command]
                    show_response_window(speech_input=command, task_response="Command executed.")

                else:
                    # === AI Decision Logic (Veronica or Marcus) ===
                    response = ""
                    query = command

                    if "veronica" in command:
                        query = command.replace("veronica", "").strip() or "hello"
                        raw_response = ask_mistral(query)
                    elif "marcus" in command:
                        query = command.replace("marcus", "").strip() or "hello"
                        raw_response = ask_q5_k_m(query)
                    else:
                        raw_response = ask_q5_k_m(command)

                    # === Ensure safe response string ===
                    response = raw_response if isinstance(raw_response, str) and raw_response.strip() else None

                    if response:
                        speak(response)
                        show_response_window(speech_input=command, task_response=response)
                    else:
                        fallback = "Sorry, I didn't understand that."
                        speak(fallback)
                        show_response_window(speech_input=command, task_response="Command not recognized.")

            except sr.UnknownValueError:
                continue
            except Exception as e:
                print("Error:", e)
                speak("Oops, something went wrong.")
                break



def on_arise_detected(): # (remains the same)
    show_online_status()
    play_activation_sound()
    line = random.choice(welcome_lines)
    msg_label.config(text=line)
    speak(line)

def introduce_yourself():
    """SARANE introduces itself when asked"""
    introduction = (
       "Hello!! I am SARANE—Simply A Remarkably Advanced Neural Entity. "
       "Your intelligent assistant, here to help with your daily tasks, fetch information, control smart devices, and engage in meaningful conversations."
       "I can open websites, play music, tell you the time, and much more! I'm constantly evolving, so bear with me if I slip up occasionally, "
       "Now, how can I assist you today?"
    )
    speak(introduction)

def show_online_status(): # (remains the same)
    welcome_label.pack_forget()
    dot_frame.pack_forget()
    status_label.pack_forget()
    orb_canvas.pack(pady=20)
    msg_label.pack(pady=30)
    threading.Thread(target=pulse_glow_orb, daemon=True).start()

def on_emergency_shutdown(): # (remains the same)
    speak("Emergency shutdown activated. Goodbye!")
    root.quit()
    os.kill(os.getpid(), signal.SIGINT)

def on_normal_shutdown(): # (remains the same)
    speak("Shutting down, See you again master!!")
    time.sleep(5)
    root.quit()

# GUI Setup (remains the same)
root = tk.Tk()
root.overrideredirect(1)
root.configure(bg='black')
root.wm_attributes("-transparentcolor", 'black')
root.wm_attributes("-topmost", True)

window_width = 600
window_height = 500
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2
root.geometry(f"{window_width}x{window_height}+{x}+{y}")

welcome_label = tk.Label(root, text="Welcome home, command me to ARISE", font=('tahoma', 18, 'bold'), fg="cyan", bg='black')
welcome_label.pack(pady=(30, 10))

dot_frame = tk.Frame(root, bg='black')
dot_frame.pack(pady=10)
dots = []
for i in range(4):
    dot = tk.Canvas(dot_frame, width=20, height=20, bg='black', highlightthickness=0)
    dot.create_oval(2, 2, 18, 18, fill='gray')
    dot.pack(side='left', padx=5)
    dots.append(dot)

status_label = tk.Label(root, text="Waiting for the command...", font=('tahoma', 14), fg="white", bg='black')
status_label.pack(pady=(20, 10))

orb_canvas = tk.Canvas(root, width=300, height=300, bg='black', highlightthickness=0)
orb_id = orb_canvas.create_oval(100, 100, 200, 200, fill="lightblue", outline="")

msg_label = tk.Label(root, text="", font=('tahoma', 16, 'bold'), fg='cyan', bg='black', wraplength=500, justify='center', bd=0, padx=10, pady=10)
msg_label.pack_forget()

def animate_dots(): # (remains the same)
    while True:
        for i in range(4):
            for j in range(4):
                if dots[j].winfo_exists():
                    dots[j].itemconfig(1, fill="gray" if j != i else "blue")
            time.sleep(0.5)



# Start threads (remains the same)
threading.Thread(target=animate_dots, daemon=True).start()
threading.Thread(target=listen_for_commands, daemon=True).start()

root.mainloop()



