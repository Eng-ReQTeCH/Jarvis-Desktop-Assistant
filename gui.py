# gui.py
"""
Complete Tkinter GUI for Jarvis Voice Assistant.
Integrates with existing VirtualAssistant class using threading.
"""

import tkinter as tk
from tkinter import scrolledtext, ttk
import threading
import datetime
from assistant import VirtualAssistant

class AssistantGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Jarvis Voice Assistant")
        self.root.geometry("700x600")
        self.root.configure(bg="#1a1a1a")
        
        # Assistant components
        self.assistant = None
        self.stop_flag = [False]
        self.listening_thread = None
        
        self.setup_gui()
        
    def setup_gui(self):
        """Create all GUI elements"""
        # Title
        title_label = tk.Label(
            self.root, 
            text="🤖 JARVIS Voice Assistant", 
            font=("Arial", 20, "bold"),
            bg="#1a1a1a", 
            fg="#00ff88"
        )
        title_label.pack(pady=20)
        
        # Control frame
        control_frame = tk.Frame(self.root, bg="#1a1a1a")
        control_frame.pack(pady=10)
        
        # Status label
        self.status_label = tk.Label(
            control_frame,
            text="Ready to start",
            font=("Arial", 12),
            bg="#1a1a1a",
            fg="#ffffff"
        )
        self.status_label.pack()
        
        # Buttons frame
        btn_frame = tk.Frame(control_frame, bg="#1a1a1a")
        btn_frame.pack(pady=10)
        
        # Start button
        self.start_btn = tk.Button(
            btn_frame,
            text="🎤 Start Listening",
            command=self.start_listening,
            bg="#00ff88",
            fg="black",
            font=("Arial", 12, "bold"),
            width=15,
            relief="flat",
            padx=20
        )
        self.start_btn.pack(side=tk.LEFT, padx=5)
        
        # Stop button
        self.stop_btn = tk.Button(
            btn_frame,
            text="⏹️ Stop",
            command=self.stop_assistant,
            bg="#ff4444",
            fg="white",
            font=("Arial", 12, "bold"),
            width=12,
            relief="flat",
            padx=20,
            state="disabled"
        )
        self.stop_btn.pack(side=tk.LEFT, padx=5)
        
        # Text input fallback
        input_frame = tk.Frame(self.root, bg="#1a1a1a")
        input_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(input_frame, text="Type command:", bg="#1a1a1a", fg="#00ff88", 
                font=("Arial", 10)).pack(anchor="w")
        
        self.text_entry = tk.Entry(input_frame, font=("Arial", 12), bg="#2d2d2d", 
                                  fg="white", insertbackground="white")
        self.text_entry.pack(fill="x", pady=(5,10))
        self.text_entry.bind("<Return>", self.on_text_command)
        
        # Chat log
        self.chat_log = scrolledtext.ScrolledText(
            self.root,
            height=20,
            bg="#0d1117",
            fg="#c9d1d9",
            font=("Consolas", 11),
            insertbackground="white",
            state="disabled"
        )
        self.chat_log.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Welcome message
        self.log_message("🤖 Jarvis Voice Assistant ready!\nCommands: time, date, wikipedia, calculator, joke, etc.\nSay 'help' for full list.\n")
    
    def log_message(self, message):
        """Add message to chat log with timestamp"""
        self.chat_log.config(state="normal")
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.chat_log.insert("end", f"[{timestamp}] {message}")
        self.chat_log.see("end")
        self.chat_log.config(state="disabled")
        self.root.update()
    
    def start_listening(self):
        """Start voice assistant in separate thread"""
        try:
            MODEL_PATH = r"models\vosk-model-small-en-us-0.15"
            self.assistant = VirtualAssistant(MODEL_PATH, self.chat_log)
            
            self.stop_flag[0] = False
            self.listening_thread = threading.Thread(
                target=self.assistant.run, 
                args=(self.stop_flag,)
            )
            self.listening_thread.daemon = True
            self.listening_thread.start()
            
            # Update UI
            self.start_btn.config(state="disabled")
            self.stop_btn.config(state="normal")
            self.status_label.config(text="🟢 Listening... (say 'exit' to stop)", fg="#00ff88")
            self.log_message("🎤 Voice listening started!")
            
        except Exception as e:
            self.log_message(f"❌ Error starting: {str(e)}")
    
    def stop_assistant(self):
        """Stop voice assistant"""
        self.stop_flag[0] = True
        if self.assistant:
            self.assistant.stop()
        
        # Update UI
        self.start_btn.config(state="normal")
        self.stop_btn.config(state="disabled")
        self.status_label.config(text="🔴 Stopped", fg="#ff4444")
        self.log_message("⏹️ Voice listening stopped")
    
    def on_text_command(self, event=None):
        """Handle typed commands"""
        command = self.text_entry.get().strip()
        if command and self.assistant:
            self.log_message(f"💬 You typed: {command}")
            response = self.assistant.processor.parse_and_execute(command)
            self.assistant.speech_handler.speak(response)
            self.log_message(f"🤖 Jarvis: {response}")
        
        self.text_entry.delete(0, "end")

def main():
    root = tk.Tk()
    app = AssistantGUI(root)
    
    # Handle window close
    def on_closing():
        app.stop_assistant()
        root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()

if __name__ == "__main__":
    main()
