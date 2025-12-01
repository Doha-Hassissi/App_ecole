import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from model import Ecole, Etudiant, Enseignant, Cours          
import collections_plus as cp

# ----------- Initialisation ----------- 
ecole = Ecole("Mon Etablissement")
cp.build_index(ecole)  

# ----------- Tkinter ----------- 
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Systeme de Gestion d'Ecole")
        self.geometry("900x600")

        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True)

        self.tab_etudiants     = ttk.Frame(self.tabs); self.tabs.add(self.tab_etudiants, text="Etudiants")
        self.tab_enseignants   = ttk.Frame(self.tabs); self.tabs.add(self.tab_enseignants, text="Enseignants")
        self.tab_cours         = ttk.Frame(self.tabs); self.tabs.add(self.tab_cours, text="Cours")
        self.tab_inscriptions  = ttk.Frame(self.tabs); self.tabs.add(self.tab_inscriptions, text="Inscriptions / Notes")
        self.tab_bulletins     = ttk.Frame(self.tabs); self.tabs.add(self.tab_bulletins, text="Exporter")

        self.ui_etudiants()
        self.ui_enseignants()
        self.ui_cours()
        self.ui_inscriptions()
        self.ui_bulletins()

    # ---------- TAB 1 : Etudiants ----------
    def ui_etudiants(self):
        f = ttk.Frame(self.tab_etudiants, padding=10)
        f.pack(fill="both", expand=True)
        ttk.Button(f, text="Ajouter Étudiant", command=self.add_etudiant).pack(pady=5)
        self.lst_etu = tk.Listbox(f)
        self.lst_etu.pack(fill="both", expand=True)
        self.refresh_etudiants()

    def add_etudiant(self):
        try:
            nom = simpledialog.askstring("Nom", "Nom :", parent=self)
            if not nom:
                messagebox.showinfo("Info", "Annulé ou nom vide")
                return

            prenom = simpledialog.askstring("Prénom", "Prénom :", parent=self)
            if not prenom:
                messagebox.showinfo("Info", "Annulé ou prénom vide")
                return

            age = simpledialog.askinteger("Âge", "Âge (5-100) :", parent=self, minvalue=5, maxvalue=100)
            if age is None:
                messagebox.showinfo("Info", "Annulé ou âge invalide")
                return

            matricule = simpledialog.askstring("Matricule", "Matricule (A123) :", parent=self)
            if not matricule:
                messagebox.showinfo("Info", "Annulé ou matricule vide")
                return

            niveau = simpledialog.askstring("Niveau", "Niveau :", parent=self)
            if not niveau:
                messagebox.showinfo("Info", "Annulé ou niveau vide")
                return

            etu = Etudiant(nom, prenom, age, matricule, niveau)
            ecole.ajouter_etudiant(etu)
            cp.build_index(ecole)
            self.refresh_etudiants()

        except ValueError as ve:
            messagebox.showerror("Erreur", f"Valeur invalide : {ve}")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def refresh_etudiants(self):
        self.lst_etu.delete(0, tk.END)
        for e in ecole.etudiants:
            self.lst_etu.insert(tk.END, f"{e.prenom} {e.nom} - {e.matricule}")

    # ---------- TAB 2 : Enseignants ----------
    def ui_enseignants(self):
        f = ttk.Frame(self.tab_enseignants, padding=10)
        f.pack(fill="both", expand=True)
        ttk.Button(f, text="Ajouter Enseignant", command=self.add_ens).pack(pady=5)
        self.lst_ens = tk.Listbox(f)
        self.lst_ens.pack(fill="both", expand=True)
        self.refresh_enseignants()

    def add_ens(self):
        try:
            nom = simpledialog.askstring("Nom", "Nom :", parent=self)
            if not nom:
                return
            prenom = simpledialog.askstring("Prénom", "Prénom :", parent=self)
            if not prenom:
                return
            age = simpledialog.askinteger("Âge", "Âge :", parent=self, minvalue=18, maxvalue=100)
            if age is None:
                return
            spe = simpledialog.askstring("Spécialité", "Spécialité :", parent=self)
            if not spe:
                return

            ens = Enseignant(nom, prenom, age, spe)
            ecole.ajouter_enseignant(ens)
            self.refresh_enseignants()

        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def refresh_enseignants(self):
        self.lst_ens.delete(0, tk.END)
        for ens in ecole.enseignants:
            self.lst_ens.insert(tk.END, f"{ens.prenom} {ens.nom} – {ens.specialite}")

    # ---------- TAB 3 : Cours ----------
    def ui_cours(self):
        f = ttk.Frame(self.tab_cours, padding=10)
        f.pack(fill="both", expand=True)
        ttk.Button(f, text="Ajouter Cours", command=self.add_cours).pack(pady=5)
        self.lst_cours = tk.Listbox(f)
        self.lst_cours.pack(fill="both", expand=True)
        self.refresh_cours()

    def add_cours(self):
        try:
            nom = simpledialog.askstring("Nom", "Nom du cours :", parent=self)
            if not nom:
                return
            code = simpledialog.askstring("Code", "Code (MATH101) :", parent=self)
            if not code:
                return
            spe  = simpledialog.askstring("Spécialité", "Spécialité :", parent=self)
            if not spe:
                return
            maxe = simpledialog.askinteger("Capacité", "Max étudiants :", parent=self, initialvalue=30)
            if maxe is None:
                maxe = 30

            c = Cours(nom, code, spe, maxe)
            ecole.ajouter_cours(c)
            cp.build_index(ecole)
            self.refresh_cours()

        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def refresh_cours(self):
        self.lst_cours.delete(0, tk.END)
        for c in ecole.cours:
            self.lst_cours.insert(tk.END, f"{c.nom} ({c.code})")

    # ---------- TAB 4 : Inscriptions + Notes ----------
    def ui_inscriptions(self):
        f = ttk.Frame(self.tab_inscriptions, padding=10)
        f.pack(fill="both", expand=True)
        ttk.Button(f, text="Inscrire Étudiant → Cours", command=self.inscrire).pack(pady=5)
        ttk.Button(f, text="Ajouter Note", command=self.add_note).pack(pady=5)

    def inscrire(self):
        matricule = simpledialog.askstring("Matricule", "Matricule étudiant :", parent=self)
        code      = simpledialog.askstring("Code Cours", "Code du cours :", parent=self)
        try:
            ecole.inscrire_etudiant_cours(matricule, code)
            messagebox.showinfo("Succès", "Inscription réussie.")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    def add_note(self):
        matricule = simpledialog.askstring("Matricule", "Matricule étudiant :", parent=self)
        code      = simpledialog.askstring("Code Cours", "Code du cours :", parent=self)
        note_val  = simpledialog.askfloat("Note", "Note (0-20) :", parent=self)
        try:
            ecole.ajouter_note(matricule, code, note_val)
            messagebox.showinfo("Succès", "Note ajoutée.")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))

    # ---------- TAB 5 : Export Bulletins ----------
    def ui_bulletins(self):
        f = ttk.Frame(self.tab_bulletins, padding=10)
        f.pack(fill="both", expand=True)
        ttk.Button(f, text="Exporter Bulletins CSV",
                   command=lambda: self.export("bulletins.csv")).pack(pady=20)

    def export(self, path):
        try:
            ecole.exporter_bulletins_csv(path)
            messagebox.showinfo("Succès", f"Exporté vers {path}")
        except Exception as e:
            messagebox.showerror("Erreur", str(e))


# ---------- Lancement ----------
if __name__ == "__main__":
    app = App()
    app.mainloop()
