import os
import pypandoc
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

def convert_docx_to_adoc(input_file):
    # Ensure output and images folders exist
    os.makedirs("output", exist_ok=True)
    os.makedirs("images", exist_ok=True)

    # Output .adoc file path
    output_file = os.path.join("output", os.path.splitext(os.path.basename(input_file))[0] + ".adoc")

    try:
        # Convert DOCX → ADOC and extract images
        pypandoc.convert_file(
            input_file,
            "asciidoc",
            outputfile=output_file,
            extra_args=["--extract-media=images"]
        )

        # Optional cleanup: move images out of 'images/media' → 'images'
        media_folder = os.path.join("images", "media")
        if os.path.exists(media_folder):
            for file in os.listdir(media_folder):
                shutil.move(os.path.join(media_folder, file), "images/")
            shutil.rmtree(media_folder)

        messagebox.showinfo("✅ Success", f"Converted successfully!\n\nADOC file: {output_file}\nImages saved in /images folder")

    except Exception as e:
        messagebox.showerror("❌ Error", f"Conversion failed:\n{e}")


def browse_file():
    file_path = filedialog.askopenfilename(
        title="Select DOCX file",
        filetypes=[("Word files", "*.docx")]
    )
    if file_path:
        convert_docx_to_adoc(file_path)


# ---------- GUI Setup ----------
root = tk.Tk()
root.title("DOCX → ADOC Converter")
root.geometry("400x200")
root.resizable(False, False)

label = tk.Label(root, text="Select a .docx file to convert into .adoc", font=("Arial", 12))
label.pack(pady=20)

browse_button = tk.Button(root, text="📁 Browse DOCX", command=browse_file, width=20, height=2, bg="#4CAF50", fg="white")
browse_button.pack(pady=10)

root.mainloop()
