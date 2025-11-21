import os
from PyPDF2 import PdfMerger
import tkinter as tk
from tkinter import filedialog, messagebox

def merge_pdfs(pdf_files, output_path, output_name):
    """
    Fusionne plusieurs fichiers PDF en un seul.
    """
    merger = PdfMerger()

    for pdf in pdf_files:
        merger.append(pdf)

    output = os.path.join(output_path, output_name)

    merger.write(output)
    merger.close()

    messagebox.showinfo("Succès", f"Les fichiers ont été fusionnés avec succès en :\n{output}")

def open_file(entry_widget):
    """
    Ouvre un explorateur de fichier pour sélectionner un fichier PDF.
    """
    filepath = filedialog.askopenfilename(
        filetypes=[("Fichiers PDF", "*.pdf")],
        title="Sélectionnez un fichier PDF"
    )
    if filepath:
        entry_widget.delete(0, tk.END)
        entry_widget.insert(0, filepath)

def update_file_fields():
    """
    Met à jour les champs et boutons en fonction du nombre de fichiers sélectionnés.
    """
    for widget in file_frame.winfo_children():
        widget.destroy()

    file_entries.clear()

    for i in range(num_files.get()):
        label = tk.Label(file_frame, text=f"Fichier {i+1} :")
        label.grid(row=i, column=0, padx=10, pady=5, sticky="w")

        entry = tk.Entry(file_frame, width=50)
        entry.grid(row=i, column=1, padx=10, pady=5)
        file_entries.append(entry)

        button = tk.Button(file_frame, text="Parcourir", command=lambda e=entry: open_file(e))
        button.grid(row=i, column=2, padx=10, pady=5)

def set_default_output_name():
    """
    Définit un nom par défaut pour le fichier de sortie.
    """
    output_name_entry.delete(0, tk.END)
    output_name_entry.insert(0, "fichier_fusionne.pdf")

def perform_merge():
    """
    Récupère les chemins des fichiers et effectue la fusion.
    """
    pdf_files = [entry.get() for entry in file_entries if entry.get()]
    if not pdf_files or len(pdf_files) < 2:
        messagebox.showerror("Erreur", "Veuillez sélectionner au moins deux fichiers PDF.")
        return

    output_path = filedialog.askdirectory(title="Sélectionnez le dossier de sortie")
    if not output_path:
        messagebox.showerror("Erreur", "Aucun dossier de sortie sélectionné.")
        return

    output_name = output_name_entry.get()
    if not output_name.lower().endswith(".pdf"):
        output_name += ".pdf"

    try:
        merge_pdfs(pdf_files, output_path, output_name)
    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur s'est produite : {e}")

# Interface graphique
root = tk.Tk()
root.title("Le Ténébreux Ultra Concaténateur de PDFs")

# Variable pour le nombre de fichiers
num_files = tk.IntVar(value=2)

# Menu déroulant pour sélectionner le nombre de fichiers
top_frame = tk.Frame(root)
top_frame.pack(pady=10)

dropdown_label = tk.Label(top_frame, text="Nombre de fichiers :")
dropdown_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")

dropdown = tk.OptionMenu(top_frame, num_files, *range(2, 10), command=lambda _: update_file_fields())
dropdown.grid(row=0, column=1, padx=10, pady=5, sticky="w")

# Frame pour les champs et boutons
file_frame = tk.Frame(root)
file_frame.pack(pady=10)

# Liste pour stocker les champs de texte
file_entries = []

# Section pour le dossier de sortie et le nom du fichier
output_frame = tk.Frame(root)
output_frame.pack(pady=10)

output_label = tk.Label(output_frame, text="Nom du fichier créé :")
output_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")

output_name_entry = tk.Entry(output_frame, width=50)
output_name_entry.grid(row=0, column=1, padx=10, pady=5)

# Définir un nom par défaut au lancement
set_default_output_name()

# Bouton de fusion
merge_button = tk.Button(root, text="Fusionner", command=perform_merge)
merge_button.pack(pady=20)

# Initialisation des champs
update_file_fields()

root.mainloop()
