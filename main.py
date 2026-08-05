import tkinter as tk
from tkinter import ttk
from deep_translator import GoogleTranslator
from styles import *

# --------------------------------------------------
# Dictionary of supported languages
# --------------------------------------------------
languages = {
    "English": "en",
    "French": "fr",
    "Arabic": "ar",
    "Spanish": "es",
    "German": "de"
}


# --------------------------------------------------
# Translate Function
# --------------------------------------------------
def translate_text():

    text = text_input.get("1.0", tk.END).strip()

    if text == "":
        output_text.config(state="normal")
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, "Please enter some text.")
        output_text.config(state="disabled")
        return

    source_language = source_combo.get()
    target_language = target_combo.get()

    source_code = languages[source_language]
    target_code = languages[target_language]

    translated = GoogleTranslator(
        source=source_code,
        target=target_code
    ).translate(text)

    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, translated)
    output_text.config(state="disabled")


# --------------------------------------------------
# Copy Function
# --------------------------------------------------
def copy_text():

    translated = output_text.get("1.0", tk.END).strip()

    if translated == "":
        return

    window.clipboard_clear()
    window.clipboard_append(translated)

    print("Text copied to clipboard!")


# --------------------------------------------------
# Create Window
# --------------------------------------------------
window = tk.Tk()

window.title("AI Language Translator")
window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
window.configure(bg=BACKGROUND_COLOR)


# --------------------------------------------------
# Title
# --------------------------------------------------
title_label = tk.Label(
    window,
    text="Translate",
    font=TITLE_FONT,
    bg=BACKGROUND_COLOR,
    fg=TEXT_COLOR
)

title_label.pack(pady=15)


# --------------------------------------------------
# Source Language
# --------------------------------------------------
source_label = tk.Label(
    window,
    text="Source Language",
    font=LABEL_FONT,
    bg=BACKGROUND_COLOR,
    fg=TEXT_COLOR
)

source_label.pack()

source_combo = ttk.Combobox(
    window,
    values=list(languages.keys()),
    state="readonly",
    width=22,
    font=LABEL_FONT
)

source_combo.current(0)
source_combo.pack(pady=5)


# --------------------------------------------------
# Target Language
# --------------------------------------------------
target_label = tk.Label(
    window,
    text="Target Language",
    font=LABEL_FONT,
    bg=BACKGROUND_COLOR,
    fg=TEXT_COLOR
)

target_label.pack()

target_combo = ttk.Combobox(
    window,
    values=list(languages.keys()),
    state="readonly",
    width=22,
    font=LABEL_FONT
)

target_combo.current(1)
target_combo.pack(pady=5)


# --------------------------------------------------
# Input Label
# --------------------------------------------------
input_label = tk.Label(
    window,
    text="Enter text to translate:",
    font=LABEL_FONT,
    bg=BACKGROUND_COLOR,
    fg=TEXT_COLOR
)

input_label.pack(pady=(10, 5))


# --------------------------------------------------
# Input Text Box
# --------------------------------------------------
text_input = tk.Text(
    window,
    height=TEXTBOX_HEIGHT,
    width=TEXTBOX_WIDTH,
    font=TEXT_FONT,
    bg=WHITE,
    fg=TEXT_COLOR,
    relief="solid",
    bd=1
)

text_input.pack(pady=10)


# --------------------------------------------------
# Translate Button
# --------------------------------------------------
translate_button = tk.Button(
    window,
    text="Translate",
    command=translate_text,
    font=BUTTON_FONT,
    bg=PRIMARY_COLOR,
    fg=WHITE,
    activebackground=PRIMARY_COLOR,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=8
)

translate_button.pack(pady=10)


# --------------------------------------------------
# Copy Button
# --------------------------------------------------
copy_button = tk.Button(
    window,
    text="Copy Translation",
    command=copy_text,
    font=BUTTON_FONT,
    bg=SECONDARY_COLOR,
    fg=TEXT_COLOR,
    relief="flat",
    cursor="hand2",
    padx=20,
    pady=8
)

copy_button.pack(pady=5)


# --------------------------------------------------
# Output Label
# --------------------------------------------------
output_label = tk.Label(
    window,
    text="Translated Text:",
    font=LABEL_FONT,
    bg=BACKGROUND_COLOR,
    fg=TEXT_COLOR
)

output_label.pack(pady=(15, 5))


# --------------------------------------------------
# Output Text Box
# --------------------------------------------------
output_text = tk.Text(
    window,
    height=TEXTBOX_HEIGHT,
    width=TEXTBOX_WIDTH,
    font=TEXT_FONT,
    bg=WHITE,
    fg=TEXT_COLOR,
    relief="solid",
    bd=1,
    state="disabled"
)

output_text.pack(pady=10)


# --------------------------------------------------
# Run Application
# --------------------------------------------------
window.mainloop()