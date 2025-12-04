import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog

# Import encryption functions from your files
try:
    from playfair import playfair
except ImportError:
    def playfair(key, message, encrypt=True):
        return "Playfair module not found"

try:
    from autoKey import autokey_encrypt, autokey_decrypt
except ImportError:
    def autokey_encrypt(plaintext, key):
        return "AutoKey module not found"
    def autokey_decrypt(ciphertext, key):
        return "AutoKey module not found"

try:
    from rail_fenceENc import rail_fence_encrypt, rail_fence_decrypt
except ImportError:
    def rail_fence_encrypt(text, rails):
        return "Rail Fence module not found"
    def rail_fence_decrypt(ciphertext, rails):
        return "Rail Fence module not found"

try:
    from casearENc import Enc_caesar
except ImportError:
    def Enc_caesar(plaintext, k):
        return "Caesar module not found"

try:
    from vignereENc import create_key, cipherText
except ImportError:
    def create_key(plaintext, key):
        return ""
    def cipherText(plaintext, n_key):
        return "Vigenère module not found"

# Import DES encryption
try:
    from desEnc import des_encrypt, des_decrypt
except ImportError:
    def des_encrypt(plaintext, key):
        return "DES module not found. Please create desENc.py file"
    def des_decrypt(ciphertext, key):
        return "DES module not found. Please create desENc.py file"

# Caesar decryption function
def Dec_caesar(ciphertext, k):
    """Decrypt Caesar cipher"""
    plaintext = ""
    for i in range(len(ciphertext)):
        ch = ciphertext[i]
        if ch == " ":
            plaintext += " "
        else:
            # Handle both uppercase and lowercase
            if 'A' <= ch <= 'Z':
                plaintext += chr((ord(ch) - k - 65) % 26 + 65)
            else:
                plaintext += chr((ord(ch) - k - 97) % 26 + 97)
    return plaintext

# Vigenère decryption function
def decrypt_vigenere(ciphertext, key):
    """Decrypt Vigenère cipher"""
    key = create_key(ciphertext, key)
    plaintext = ""
    for i in range(len(ciphertext)):
        plaintext += chr((ord(ciphertext[i]) - ord(key[i]) + 26) % 26 + 65)
    return plaintext

class SimpleCryptoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Encryption Tool - With DES")
        self.root.geometry("1000x700")
        
        # Set minimum size
        self.root.minsize(900, 650)
        
        # Colors
        self.bg_color = "#f0f8ff"
        self.button_color = "#4a86e8"
        self.text_bg = "#ffffff"
        
        self.root.configure(bg=self.bg_color)
        self.create_widgets()
    
    def create_widgets(self):
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(main_frame, 
                              text="🔐 Encryption Tool - With DES",
                              font=("Arial", 24, "bold"),
                              bg=self.bg_color)
        title_label.pack(pady=(0, 20))
        
        # Algorithm selection - Now in 2 rows
        selection_frame = tk.LabelFrame(main_frame, 
                                       text="Select Algorithm",
                                       font=("Arial", 12, "bold"),
                                       bg=self.bg_color,
                                       padx=15,
                                       pady=10)
        selection_frame.pack(fill="x", pady=(0, 20))
        
        # Algorithm radio buttons
        self.algo_var = tk.StringVar(value="Caesar")
        
        algorithms = [
            ("Caesar Cipher", "Caesar"),
            ("Playfair Cipher", "Playfair"),
            ("Vigenère Cipher", "Vigenère"),
            ("AutoKey Cipher", "AutoKey"),
            ("Rail Fence Cipher", "Rail Fence"),
            ("DES Encryption", "DES")
        ]
        
        # Create algorithm buttons in 2 rows (3 per row)
        for i, (text, value) in enumerate(algorithms):
            row = i // 3  # 0 or 1 for row
            col = i % 3   # 0, 1, or 2 for column
            
            frame = tk.Frame(selection_frame, bg=self.bg_color)
            frame.grid(row=row, column=col, padx=10, pady=5, sticky="w")
            
            rb = tk.Radiobutton(frame, 
                               text=text,
                               variable=self.algo_var,
                               value=value,
                               font=("Arial", 10),
                               bg=self.bg_color,
                               command=self.on_algorithm_change)
            rb.pack()
        
        # Input area
        input_frame = tk.Frame(main_frame, bg=self.bg_color)
        input_frame.pack(fill="both", expand=True, pady=(0, 15))
        
        # Input text
        tk.Label(input_frame, 
                text="Input Text:",
                font=("Arial", 12, "bold"),
                bg=self.bg_color).pack(anchor="w", pady=(0, 5))
        
        self.input_text = scrolledtext.ScrolledText(input_frame,
                                                   height=8,
                                                   font=("Courier", 11),
                                                   bg=self.text_bg,
                                                   relief="solid",
                                                   borderwidth=1)
        self.input_text.pack(fill="both", expand=True)
        
        # Control panel
        control_frame = tk.Frame(main_frame, bg=self.bg_color)
        control_frame.pack(fill="x", pady=15)
        
        # Key input
        tk.Label(control_frame,
                text="Key:",
                font=("Arial", 11, "bold"),
                bg=self.bg_color).grid(row=0, column=0, padx=(0, 10), sticky="w")
        
        self.key_entry = tk.Entry(control_frame,
                                 font=("Arial", 11),
                                 width=30,
                                 relief="solid",
                                 borderwidth=1)
        self.key_entry.grid(row=0, column=1, padx=(0, 20))
        
        # Key info label
        self.key_info = tk.Label(control_frame,
                                text="",
                                font=("Arial", 9),
                                fg="blue",
                                bg=self.bg_color)
        self.key_info.grid(row=0, column=2, padx=10, sticky="w")
        
        # Buttons
        button_frame = tk.Frame(main_frame, bg=self.bg_color)
        button_frame.pack(fill="x", pady=10)
        
        # Create buttons with consistent styling
        button_style = {
            "font": ("Arial", 11, "bold"),
            "width": 12,
            "height": 1,
            "relief": "raised",
            "bd": 2
        }
        
        self.encrypt_btn = tk.Button(button_frame,
                                    text="🔒 Encrypt",
                                    command=self.encrypt,
                                    bg="#4CAF50",
                                    fg="white",
                                    **button_style)
        self.encrypt_btn.pack(side="left", padx=5)
        
        self.decrypt_btn = tk.Button(button_frame,
                                    text="🔓 Decrypt",
                                    command=self.decrypt,
                                    bg="#2196F3",
                                    fg="white",
                                    **button_style)
        self.decrypt_btn.pack(side="left", padx=5)
        
        self.clear_btn = tk.Button(button_frame,
                                  text="🗑️ Clear",
                                  command=self.clear_all,
                                  bg="#f44336",
                                  fg="white",
                                  **button_style)
        self.clear_btn.pack(side="left", padx=5)
        
        self.copy_btn = tk.Button(button_frame,
                                 text="📋 Copy",
                                 command=self.copy_output,
                                 bg="#FF9800",
                                 fg="white",
                                 **button_style)
        self.copy_btn.pack(side="left", padx=5)
        
        # Output area
        output_frame = tk.Frame(main_frame, bg=self.bg_color)
        output_frame.pack(fill="both", expand=True)
        
        tk.Label(output_frame,
                text="Output Text:",
                font=("Arial", 12, "bold"),
                bg=self.bg_color).pack(anchor="w", pady=(0, 5))
        
        self.output_text = scrolledtext.ScrolledText(output_frame,
                                                    height=8,
                                                    font=("Courier", 11),
                                                    bg=self.text_bg,
                                                    relief="solid",
                                                    borderwidth=1)
        self.output_text.pack(fill="both", expand=True)
        
        # Status bar
        self.status_bar = tk.Label(self.root,
                                  text="Ready - Select an algorithm and enter text",
                                  bd=1,
                                  relief="sunken",
                                  anchor="w",
                                  font=("Arial", 10),
                                  bg="#e0e0e0")
        self.status_bar.pack(side="bottom", fill="x")
        
        # Set initial algorithm options
        self.on_algorithm_change()
        
        # Load sample text
        self.load_sample_text()
    
    def on_algorithm_change(self):
        """Update UI based on selected algorithm"""
        algorithm = self.algo_var.get()
        
        # Set default key based on algorithm
        default_keys = {
            "Caesar": "3",
            "Playfair": "MONARCHY",
            "Vigenère": "KEY",
            "AutoKey": "SECRET",
            "Rail Fence": "3",
            "DES": "SECRETKEY"  # DES needs 8+ characters
        }
        
        # Set key info message
        key_info_messages = {
            "Caesar": "Enter number (1-25)",
            "Playfair": "Enter any text key",
            "Vigenère": "Enter text key",
            "AutoKey": "Enter text key",
            "Rail Fence": "Enter number of rails (2-10)",
            "DES": "Enter 8+ character key (e.g., SECRETKEY)"
        }
        
        # Update key entry field
        if algorithm in default_keys:
            self.key_entry.delete(0, tk.END)
            self.key_entry.insert(0, default_keys[algorithm])
        
        # Update key info label
        self.key_info.config(text=key_info_messages.get(algorithm, ""))
        
        # Update status bar
        self.status_bar.config(text=f"Selected: {algorithm} Cipher")
    
    def encrypt(self):
        """Encrypt the input text"""
        try:
            # Get input values
            text = self.input_text.get("1.0", tk.END).strip()
            key = self.key_entry.get().strip()
            algorithm = self.algo_var.get()
            
            if not text:
                messagebox.showwarning("Warning", "Please enter text to encrypt")
                return
            
            if not key:
                messagebox.showwarning("Warning", "Please enter a key")
                return
            
            result = ""
            
            # Process based on algorithm
            if algorithm == "Caesar":
                try:
                    shift = int(key)
                    if not 1 <= shift <= 25:
                        messagebox.showerror("Error", "Shift must be between 1 and 25")
                        return
                    
                    # Convert to lowercase for Caesar encryption
                    text_lower = text.lower()
                    result = Enc_caesar(text_lower, shift).upper()
                    
                except ValueError:
                    messagebox.showerror("Error", "Key must be a number for Caesar cipher")
                    return
            
            elif algorithm == "Playfair":
                result = playfair(key, text, encrypt=True)
            
            elif algorithm == "Vigenère":
                # Convert to uppercase for Vigenère
                text_upper = text.upper().replace(" ", "")
                n_key = create_key(text_upper, key.upper())
                result = cipherText(text_upper, n_key)
            
            elif algorithm == "AutoKey":
                result = autokey_encrypt(text, key)
            
            elif algorithm == "Rail Fence":
                try:
                    rails = int(key)
                    if rails < 2:
                        messagebox.showerror("Error", "Rails must be at least 2")
                        return
                    result = rail_fence_encrypt(text.upper().replace(" ", ""), rails)
                except ValueError:
                    messagebox.showerror("Error", "Key must be a number for Rail Fence")
                    return
            
            elif algorithm == "DES":
                # DES requires at least 8 character key
                if len(key) < 8:
                    messagebox.showwarning("Warning", "DES key must be at least 8 characters")
                    return
                result = des_encrypt(text, key)
            
            # Display result
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", result)
            
            # Update status
            self.status_bar.config(text=f"Encrypted using {algorithm} cipher")
            
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed:\n{str(e)}")
    
    def decrypt(self):
        """Decrypt the input text"""
        try:
            # Get input values
            text = self.input_text.get("1.0", tk.END).strip()
            key = self.key_entry.get().strip()
            algorithm = self.algo_var.get()
            
            if not text:
                messagebox.showwarning("Warning", "Please enter text to decrypt")
                return
            
            if not key:
                messagebox.showwarning("Warning", "Please enter a key")
                return
            
            result = ""
            
            # Process based on algorithm
            if algorithm == "Caesar":
                try:
                    shift = int(key)
                    if not 1 <= shift <= 25:
                        messagebox.showerror("Error", "Shift must be between 1 and 25")
                        return
                    
                    # Convert to lowercase for Caesar decryption
                    text_lower = text.lower()
                    result = Dec_caesar(text_lower, shift)
                    
                except ValueError:
                    messagebox.showerror("Error", "Key must be a number for Caesar cipher")
                    return
            
            elif algorithm == "Playfair":
                result = playfair(key, text, encrypt=False)
            
            elif algorithm == "Vigenère":
                # Vigenère decryption
                result = decrypt_vigenere(text.upper(), key.upper())
            
            elif algorithm == "AutoKey":
                result = autokey_decrypt(text, key)
            
            elif algorithm == "Rail Fence":
                try:
                    rails = int(key)
                    if rails < 2:
                        messagebox.showerror("Error", "Rails must be at least 2")
                        return
                    result = rail_fence_decrypt(text.upper(), rails)
                except ValueError:
                    messagebox.showerror("Error", "Key must be a number for Rail Fence")
                    return
            
            elif algorithm == "DES":
                # DES requires at least 8 character key
                if len(key) < 8:
                    messagebox.showwarning("Warning", "DES key must be at least 8 characters")
                    return
                result = des_decrypt(text, key)
            
            # Display result
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert("1.0", result)
            
            # Update status
            self.status_bar.config(text=f"Decrypted using {algorithm} cipher")
            
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed:\n{str(e)}")
    
    def clear_all(self):
        """Clear all text fields"""
        self.input_text.delete("1.0", tk.END)
        self.output_text.delete("1.0", tk.END)
        self.key_entry.delete(0, tk.END)
        self.status_bar.config(text="Cleared all fields")
        self.on_algorithm_change()  # Reset to default values
    
    def copy_output(self):
        """Copy output text to clipboard"""
        output = self.output_text.get("1.0", tk.END).strip()
        if output:
            self.root.clipboard_clear()
            self.root.clipboard_append(output)
            self.status_bar.config(text="Output copied to clipboard")
        else:
            messagebox.showinfo("Info", "No output to copy")
    
    def load_sample_text(self):
        """Load sample text for testing"""
        sample = "HELLO WORLD THIS IS A TEST MESSAGE"
        self.input_text.delete("1.0", tk.END)
        self.input_text.insert("1.0", sample)
        self.status_bar.config(text="Sample text loaded")

def main():
    """Main function to run the application"""
    root = tk.Tk()
    
    app = SimpleCryptoApp(root)
    
    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()

if __name__ == "__main__":
    main()