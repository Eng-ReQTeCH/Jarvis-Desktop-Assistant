import datetime
import os
import subprocess
import sys
import webbrowser
import wikipedia
from PIL import ImageGrab

def get_time() -> str:
    """Get current time in 12-hour format"""
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    return f"The current time is {current_time}"

def get_date() -> str:
    """Get current date in readable format"""
    current_date = datetime.datetime.now().strftime("%B %d, %Y")
    return f"Today's date is {current_date}"

def get_day() -> str:
    """Get current day of the week"""
    current_day = datetime.datetime.now().strftime("%A")
    return f"Today is {current_day}"

def wikipedia_search(query: str) -> str:
    """Search Wikipedia for summary (first 2 sentences)"""
    try:
        wikipedia.set_lang("en")
        summary = wikipedia.summary(query, sentences=2)
        return f"Here's what I found: {summary}"
    except wikipedia.exceptions.DisambiguationError as e:
        return f"Wikipedia has multiple results for {query}. Try being more specific."
    except wikipedia.exceptions.PageError:
        return f"Sorry, no Wikipedia page found for {query}"
    except Exception:
        return "Wikipedia search failed. Check your internet connection."

def open_notepad() -> str:
    """Open Windows Notepad"""
    try:
        if os.name == 'nt':  # Windows
            os.startfile('notepad.exe')
        else:
            subprocess.run(['gedit'])  # Linux alternative
        return "Opening Notepad"
    except Exception:
        return "Failed to open Notepad"

def open_calculator() -> str:
    """Open Windows Calculator"""
    try:
        if os.name == 'nt':  # Windows
            os.startfile('calc.exe')
        else:
            subprocess.run(['gnome-calculator'])  # Linux alternative
        return "Opening Calculator"
    except Exception:
        return "Failed to open Calculator"

def open_browser() -> str:
    """Open default web browser"""
    try:
        webbrowser.open('https://www.google.com')
        return "Opening your web browser"
    except Exception:
        return "Failed to open browser"

def open_youtube() -> str:
    """Open YouTube"""
    try:
        webbrowser.open('https://www.youtube.com')
        return "Opening YouTube"
    except Exception:
        return "Failed to open YouTube"

def tell_joke() -> str:
    """Tell a simple joke"""
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? He was outstanding in his field!",
        "Why don't eggs tell jokes? They'd crack each other up!"
    ]
    import random
    return random.choice(jokes)

def system_info() -> str:
    """Basic system information"""
    try:
        username = os.getenv('USERNAME', 'User')
        python_version = sys.version.split()[0]
        return f"You're running Python {python_version} on {os.name}. Hello {username}!"
    except Exception:
        return "Could not retrieve system info"

def open_spotify() -> str:
    """Launch Spotify application"""
    try:
        os.startfile('spotify')
        return "Opening Spotify!"
    except:
        return "Could not open Spotify. Are you sure it's installed?"
from PIL import ImageGrab
import os
from datetime import datetime

def take_screenshot() -> str:
    """Take screenshot and save with timestamp"""
    try:
        # Generate unique filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        filepath = os.path.join(os.path.expanduser("~/Desktop"), filename)
        
        # Capture screen
        screenshot = ImageGrab.grab()
        screenshot.save(filepath)
        
        return f"Screenshot saved to Desktop as {filename}"
    except Exception as e:
        return f"Screenshot failed: {str(e)}"



# Test all functions
if __name__ == "__main__":
    print("Testing all task functions:")
    print("-" * 40)
    print(get_time())
    print(get_date())
    print(get_day())
    print(wikipedia_search("Python programming"))
    print(tell_joke())
    print(system_info())
    print("-" * 40)
    print("Note: Browser/Notepad functions won't actually open during test")
