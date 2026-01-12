import json
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

# --- Classe Tâche ---
class Tache:
    def __init__(self, titre, description, date_limite, priorite):
        self.titre = titre
        self.description = description
        self.date_limite = datetime.strptime(date_limite.split(" ")[0], "%Y-%m-%d")
        self.priorite = priorite
        self.terminee = False

    def marquer_terminee(self):
        self.terminee = True

    def __str__(self):
        statut = "Terminé" if self.terminee else "En cours"
        return f"[{statut}] {self.titre} (Échéance : {self.date_limite.date()}, Priorité : {self.priorite})"

# --- Liste des tâches ---
taches = []

# --- Sauvegarde et chargement ---
def sauvegarder_taches():
    with open("taches.json", "w") as f:
        json.dump([t.__dict__ for t in taches], f, default=str)

def charger_taches():
    global taches
    try:
        with open("taches.json", "r") as f:
            taches_data = json.load(f)
            taches = []
            for t in taches_data:
                tache = Tache(t['titre'], t['description'], t['date_limite'], t['priorite'])
                tache.terminee = t['terminee']
                taches.append(tache)
    except FileNotFoundError:
        taches = []

# --- Interface graphique ---
def ajouter_tache_gui():
    titre = simpledialog.askstring("Titre", "Titre de la tâche :")
    if not titre:
        return
    description = simpledialog.askstring("Description", "Description :")
    date_limite = simpledialog.askstring("Date limite", "Date limite (AAAA-MM-JJ) :")
    priorite = simpledialog.askstring("Priorité", "Priorité (1-5) :")
    try:
        tache = Tache(titre, description, date_limite, priorite)
        taches.append(tache)
        actualiser_liste()
    except ValueError:
        messagebox.showerror("Erreur", "Format de date incorrect !")

def supprimer_tache_gui():
    selection = liste_taches.curselection()
    if selection:
        index = selection[0]
        taches.pop(index)
        actualiser_liste()
    else:
        messagebox.showwarning("Attention", "Sélectionnez une tâche à supprimer !")

def terminer_tache_gui():
    selection = liste_taches.curselection()
    if selection:
        index = selection[0]
        taches[index].marquer_terminee()
        actualiser_liste()
    else:
        messagebox.showwarning("Attention", "Sélectionnez une tâche à marquer !")

def actualiser_liste():
    liste_taches.delete(0, tk.END)
    for t in taches:
        liste_taches.insert(tk.END, str(t))

def quitter():
    sauvegarder_taches()
    root.destroy()

# Création de la fenêtre
root = tk.Tk()
root.title("Gestionnaire de tâches")

# Listebox pour afficher les tâches
liste_taches = tk.Listbox(root, width=80)
liste_taches.pack(padx=10, pady=10)

# Boutons
frame_boutons = tk.Frame(root)
frame_boutons.pack(pady=5)

tk.Button(frame_boutons, text="Ajouter", command=ajouter_tache_gui).pack(side=tk.LEFT, padx=5)
tk.Button(frame_boutons, text="Supprimer", command=supprimer_tache_gui).pack(side=tk.LEFT, padx=5)
tk.Button(frame_boutons, text="Terminer", command=terminer_tache_gui).pack(side=tk.LEFT, padx=5)
tk.Button(frame_boutons, text="Quitter", command=quitter).pack(side=tk.LEFT, padx=5)

# Charger les tâches et afficher
charger_taches()
actualiser_liste()

root.mainloop()
