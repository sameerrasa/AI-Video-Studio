
import tkinter as tk
from tkinter import ttk, messagebox
import threading

from voiceover import generate_voiceover
from video_engine import generate_video


def run_pipeline():
    product = product_entry.get().strip()
    description = description_entry.get("1.0", "end").strip()
    audience = audience_entry.get().strip()
    benefit = benefit_entry.get("1.0", "end").strip()
    language = language_box.get()

    if not all([product, description, audience, benefit]):
        messagebox.showwarning(
            "Missing information",
            "Please complete all four fields."
        )
        return

    language_code = "de" if language == "Deutsch" else "en"

    if language_code == "de":
        voice_text = (
            f"Suchen Sie bessere Lösungen für {audience}? "
            f"Entdecken Sie {product}. "
            f"{description} {benefit} "
            "Treffen Sie bessere Entscheidungen. "
            "Nutzen Sie die Möglichkeiten der KI."
        )
        status_label.config(text="Ihr Video wird erstellt...")
    else:
        voice_text = (
            f"Are you looking for better solutions for {audience}? "
            f"Meet {product}. "
            f"{description} {benefit} "
            "Make smarter decisions. Take control with AI."
        )
        status_label.config(
            text="Generating your marketing video..."
        )

    generate_button.config(state="disabled")

    def worker():
        try:
            voice_file = generate_voiceover(
                voice_text,
                language=language_code
            )

            final_video = generate_video(
                product,
                description,
                audience,
                benefit,
                voice_file,
                language=language_code
            )

            root.after(
                0,
                lambda path=final_video: show_success(path)
            )

        except Exception as error:
            error_message = str(error)

            root.after(
                0,
                lambda msg=error_message: show_error(msg)
            )

    threading.Thread(
        target=worker,
        daemon=True
    ).start()


def show_success(video_path):
    generate_button.config(state="normal")
    status_label.config(text="Your video is ready!")

    messagebox.showinfo(
        "Success",
        f"Your video is ready!\n\n{video_path}"
    )


def show_error(error):
    generate_button.config(state="normal")
    status_label.config(text="Generation failed.")

    messagebox.showerror(
        "Error",
        error
    )


root = tk.Tk()
root.title("AI Video Studio")
root.geometry("760x780")
root.configure(bg="#101827")

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TLabel",
    background="#101827",
    foreground="white",
    font=("Arial", 11)
)

style.configure(
    "TButton",
    font=("Arial", 13, "bold"),
    padding=12
)

style.configure(
    "TEntry",
    padding=8
)

style.configure(
    "TCombobox",
    padding=8,
    fieldbackground="white",
    background="white"
)


tk.Label(
    root,
    text="AI VIDEO STUDIO",
    font=("Arial", 25, "bold"),
    fg="#48D6C8",
    bg="#101827"
).pack(pady=(25, 5))


tk.Label(
    root,
    text="Transform AI demonstrators into marketing videos",
    font=("Arial", 11),
    fg="#C5D2E5",
    bg="#101827"
).pack(pady=(0, 20))


def add_label(text):
    ttk.Label(root, text=text).pack(
        anchor="w",
        padx=65,
        pady=(10, 5)
    )


add_label("Video Language / Videosprache")

language_box = ttk.Combobox(
    root,
    values=["English", "Deutsch"],
    state="readonly",
    width=68
)

language_box.pack(
    padx=65,
    fill="x"
)

language_box.set("English")


add_label("Product Name / Produktname")

product_entry = ttk.Entry(
    root,
    width=75
)

product_entry.pack(
    padx=65,
    fill="x"
)

product_entry.insert(
    0,
    "Supplier Risk AI"
)


add_label("Product Description / Produktbeschreibung")

description_entry = tk.Text(
    root,
    height=4,
    font=("Arial", 11),
    wrap="word"
)

description_entry.pack(
    padx=65,
    fill="x"
)

description_entry.insert(
    "1.0",
    "AI analyzes supplier data and detects potential "
    "delivery delays and supply chain risks."
)


add_label("Target Audience / Zielgruppe")

audience_entry = ttk.Entry(
    root,
    width=75
)

audience_entry.pack(
    padx=65,
    fill="x"
)

audience_entry.insert(
    0,
    "Supply Chain Managers"
)


add_label("Business Benefit / Geschäftlicher Nutzen")

benefit_entry = tk.Text(
    root,
    height=3,
    font=("Arial", 11),
    wrap="word"
)

benefit_entry.pack(
    padx=65,
    fill="x"
)

benefit_entry.insert(
    "1.0",
    "Detect risks early and make better decisions."
)


generate_button = ttk.Button(
    root,
    text="GENERATE VIDEO",
    command=run_pipeline
)

generate_button.pack(
    pady=25
)


status_label = tk.Label(
    root,
    text="Ready to create your video",
    font=("Arial", 11),
    fg="#48D6C8",
    bg="#101827"
)

status_label.pack(pady=5)


tk.Label(
    root,
    text="Free • Local Processing • No API Key Required",
    font=("Arial", 9),
    fg="#8EA4C4",
    bg="#101827"
).pack(
    side="bottom",
    pady=15
)


root.mainloop()
