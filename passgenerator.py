import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import pyperclip  # For clipboard functionality

class PasswordGenerator:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Generator")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Variables
        self.password_length = tk.IntVar(value=12)
        self.use_uppercase = tk.BooleanVar(value=True)
        self.use_lowercase = tk.BooleanVar(value=True)
        self.use_numbers = tk.BooleanVar(value=True)
        self.use_special = tk.BooleanVar(value=True)
        self.dark_mode = tk.BooleanVar(value=False)
        
        # Setup UI
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the main user interface"""
        
        # Title
        title_label = tk.Label(self.root, text="Password Generator", 
                               font=("Arial", 20, "bold"))
        title_label.pack(pady=20)
        
        # Main Frame
        main_frame = tk.Frame(self.root)
        main_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Password Length Section
        length_frame = tk.LabelFrame(main_frame, text="Password Length", 
                                     font=("Arial", 12, "bold"))
        length_frame.pack(fill="x", pady=10)
        
        # Length Slider
        self.length_slider = tk.Scale(length_frame, from_=4, to=32, 
                                      orient=tk.HORIZONTAL, 
                                      variable=self.password_length,
                                      length=300, showvalue=1,
                                      tickinterval=4, resolution=1)
        self.length_slider.pack(pady=10, padx=20)
        
        # Length display
        length_display_frame = tk.Frame(length_frame)
        length_display_frame.pack(pady=5)
        
        tk.Label(length_display_frame, text="Selected Length:").pack(side=tk.LEFT, padx=5)
        self.length_label = tk.Label(length_display_frame, text="12", 
                                     font=("Arial", 12, "bold"))
        self.length_label.pack(side=tk.LEFT)
        
        # Update length label when slider moves
        self.length_slider.configure(command=self.update_length_label)
        
        # Character Options Section
        options_frame = tk.LabelFrame(main_frame, text="Character Options", 
                                      font=("Arial", 12, "bold"))
        options_frame.pack(fill="x", pady=10)
        
        # Checkboxes
        tk.Checkbutton(options_frame, text="Include Uppercase Letters (A-Z)", 
                      variable=self.use_uppercase,
                      font=("Arial", 10)).pack(anchor="w", padx=20, pady=5)
        
        tk.Checkbutton(options_frame, text="Include Lowercase Letters (a-z)", 
                      variable=self.use_lowercase,
                      font=("Arial", 10)).pack(anchor="w", padx=20, pady=5)
        
        tk.Checkbutton(options_frame, text="Include Numbers (0-9)", 
                      variable=self.use_numbers,
                      font=("Arial", 10)).pack(anchor="w", padx=20, pady=5)
        
        tk.Checkbutton(options_frame, text="Include Special Characters (!@#$%^&*)", 
                      variable=self.use_special,
                      font=("Arial", 10)).pack(anchor="w", padx=20, pady=5)
        
        # Generate Button
        self.generate_btn = tk.Button(main_frame, text="Generate Password", 
                                     command=self.generate_password,
                                     font=("Arial", 12, "bold"),
                                     bg="#4CAF50", fg="white",
                                     cursor="hand2")
        self.generate_btn.pack(pady=20)
        
        # Generated Password Section
        password_frame = tk.LabelFrame(main_frame, text="Generated Password", 
                                       font=("Arial", 12, "bold"))
        password_frame.pack(fill="x", pady=10)
        
        # Password display
        self.password_entry = tk.Entry(password_frame, font=("Courier", 12), 
                                      state="readonly", justify="center")
        self.password_entry.pack(fill="x", padx=10, pady=10)
        
        # Buttons Frame
        button_frame = tk.Frame(password_frame)
        button_frame.pack(pady=10)
        
        # Copy Button
        self.copy_btn = tk.Button(button_frame, text="Copy to Clipboard", 
                                 command=self.copy_to_clipboard,
                                 font=("Arial", 10), bg="#2196F3", 
                                 fg="white", cursor="hand2")
        self.copy_btn.pack(side=tk.LEFT, padx=5)
        
        # Save Button (Bonus Feature)
        self.save_btn = tk.Button(button_frame, text="Save to File", 
                                 command=self.save_to_file,
                                 font=("Arial", 10), bg="#FF9800", 
                                 fg="white", cursor="hand2")
        self.save_btn.pack(side=tk.LEFT, padx=5)
        
        # Password Strength Indicator (Bonus Feature)
        strength_frame = tk.LabelFrame(main_frame, text="Password Strength", 
                                       font=("Arial", 12, "bold"))
        strength_frame.pack(fill="x", pady=10)
        
        self.strength_label = tk.Label(strength_frame, text="Not Generated Yet", 
                                      font=("Arial", 10))
        self.strength_label.pack(pady=10)
        
        # Dark Mode Toggle (Bonus Feature)
        dark_mode_frame = tk.Frame(main_frame)
        dark_mode_frame.pack(pady=10)
        
        self.dark_mode_btn = tk.Button(dark_mode_frame, text="🌙 Dark Mode", 
                                       command=self.toggle_dark_mode,
                                       font=("Arial", 10), cursor="hand2")
        self.dark_mode_btn.pack()
        
        # Generate initial password
        self.generate_password()
    
    def update_length_label(self, value):
        """Update the length display label"""
        self.length_label.config(text=str(int(float(value))))
    
    def get_character_pool(self):
        """Get the character pool based on selected options"""
        characters = ""
        
        if self.use_uppercase.get():
            characters += string.ascii_uppercase
        if self.use_lowercase.get():
            characters += string.ascii_lowercase
        if self.use_numbers.get():
            characters += string.digits
        if self.use_special.get():
            characters += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        return characters
    
    def generate_password(self):
        """Generate a random password based on user preferences"""
        
        # Check if at least one option is selected
        if not (self.use_uppercase.get() or self.use_lowercase.get() or 
                self.use_numbers.get() or self.use_special.get()):
            messagebox.showwarning("No Option Selected", 
                                  "Please select at least one character option!")
            return
        
        # Get character pool and length
        characters = self.get_character_pool()
        length = self.password_length.get()
        
        # Generate password
        password = ''.join(random.choice(characters) for _ in range(length))
        
        # Display password
        self.password_entry.config(state="normal")
        self.password_entry.delete(0, tk.END)
        self.password_entry.insert(0, password)
        self.password_entry.config(state="readonly")
        
        # Update strength indicator
        self.update_strength_indicator(password)
    
    def update_strength_indicator(self, password):
        """Evaluate and display password strength"""
        score = 0
        length = len(password)
        
        # Length check
        if length >= 12:
            score += 2
        elif length >= 8:
            score += 1
        
        # Character variety checks
        if any(c.isupper() for c in password):
            score += 1
        if any(c.islower() for c in password):
            score += 1
        if any(c.isdigit() for c in password):
            score += 1
        if any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
            score += 1
        
        # Determine strength
        if score <= 2:
            strength = "Weak"
            color = "#f44336"  # Red
        elif score <= 4:
            strength = "Medium"
            color = "#FF9800"  # Orange
        else:
            strength = "Strong"
            color = "#4CAF50"  # Green
        
        self.strength_label.config(text=f"Strength: {strength}", fg=color)
    
    def copy_to_clipboard(self):
        """Copy generated password to clipboard"""
        password = self.password_entry.get()
        
        if password:
            try:
                pyperclip.copy(password)
                messagebox.showinfo("Success", "Password copied to clipboard!")
            except:
                messagebox.showerror("Error", "Could not copy to clipboard.")
        else:
            messagebox.showwarning("No Password", "Generate a password first!")
    
    def save_to_file(self):
        """Save generated password to a file"""
        password = self.password_entry.get()
        
        if not password:
            messagebox.showwarning("No Password", "Generate a password first!")
            return
        
        try:
            with open("generated_passwords.txt", "a") as file:
                file.write(f"Password: {password}\n")
            messagebox.showinfo("Success", "Password saved to 'generated_passwords.txt'")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save file: {str(e)}")
    
    def toggle_dark_mode(self):
        """Toggle between light and dark mode"""
        if self.dark_mode.get():
            # Switch to light mode
            self.root.configure(bg="white")
            self.dark_mode_btn.config(text="🌙 Dark Mode", bg="SystemButtonFace")
        else:
            # Switch to dark mode
            self.root.configure(bg="#2b2b2b")
            self.dark_mode_btn.config(text="☀️ Light Mode", bg="SystemButtonFace")
        
        self.dark_mode.set(not self.dark_mode.get())

def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = PasswordGenerator(root)
    root.mainloop()

if __name__ == "__main__":
    main()