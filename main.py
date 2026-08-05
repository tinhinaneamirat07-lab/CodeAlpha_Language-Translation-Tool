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


# --------------------------------------------------
# Create Window
# --------------------------------------------------
window = tk.Tk()

window.title("AI Translator")
window.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
window.configure(bg=BACKGROUND_COLOR)
window.resizable(False, False)


# --------------------------------------------------
# Title
# --------------------------------------------------
title_label = tk.Label(
    window,
    text="AI Translator",
    font=TITLE_FONT,
    bg=BACKGROUND_COLOR,
    fg=TEXT_COLOR
)

title_label.pack(pady=(20, 15))


# --------------------------------------------------
# Language Frame
# --------------------------------------------------
language_frame = tk.Frame(
    window,
    bg=BACKGROUND_COLOR
)

language_frame.pack(pady=5)


# --------------------------------------------------
# Source
# --------------------------------------------------
source_label = tk.Label(
    language_frame,
    text="Source",
    font=LABEL_FONT,
    bg=BACKGROUND_COLOR,
    fg=LABEL_COLOR
)

source_label.grid(row=0, column=0, padx=20)

source_combo = ttk.Combobox(
    language_frame,
    values=list(languages.keys()),
    state="readonly",
    width=18,
    font=LABEL_FONT
)

source_combo.current(0)
source_combo.grid(row=1, column=0, padx=20)


# --------------------------------------------------
# Target
# --------------------------------------------------
target_label = tk.Label(
    language_frame,
    text="Target",
    font=LABEL_FONT,
    bg=BACKGROUND_COLOR,
    fg=LABEL_COLOR
)

target_label.grid(row=0, column=1, padx=20)

target_combo = ttk.Combobox(
    language_frame,
    values=list(languages.keys()),
    state="readonly",
    width=18,
    font=LABEL_FONT
)

target_combo.current(1)
target_combo.grid(row=1, column=1, padx=20)


# --------------------------------------------------
# Input Label
# --------------------------------------------------
input_label = tk.Label(
    window,
    text="Enter text",
    font=LABEL_FONT,
    bg=BACKGROUND_COLOR,
    fg=LABEL_COLOR
)

input_label.pack(pady=(20, 5))


# --------------------------------------------------
# Input Box
# --------------------------------------------------
text_input = tk.Text(
    window,
    height=TEXTBOX_HEIGHT,
    width=TEXTBOX_WIDTH,
    font=TEXT_FONT,
    bg=WHITE,
    fg=TEXT_COLOR,
    relief="flat",
    bd=0,
    highlightthickness=1,
    highlightbackground=BORDER_COLOR,
    highlightcolor=PRIMARY_COLOR,
    padx=12,
    pady=10
)

text_input.pack()


# --------------------------------------------------
# Buttons Frame
# --------------------------------------------------
button_frame = tk.Frame(
    window,
    bg=BACKGROUND_COLOR
)

button_frame.pack(pady=20)


translate_button = tk.Button(
    button_frame,
    text="Translate",
    command=translate_text,
    font=BUTTON_FONT,
    bg=PRIMARY_COLOR,
    fg=WHITE,
    activebackground=PRIMARY_HOVER,
    activeforeground=WHITE,
    relief="flat",
    bd=0,
    padx=25,
    pady=10,
    cursor="hand2"
)

translate_button.grid(row=0, column=0, padx=10)


copy_button = tk.Button(
    button_frame,
    text="📋 Copy",
    command=copy_text,
    font=BUTTON_FONT,
    bg=SECONDARY_COLOR,
    fg=TEXT_COLOR,
    relief="flat",
    bd=0,
    padx=25,
    pady=10,
    cursor="hand2"
)

copy_button.grid(row=0, column=1, padx=10)


# --------------------------------------------------
# Output Label
# --------------------------------------------------
output_label = tk.Label(
    window,
    text="Translation",
    font=LABEL_FONT,
    bg=BACKGROUND_COLOR,
    fg=LABEL_COLOR
)

output_label.pack(pady=(5, 5))


# --------------------------------------------------
# Output Box
# --------------------------------------------------
output_text = tk.Text(
    window,
    height=TEXTBOX_HEIGHT,
    width=TEXTBOX_WIDTH,
    font=TEXT_FONT,
    bg=WHITE,
    fg=TEXT_COLOR,
    relief="flat",
    bd=0,
    highlightthickness=1,
    highlightbackground=BORDER_COLOR,
    highlightcolor=PRIMARY_COLOR,
    padx=12,
    pady=10,
    state="disabled"
)

output_text.pack()


# --------------------------------------------------
# Run
# --------------------------------------------------
window.mainloop()