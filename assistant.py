import time
import threading
from speech_handler import SpeechHandler
from command_processor import CommandProcessor

class VirtualAssistant:
    def __init__(self, model_path: str, gui_chat_log=None):
        print("Initializing Virtual Assistant...")
        
        # Initialize components
        self.speech_handler = SpeechHandler()
        self.processor = CommandProcessor()
        self.model_path = model_path
        self.gui_chat_log = gui_chat_log  # For GUI integration later
        
        # Initialize STT
        if not self.speech_handler.initialize_stt(model_path):
            raise Exception(f"Failed to load Vosk model from {model_path}")
        
        self.is_running = False
        print("Virtual Assistant ready!")

    def log_to_gui(self, message: str):
        """Safely log to GUI if available"""
        if self.gui_chat_log:
            try:    
                self.gui_chat_log.insert("end", message + "\n")
                self.gui_chat_log.see("end")
                self.gui_chat_log.update()
            except:
                pass  # GUI not available

    def run(self, stop_flag=None):
        """
        Main listening loop. Runs until stop_flag is True or 'exit' command.
        
        Args:
            stop_flag (list): [False] - mutable flag for external stopping
        """
        if stop_flag is None:
            stop_flag = [False]
            
        self.is_running = True
        self.speech_handler.speak("Jarvis assistant started. Say a command!")
        
        while self.is_running and not stop_flag[0]:
            try:
                # Listen for command
                command = self.speech_handler.listen()
                
                if not command:  # No speech detected
                    continue
                
                self.log_to_gui(f"You: {command}")
                print(f"You said: {command}")
                
                # Process command
                response = self.processor.parse_and_execute(command)
                
                # Speak response
                self.speech_handler.speak(response)
                self.log_to_gui(f"Jarvis: {response}")
                print(f"Jarvis: {response}")
                
                # Small delay to prevent overwhelming
                time.sleep(0.5)
                
            except KeyboardInterrupt:
                print("\nInterrupted by user")
                break
            except Exception as e:
                error_msg = f"Sorry, something went wrong: {str(e)}"
                self.speech_handler.speak(error_msg)
                print(error_msg)
                time.sleep(1)
        
        self.is_running = False
        self.speech_handler.speak("Assistant stopped.")
        print("Assistant stopped.")

    def stop(self):
        """Stop the assistant"""
        self.is_running = False

    def test_full_cycle(self):
        """Test the complete assistant flow"""
        test_commands = ["what time is it", "tell a joke", "wikipedia Python"]
        
        self.speech_handler.speak("Testing full cycle with 3 commands")
        time.sleep(1)
        
        for i, cmd in enumerate(test_commands, 1):
            self.speech_handler.speak(f"Test {i}: Say '{cmd}' now")
            input(f"Press Enter after speaking '{cmd}'...")
            response = self.processor.parse_and_execute(cmd)
            self.speech_handler.speak(response)

# CLI Test runner
if __name__ == "__main__":
    # YOUR MODEL PATH
    MODEL_PATH = r"models\vosk-model-small-en-us-0.15"
    
    try:
        # Create assistant
        assistant = VirtualAssistant(MODEL_PATH)
        
        print("\n=== JARVIS VOICE ASSISTANT ===")
        print("Commands: time, date, wikipedia, notepad, calculator, joke, etc.")
        print("Say 'exit', 'quit', or 'bye' to stop")
        print("Press Ctrl+C to force quit")
        print("-" * 40)
        
        # Option 1: Interactive test
        print("1) Full interactive mode (recommended)")
        print("2) Automated test cycle")
        choice = input("Choose (1 or 2): ").strip()
        
        if choice == "2":
            assistant.test_full_cycle()
        else:
            # Option 1: Full voice interactive mode
            stop_flag = [False]
            assistant.run(stop_flag)
            
    except Exception as e:
        print(f"Failed to start assistant: {e}")
        print("Check model path and try again")
