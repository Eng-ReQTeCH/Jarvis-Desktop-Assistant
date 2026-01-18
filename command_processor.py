from tasks import (
    get_time, get_date, get_day, wikipedia_search, 
    open_notepad, open_calculator, open_browser, 
    open_youtube, tell_joke, system_info, open_spotify,
    take_screenshot 
)

class CommandProcessor:
    def __init__(self):
        """Initialize command mappings"""
        self.commands = {
            # Time & Date commands
            'time': get_time,
            'clock': get_time,
            'what time': get_time,
            'date': get_date,
            'today': get_date,
            'day': get_day,
            
            # Search commands
            'wikipedia': wikipedia_search,
            'search': wikipedia_search,
            'who is': wikipedia_search,
            'what is': wikipedia_search,
            
            # Applications
            'notepad': open_notepad,
            'notes': open_notepad,
            'calculator': open_calculator,
            'calc': open_calculator,
            'browser': open_browser,
            'google': open_browser,
            'youtube': open_youtube,
            'video': open_youtube,
            'you tube': open_youtube,
            'spotify': open_spotify,
            'screenshot': take_screenshot,
            'screen shot': take_screenshot,
            'capture': take_screenshot,
            'picture': take_screenshot,
            
            # Fun commands
            'joke': tell_joke,
            'laugh': tell_joke,
            'funny': tell_joke,
            'system': system_info,
            'info': system_info,
            
        }
        
        print("CommandProcessor initialized with", len(self.commands), "commands")

    def parse_and_execute(self, command: str) -> str:
        """
        Parse voice command and execute matching task.
        Returns response string for TTS.
        """
        if not command:
            return "I didn't hear anything. Please try again."
        
        command_lower = command.lower().strip()
        print(f"Processing command: '{command_lower}'")
        
        # Exit commands
        if any(word in command_lower for word in ['exit', 'quit', 'bye', 'stop', 'goodbye']):
            return "exit"
        
        # Greeting responses
        if any(word in command_lower for word in ['hello', 'hi', 'hey']):
            return "Hello! How can I help you today?"
        
        # Help command
        if any(word in command_lower for word in ['help', 'commands', 'what can you do']):
            return self.get_help_message()
        
        # Find matching command
        for keyword, task_func in self.commands.items():
            if keyword in command_lower:
                # Extract query for wikipedia (everything after keyword)
                if keyword in ['wikipedia', 'search', 'who is', 'what is']:
                    query = command_lower.split(keyword)[-1].strip()
                    if query:
                        return task_func(query)
                    else:
                        return f"What would you like to {keyword.replace('wikipedia', 'search')}?"
                
                # Regular commands (no parameters)
                return task_func()
        
        # No match found
        return self.get_unknown_response(command_lower)

    def get_help_message(self) -> str:
        """Return available commands"""
        help_text = "I can help with: time, date, day, wikipedia searches, notepad, calculator, browser, youtube, jokes, system info, drums, and perfume recipes."
        return help_text

    def get_unknown_response(self, command: str) -> str:
        """Handle unknown commands gracefully"""
        suggestions = []
        for keyword in self.commands.keys():
            if any(word in command for word in keyword.split()):
                suggestions.append(keyword)
        
        if suggestions:
            return f"I didn't understand '{command}'. Did you mean {', '.join(suggestions[:2])}?"
        else:
            return f"Sorry, I don't know how to '{command}'. Say 'help' for commands."

# Test the processor
if __name__ == "__main__":
    processor = CommandProcessor()
    
    test_commands = [
        "what time is it",
        "tell me the date",
        "wikipedia Python programming",
        "open notepad",
        "tell a joke",
        "open youtube",
        "what is mechatronics",
        "help",
        "exit",
        "hello there",
        "random nonsense"
    ]
    
    print("Testing CommandProcessor:")
    print("-" * 50)
    for cmd in test_commands:
        response = processor.parse_and_execute(cmd)
        print(f"Input: '{cmd}'")
        print(f"Output: {response}\n")
