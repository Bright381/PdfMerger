import os
import tkinter as tk
from tkinter import filedialog, messagebox

from main import MAX_FILES, MIN_FILES, ensure_pdf, merge_pdfs

def open_file(entry_widget):
    """
    Opens a file dialog to select a PDF file.
    """
    filepath = filedialog.askopenfilename(
        filetypes=[("PDF files", "*.pdf")],
        title="Select a PDF file"
    )
    if filepath:
        entry_widget.delete(0, tk.END)
        entry_widget.insert(0, filepath)

def choose_output_folder():
    """
    Opens a folder dialog to select the output folder.
    """
    folder = filedialog.askdirectory(title="Select the output folder")
    if folder:
        output_folder_entry.delete(0, tk.END)
        output_folder_entry.insert(0, folder)

def move_file(i, step):
    """
    Swaps the file at index i with its neighbour (step = -1 or 1).
    """
    j = i + step
    if 0 <= j < len(file_entries):
        paths = [entry.get() for entry in file_entries]
        paths[i], paths[j] = paths[j], paths[i]
        for entry, path in zip(file_entries, paths):
            entry.delete(0, tk.END)
            entry.insert(0, path)

def update_file_fields():
    """
    Rebuilds the fields and buttons for the selected number of files.
    Entered paths are kept.
    """
    paths = [entry.get() for entry in file_entries]

    for widget in file_frame.winfo_children():
        widget.destroy()

    file_entries.clear()

    for i in range(num_files.get()):
        label = tk.Label(file_frame, text=f"File {i+1}:")
        label.grid(row=i, column=0, padx=10, pady=5, sticky="w")

        entry = tk.Entry(file_frame, width=50)
        entry.grid(row=i, column=1, padx=10, pady=5)
        if i < len(paths):
            entry.insert(0, paths[i])
        file_entries.append(entry)

        button = tk.Button(file_frame, text="Browse", command=lambda e=entry: open_file(e))
        button.grid(row=i, column=2, padx=10, pady=5)

        up_button = tk.Button(file_frame, text="↑", command=lambda i=i: move_file(i, -1))
        up_button.grid(row=i, column=3, padx=2, pady=5)

        down_button = tk.Button(file_frame, text="↓", command=lambda i=i: move_file(i, 1))
        down_button.grid(row=i, column=4, padx=2, pady=5)

def set_default_output_name():
    """
    Sets a default name for the output file.
    """
    output_name_entry.delete(0, tk.END)
    output_name_entry.insert(0, "merged.pdf")

def perform_merge():
    """
    Collects the file paths and merges them.
    """
    pdf_files = [entry.get() for entry in file_entries if entry.get()]
    if not pdf_files or len(pdf_files) < 2:
        messagebox.showerror("Error", "Please select at least two PDF files.")
        return

    output_path = output_folder_entry.get().strip()
    if not output_path:
        messagebox.showerror("Error", "Please select an output folder.")
        return
    if not os.path.isdir(output_path):
        messagebox.showerror("Error", f"The output folder does not exist:\n{output_path}")
        return

    output_name = output_name_entry.get().strip()
    if not output_name:
        messagebox.showerror("Error", "Please enter a name for the output file.")
        return

    output = os.path.join(output_path, ensure_pdf(output_name))
    if os.path.exists(output) and not messagebox.askyesno(
        "Confirmation", f"The file already exists:\n{output}\n\nDo you want to replace it?"
    ):
        return

    try:
        merge_pdfs(pdf_files, output)
        messagebox.showinfo("Success", f"The files were merged successfully into:\n{output}")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

# GUI
root = tk.Tk()
root.title("The Shadowy Ultra PDF Concatenator")

# Variable for the number of files
num_files = tk.IntVar(value=MIN_FILES)

# Drop-down to select the number of files
top_frame = tk.Frame(root)
top_frame.pack(pady=10)

dropdown_label = tk.Label(top_frame, text="Number of files:")
dropdown_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")

dropdown = tk.OptionMenu(top_frame, num_files, *range(MIN_FILES, MAX_FILES + 1), command=lambda _: update_file_fields())
dropdown.grid(row=0, column=1, padx=10, pady=5, sticky="w")

# Frame for the fields and buttons
file_frame = tk.Frame(root)
file_frame.pack(pady=10)

# List to store the text fields
file_entries = []

# Section for the output folder and file name
output_frame = tk.Frame(root)
output_frame.pack(pady=10)

output_folder_label = tk.Label(output_frame, text="Output folder:")
output_folder_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")

output_folder_entry = tk.Entry(output_frame, width=50)
output_folder_entry.grid(row=0, column=1, padx=10, pady=5)

output_folder_button = tk.Button(output_frame, text="Browse", command=choose_output_folder)
output_folder_button.grid(row=0, column=2, padx=10, pady=5)

output_label = tk.Label(output_frame, text="Output file name:")
output_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")

output_name_entry = tk.Entry(output_frame, width=50)
output_name_entry.grid(row=1, column=1, padx=10, pady=5)

# Set a default name at launch
set_default_output_name()

# Merge button
merge_button = tk.Button(root, text="Merge", command=perform_merge)
merge_button.pack(pady=20)

# Initialize the fields
update_file_fields()

root.mainloop()
