import customtkinter as ctk
import sys
import traceback
import re
import tkinter.filedialog as filedialog

import ceaser_1
import rail_fence
import reverse
import rot13
import transposition
import vegenere

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Font constants
FONT_TITLE = ("Segoe UI", 28, "bold")
FONT_HEADER = ("Segoe UI", 16, "bold")
FONT_BODY = ("Segoe UI", 14)
FONT_MONO = ("Consolas", 14)
GLOW_COLOR = "#00FFFF"
GLASS_BG = "#1A1A1D"

class CipherDashboard(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("CYBER//SEC - Classic Ciphers")
        self.geometry("1000x800")
        
        # Grid layout (2 rows, 2 columns)
        # Row 0: Main content
        # Row 1: Status Bar
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # State
        self.current_cipher = "Caesar"

        # --- Sidebar ---
        self.sidebar_frame = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color="#111111")
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew", rowspan=2)
        self.sidebar_frame.grid_rowconfigure(8, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="CYBER//SEC\nClassic Ciphers", font=("Segoe UI", 20, "bold"), text_color=GLOW_COLOR)
        self.logo_label.grid(row=0, column=0, padx=20, pady=(30, 40))

        self.buttons = {}
        ciphers = ["Caesar", "Rail Fence", "Reverse", "ROT13", "Transposition", "Vigenère"]
        
        for i, cipher in enumerate(ciphers):
            btn = ctk.CTkButton(self.sidebar_frame, text=cipher, font=FONT_HEADER,
                                fg_color="transparent", text_color=("gray10", "gray90"), hover_color="#222222",
                                anchor="w", command=lambda c=cipher: self.select_cipher(c))
            btn.grid(row=i+1, column=0, padx=20, pady=10, sticky="ew")
            self.buttons[cipher] = btn

        # --- Main Content Area ---
        self.main_frame = ctk.CTkFrame(self, corner_radius=0, fg_color="transparent")
        self.main_frame.grid(row=0, column=1, sticky="nsew", padx=30, pady=(30, 10))
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(2, weight=1) # Input Zone
        self.main_frame.grid_rowconfigure(4, weight=1) # Output Zone

        # Top Section (The Educator)
        self.header_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.header_frame.grid(row=0, column=0, sticky="ew", pady=(0, 20))
        self.header_frame.grid_columnconfigure(2, weight=1)

        self.title_label = ctk.CTkLabel(self.header_frame, text="Caesar Cipher", font=FONT_TITLE)
        self.title_label.grid(row=0, column=0, sticky="w", padx=(0, 15))

        self.badge_label = ctk.CTkLabel(self.header_frame, text="Level: Simple", font=("Segoe UI", 12, "bold"), 
                                        fg_color="#006600", text_color="white", corner_radius=8, padx=10, pady=2)
        self.badge_label.grid(row=0, column=1, sticky="w")

        self.explanation_box = ctk.CTkTextbox(self.main_frame, height=70, wrap="word", font=FONT_BODY, fg_color="transparent", text_color="#AAAAAA")
        self.explanation_box.grid(row=1, column=0, sticky="ew", pady=(0, 30))
        self.explanation_box.insert("0.0", "Explanation goes here.")
        self.explanation_box.configure(state="disabled")

        # --- Input Security Zone ---
        self.input_zone = ctk.CTkFrame(self.main_frame, fg_color=GLASS_BG, border_color=GLOW_COLOR, border_width=1, corner_radius=8)
        self.input_zone.grid(row=2, column=0, sticky="nsew", pady=(0, 20))
        self.input_zone.grid_columnconfigure(0, weight=1)
        self.input_zone.grid_rowconfigure(1, weight=1)

        # Header
        self.input_header_frame = ctk.CTkFrame(self.input_zone, fg_color="transparent")
        self.input_header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=(15, 5))
        self.input_header_frame.grid_columnconfigure(0, weight=1)
        self.input_header_frame.grid_columnconfigure(2, weight=0)

        self.input_label = ctk.CTkLabel(self.input_header_frame, text="INPUT SECURITY ZONE", font=FONT_HEADER, text_color=GLOW_COLOR)
        self.input_label.grid(row=0, column=0, sticky="w")
        
        self.btn_clear = ctk.CTkButton(self.input_header_frame, text="Clear", width=60, height=24, font=FONT_BODY, fg_color="#333333", hover_color="#555555", command=self.clear_input)
        self.btn_clear.grid(row=0, column=1, sticky="e")

        self.btn_upload = ctk.CTkButton(self.input_header_frame, text="Upload .txt", width=100, height=24, font=FONT_BODY, fg_color="#333333", hover_color="#555555", command=self.upload_text_file)
        self.btn_upload.grid(row=0, column=2, sticky="e", padx=(10, 0))
        
        self.input_box = ctk.CTkTextbox(self.input_zone, font=FONT_MONO, fg_color="#0A0A0A", border_color="#333333", border_width=1)
        self.input_box.grid(row=1, column=0, sticky="nsew", padx=20, pady=(5, 15))

        # Dynamic Key Section inside Input Zone
        self.key_frame = ctk.CTkFrame(self.input_zone, fg_color="transparent")
        self.key_frame.grid(row=2, column=0, sticky="ew", padx=20, pady=(0, 15))
        self.key_frame.grid_columnconfigure(1, weight=1)

        self.key_label = ctk.CTkLabel(self.key_frame, text="Secret Key:", font=FONT_BODY)
        self.key_label.grid(row=0, column=0, sticky="w", padx=(0, 15))

        self.key_entry = ctk.CTkEntry(self.key_frame, placeholder_text="Shift Value (Integer)", font=FONT_MONO, height=35)
        self.key_entry.grid(row=0, column=1, sticky="ew")

        # Action Row (Between Zones)
        self.action_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.action_frame.grid(row=3, column=0, sticky="ew", pady=(0, 20))
        self.action_frame.grid_columnconfigure((0, 1), weight=1)

        self.btn_encrypt = ctk.CTkButton(self.action_frame, text="ENCRYPT >>", font=("Segoe UI", 16, "bold"), 
                                         height=45, fg_color="#0066CC", hover_color="#0088FF", 
                                         command=lambda: self.process_cipher_with_delay("encrypt"))
        self.btn_encrypt.grid(row=0, column=0, padx=(0, 15), sticky="ew")

        self.btn_decrypt = ctk.CTkButton(self.action_frame, text="<< DECRYPT", font=("Segoe UI", 16, "bold"), 
                                         height=45, fg_color="#660066", hover_color="#880088", 
                                         command=lambda: self.process_cipher_with_delay("decrypt"))
        self.btn_decrypt.grid(row=0, column=1, padx=(15, 0), sticky="ew")

        # --- Output Security Zone ---
        self.output_zone = ctk.CTkFrame(self.main_frame, fg_color=GLASS_BG, border_color=GLOW_COLOR, border_width=1, corner_radius=8)
        self.output_zone.grid(row=4, column=0, sticky="nsew", pady=(0, 10))
        self.output_zone.grid_columnconfigure(0, weight=1)
        self.output_zone.grid_rowconfigure(1, weight=1)

        self.output_header_frame = ctk.CTkFrame(self.output_zone, fg_color="transparent")
        self.output_header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=(15, 5))
        self.output_header_frame.grid_columnconfigure(0, weight=1)
        self.output_header_frame.grid_columnconfigure(2, weight=0)

        self.output_label = ctk.CTkLabel(self.output_header_frame, text="OUTPUT SECURITY ZONE", font=FONT_HEADER, text_color=GLOW_COLOR)
        self.output_label.grid(row=0, column=0, sticky="w")

        self.btn_use_result = ctk.CTkButton(self.output_header_frame, text="Use Result as Input", width=120, height=24, font=FONT_BODY, fg_color="#333333", hover_color="#555555", command=self.use_result_as_input)
        self.btn_use_result.grid(row=0, column=1, sticky="e")

        self.btn_save_output = ctk.CTkButton(self.output_header_frame, text="Save Output", width=100, height=24, font=FONT_BODY, fg_color="#333333", hover_color="#555555", command=self.save_output_to_file)
        self.btn_save_output.grid(row=0, column=2, sticky="e", padx=(10, 0))

        self.output_box = ctk.CTkTextbox(self.output_zone, font=FONT_MONO, fg_color="#0A0A0A", border_color="#333333", border_width=1, text_color="#00FF00")
        self.output_box.grid(row=1, column=0, sticky="nsew", padx=20, pady=(5, 15))
        self.output_box.configure(state="disabled")

        # --- Status Bar ---
        self.status_bar = ctk.CTkLabel(self, text="System Ready.", anchor="w", font=FONT_BODY, fg_color="#111111", padx=20, pady=5)
        self.status_bar.grid(row=1, column=0, columnspan=2, sticky="ew")

        # Initialize UI state
        self.select_cipher("Caesar")

    def clear_input(self):
        self.input_box.delete("0.0", "end")

    def upload_text_file(self):
        file_path = filedialog.askopenfilename(
            title="Open Text File",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")],
            defaultextension=".txt"
        )
        if not file_path:
            return
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                content = file.read()
            self.input_box.delete("0.0", "end")
            self.input_box.insert("0.0", content)
            self.status_bar.configure(text=f"Loaded file: {file_path.split('\\')[-1]}", text_color="#00FF00")
        except Exception as e:
            self.set_output(f"[ERROR] Failed to load file:\n{e}", is_error=True)
            self.status_bar.configure(text="Error: File load failed", text_color="#FF4444")

    def save_output_to_file(self):
        output_text = self.output_box.get("0.0", "end").strip()
        if not output_text:
            self.set_output("No output available to save.", warning=True)
            self.status_bar.configure(text="Warning: No output to save", text_color="#FFAA00")
            return

        file_path = filedialog.asksaveasfilename(
            title="Save Output to Text File",
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )
        if not file_path:
            return
        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write(output_text)
            self.status_bar.configure(text=f"Saved output to: {file_path.split('\\')[-1]}", text_color="#00FF00")
        except Exception as e:
            self.set_output(f"[ERROR] Failed to save file:\n{e}", is_error=True)
            self.status_bar.configure(text="Error: File save failed", text_color="#FF4444")

    def use_result_as_input(self):
        result_text = self.output_box.get("0.0", "end").strip()
        if result_text.startswith("[ERROR]") or result_text.startswith("[SYSTEM ERROR]"):
            return
            
        result_text = re.sub(r'^\[.*?\]\s*', '', result_text).strip()
        
        if result_text:
            self.input_box.delete("0.0", "end")
            self.input_box.insert("0.0", result_text)

    def set_output(self, text, is_error=False, warning=False):
        self.output_box.configure(state="normal")
        self.output_box.delete("0.0", "end")
        self.output_box.insert("0.0", text)
        if warning:
            self.output_box.configure(text_color="#FFAA00")
        elif is_error:
            self.output_box.configure(text_color="#FF4444")
        else:
            self.output_box.configure(text_color="#00FF00")
        self.output_box.configure(state="disabled")

    def select_cipher(self, cipher_name):
        self.current_cipher = cipher_name
        self.title_label.configure(text=f"{cipher_name} Cipher")
        self.status_bar.configure(text=f"System Ready: {cipher_name} Loaded", text_color="white")

        # Update button styles
        for name, btn in self.buttons.items():
            if name == cipher_name:
                btn.configure(fg_color="#333333")
                # Highlight active button with a thin border
                btn.configure(border_color=GLOW_COLOR, border_width=1)
            else:
                btn.configure(fg_color="transparent", border_width=0)

        # Clear inputs/outputs
        self.output_box.configure(state="normal")
        self.output_box.delete("0.0", "end")
        self.output_box.configure(state="disabled")

        # Configuration dictionary
        config = {
            "Caesar": {
                "desc": "The Caesar cipher is one of the simplest and most widely known encryption techniques. It is a substitution cipher in which each letter in the plaintext is replaced by a letter some fixed number of positions down the alphabet.",
                "placeholder": "Shift Value (Integer)",
                "key_state": "normal",
                "level": "Simple",
                "level_color": "#008800"
            },
            "Rail Fence": {
                "desc": "The rail fence cipher is a form of transposition cipher. The plaintext is written downwards and diagonally on successive 'rails' of an imaginary fence, then reading off each row.",
                "placeholder": "Number of Rails (Integer)",
                "key_state": "normal",
                "level": "Intermediate",
                "level_color": "#CC6600"
            },
            "Reverse": {
                "desc": "The reverse cipher simply reverses the entire string. It is a very weak cipher because it doesn't use a key, but it helps demonstrate the concept of changing the data structure.",
                "placeholder": "Key Not Required",
                "key_state": "disabled",
                "level": "Simple",
                "level_color": "#008800"
            },
            "ROT13": {
                "desc": "ROT13 ('rotate by 13 places') is a simple letter substitution cipher that replaces a letter with the 13th letter after it in the alphabet. It is its own inverse.",
                "placeholder": "Key Not Required",
                "key_state": "disabled",
                "level": "Simple",
                "level_color": "#008800"
            },
            "Transposition": {
                "desc": "A columnar transposition cipher involves writing the plaintext out in rows, and then reading the ciphertext off in columns one by one, according to the order of a key (e.g., '3214' or 'ab12').",
                "placeholder": "Alphanumeric Key (e.g., ab12)",
                "key_state": "normal",
                "level": "Advanced",
                "level_color": "#CC0000"
            },
            "Vigenère": {
                "desc": "The Vigenère cipher is a method of encrypting alphabetic text by using a series of interwoven Caesar ciphers, based on the letters of a keyword. It is a polyalphabetic substitution.",
                "placeholder": "Keyword (String)",
                "key_state": "normal",
                "level": "Intermediate",
                "level_color": "#CC6600"
            }
        }

        # Apply config
        c_conf = config[cipher_name]
        
        self.explanation_box.configure(state="normal")
        self.explanation_box.delete("0.0", "end")
        self.explanation_box.insert("0.0", c_conf["desc"])
        self.explanation_box.configure(state="disabled")

        self.key_entry.configure(state="normal")
        self.key_entry.delete(0, "end")
        self.key_entry.configure(placeholder_text=c_conf["placeholder"])
        self.key_entry.configure(state=c_conf["key_state"])

        self.badge_label.configure(text=f"Level: {c_conf['level']}", fg_color=c_conf["level_color"])

    def process_cipher_with_delay(self, mode):
        # UI pulse effect
        self.status_bar.configure(text=f"Processing... ({mode.upper()})", text_color="#FFAA00")
        self.btn_encrypt.configure(state="disabled")
        self.btn_decrypt.configure(state="disabled")
        
        # Artificial delay for premium feel
        self.after(500, self.run_cipher, mode)

    def run_cipher(self, mode):
        # Reset buttons
        self.btn_encrypt.configure(state="normal")
        self.btn_decrypt.configure(state="normal")

        text = self.input_box.get("0.0", "end").strip()
        text = re.sub(r'^\[.*?\]\s*', '', text).strip()
        
        if not text:
            self.set_output("Please provide valid text to process.", warning=True)
            self.status_bar.configure(text=f"Warning: Text Required", text_color="#FFAA00")
            return

        key_str = self.key_entry.get().strip()

        if self.current_cipher not in ["Reverse", "ROT13"] and not key_str:
            self.set_output("Please enter a key to proceed.", warning=True)
            self.status_bar.configure(text=f"Warning: Key Required", text_color="#FFAA00")
            return

        try:
            result = ""
            if self.current_cipher == "Caesar":
                shift = int(key_str)
                if mode == "encrypt":
                    result = ceaser_1.encrypt_text(text, shift)
                else:
                    result = ceaser_1.decrypt_text(text, shift)
                    
            elif self.current_cipher == "Rail Fence":
                rails = int(key_str)
                if rails < 2:
                    raise ValueError("Number of rails must be at least 2.")
                if mode == "encrypt":
                    result = rail_fence.encode(text, rails)
                else:
                    result = rail_fence.decode(text, rails)
                    
            elif self.current_cipher == "Reverse":
                if mode == "encrypt":
                    result = reverse.encrypt_reverse(text)
                else:
                    result = reverse.decrypt_reverse(text)
                    
            elif self.current_cipher == "ROT13":
                if mode == "encrypt":
                    result = rot13.rot13_encrypt(text)
                else:
                    result = rot13.rot13_decrypt(text)
                    
            elif self.current_cipher == "Transposition":
                key_str = str(key_str) # Ensure string
                if not key_str.isalnum():
                    raise ValueError("Key must contain only letters and numbers.")
                # Ensure unique characters for transposition key
                if len(set(key_str)) != len(key_str):
                     raise ValueError("Key must contain unique characters for transposition.")
                if mode == "encrypt":
                    result = transposition.encrypt_transposition(text, key_str)
                else:
                    result = transposition.decrypt_transposition(text, key_str)
                    
            elif self.current_cipher == "Vigenère":
                key_str = str(key_str) # Ensure string
                if not key_str:
                    raise ValueError("Keyword cannot be empty.")
                if not key_str.isalpha():
                    raise ValueError("Keyword must contain only alphabetic characters.")
                if mode == "encrypt":
                    result = vegenere.encrypt_vigenere(text, key_str)
                else:
                    result = vegenere.decrypt_vigenere(text, key_str)

            # Success
            prefix = "[ENCRYPTED] " if mode == "encrypt" else "[DECRYPTED] "
            self.set_output(f"{prefix}\n{result}")
            self.status_bar.configure(text=f"Success: {mode.capitalize()}ion Complete.", text_color="#00FF00")

        except ValueError as ve:
            self.set_output(f"[ERROR] Invalid Key Type:\n{str(ve)}", is_error=True)
            self.status_bar.configure(text=f"Error: Invalid Key Type", text_color="#FF4444")
        except Exception as e:
            self.set_output(f"[SYSTEM ERROR]\n{str(e)}\n{traceback.format_exc()}", is_error=True)
            self.status_bar.configure(text=f"Error: System Error Occurred", text_color="#FF4444")

if __name__ == "__main__":
    app = CipherDashboard()
    app.mainloop()
