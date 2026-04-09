import tkinter as tk
from tkinter import scrolledtext, messagebox

# Gematria calculation functions
def hebrew_gematria(word):
    gematria_dict = {
        'א': 1, 'ב': 2, 'ג': 3, 'ד': 4, 'ה': 5, 'ו': 6, 'ז': 7, 'ח': 8, 'ט': 9,
        'י': 10, 'כ': 20, 'ל': 30, 'מ': 40, 'נ': 50, 'ס': 60, 'ע': 70, 'פ': 80,
        'צ': 90, 'ק': 100, 'ר': 200, 'ש': 300, 'ת': 400
    }
    return gematria_dict.get(word, 0)

def english_gematria(word):
    return ord(word.lower()) - 96

def greek_gematria(word):
    gematria_dict = {
        'α': 1, 'β': 2, 'γ': 3, 'δ': 4, 'ε': 5, 'ζ': 6, 'η': 7, 'θ': 8, 'ι': 9,
        'κ': 10, 'λ': 20, 'μ': 30, 'ν': 40, 'ξ': 50, 'ο': 60, 'π': 70, 'ρ': 80,
        'σ': 100, 'τ': 300, 'υ': 400, 'φ': 500, 'χ': 600, 'ψ': 700, 'ω': 800
    }
    return gematria_dict.get(word, 0)

def amharic_gematria(word):
    gematria_dict = {
        'ሀ': 1, 'ለ': 2, 'ሐ': 3, 'መ': 4, 'ሠ': 5, 'ረ': 6, 'ሰ': 7, 'ቀ': 8,
        'በ': 9, 'ተ': 10, 'ኀ': 20, 'ነ': 30, 'አ': 40, 'ከ': 50, 'ወ': 60, 'ዘ': 80,
        'የ': 90, 'ደ': 100, 'ገ': 200, 'ጠ': 300, 'ጰ': 400, 'ጸ': 500, 'ፀ': 600, 
        'ፈ': 700, 'ፐ': 800
    }
    return gematria_dict.get(word, 0)

def geez_gematria(word):
    gematria_dict = {
        'አ': 1, 'በ': 2, 'ገ': 3, 'ደ': 4, 'ሀ': 5, 'ወ': 6, 'ዘ': 7, 'ሐ': 8,
        'ጠ': 9, 'ከ': 10, 'ለ': 20, 'መ': 30, 'ነ': 40, 'ሰ': 50, 'ዐ': 60, 'ፈ': 80,
        'ጸ': 90, 'ቀ': 100, 'ረ': 200, 'ሠ': 300, 'ተ': 400, 'ኀ': 500, 'ፀ': 600,
        'ፈ': 700, 'ፐ': 800  
    }
    return gematria_dict.get(word, 0)

def affan_oromo_gematria(word):
    gematria_dict = {
        'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': 7, 'h': 8,
        'i': 9, 'j': 10, 'k': 20, 'l': 30, 'm': 40, 'n': 50, 'o': 60,
        'p': 70, 'q': 80, 'r': 90, 's': 100, 't': 200, 'u': 300, 'v': 400,
        'w': 500, 'x': 600, 'y': 700, 'z': 800
    }
    return gematria_dict.get(word.lower(), 0)

# Function to create a new window for each calculator
def create_calculator(calculator_name, gematria_func, language):
    window = tk.Toplevel(root)
    window.title(f"{calculator_name} Gematria Calculator")
    window.configure(bg='blue')

    label = tk.Label(window, text=f"{language} Word:", bg='lightblue', font=("Arial",22))
    label.pack(pady=20)
    
    entry = tk.Entry(window, font=("Arial", 18), width=30)
    entry.pack(pady=15)

    result_label = scrolledtext.ScrolledText(window, wrap=tk.WORD, width=25, height=15, bg='#fcf4ea', font=("Arial", 17))
    result_label.pack(pady=10)

    def calculate():
        word = entry.get()
        values = []
        words = word.split()
        
        for i, w in enumerate(words):
            if i > 0:
                values.append(":")
            for char in w:
                gematria_value = gematria_func(char)
                values.append(str(gematria_value))
        
        result_string = ' '.join(values)
        result_label.delete(1.0, tk.END)
        result_label.insert(tk.END, f"{language} Gematria: {result_string}")

    calculate_button = tk.Button(window, text="Calculate", command=calculate, bg='lightgreen', font=("Arial", 17))
    calculate_button.pack(pady=15)

# Learn More function
def learn_more():
    messagebox.showinfo("Learn More", 
        "This app provides calculators for various gematria systems:\n"
        "1. Hebrew\n"
        "2. English\n"
        "3. Greek\n"
        "4. Amharic\n"
        "5. Ge'ez\n"
        "6. Affan Oromo\n\n"
        "Enter text and click 'Calculate' to get the gematria values.")

# Exit function
def exit_app():
    root.quit()

# Welcome Page
def show_welcome():
    welcome_window = tk.Toplevel(root)
    welcome_window.title("Welcome")
    welcome_window.configure(bg='lightblue')

    welcome_label = tk.Label(welcome_window, text="Welcome to the Gematria Calculator App!", bg='lightblue', font=("Arial", 26))
    welcome_label.pack(pady=20)

    start_button = tk.Button(welcome_window, text="Start Using the App", command=welcome_window.destroy, bg='lightgreen', font=("Arial", 19))
    start_button.pack(pady=10)

    learn_more_button = tk.Button(welcome_window, text="Learn More", command=learn_more, bg='lightgreen', font=("Arial", 19))
    learn_more_button.pack(pady=10)

# Main Tkinter GUI setup
root = tk.Tk()
root.title("Gematria Calculators")
root.configure(bg='lightblue')

# Show the welcome page on startup
show_welcome()

# Home Page Buttons to open each calculator
hebrew_button = tk.Button(root, text="Hebrew Gematria", command=lambda: create_calculator("Hebrew", hebrew_gematria, "Hebrew"), bg='lightgreen', font=("Arial", 24))
hebrew_button.pack(pady=10)

english_button = tk.Button(root, text="English Gematria", command=lambda: create_calculator("English", english_gematria, "English"), bg='lightgreen', font=("Arial", 24))
english_button.pack(pady=10)

greek_button = tk.Button(root, text="Greek Gematria", command=lambda: create_calculator("Greek", greek_gematria, "Greek"), bg='lightgreen', font=("Arial", 24))
greek_button.pack(pady=10)

amharic_button = tk.Button(root, text="Amharic Gematria", command=lambda: create_calculator("Amharic", amharic_gematria, "Amharic"), bg='lightgreen', font=("Arial", 24))
amharic_button.pack(pady=10)

geez_button = tk.Button(root, text="Ancient Ge'ez Gematria", command=lambda: create_calculator("Ge'ez", geez_gematria, "Ge'ez"), bg='lightgreen', font=("Arial", 24))
geez_button.pack(pady=10)

affan_oromo_button = tk.Button(root, text="Affan Oromo Gematria", command=lambda: create_calculator("Affan Oromo", affan_oromo_gematria, "Affan Oromo"), bg='lightgreen', font=("Arial", 24))
affan_oromo_button.pack(pady=10)

# Exit button
exit_button = tk.Button(root, text="Exit", command=exit_app, bg='lightcoral', font=("Arial", 24))
exit_button.pack(pady=10)

# Start the Tkinter event loop
root.mainloop()
