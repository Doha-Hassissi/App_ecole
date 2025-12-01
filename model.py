# -----Q1 :----------- 
import json
import csv
from abc import ABC, abstractmethod
import re

# Q5 :  regex pour les matricules, codes de cours
def verifier_matricule(matricule):
    mtr="^[A-Z]\d{3}$"
    return re.fullmatch(mtr, matricule) is not None

def verifier_code_cours(code):
    mtr="^[A-Z]{4}\d{3}$"
    return re.fullmatch(mtr, code) is not None
# Q1 :
# Classe abstraite 
class Person:
    def __init__(self, nom, prenom,age):
        self.nom = nom
        self.prenom = prenom
        # Q4 : l'encapsulation pour protéger les données sensibles (notes, informations personnelles, etc.)
        self.__age = age
    
    # Q4 : encapsulation 
    def get_age(self):
        return self.__age
    
    def set_age(self, nouvel_age):
        if 5 <= nouvel_age <= 100:
            self.__age = nouvel_age
        else:
            print(" age invalide")

    # pour donner le role de chaque objet
    @abstractmethod
    def role(self):
        pass

# Sous-classes
class Etudiant(Person):
    def __init__(self, nom, prenom, age, matricule,niveau):
        # Q5 :  regex pour les matricules, codes de cours
        if not verifier_matricule(matricule):
            raise ValueError("Matricule invalide")
        super().__init__(nom,prenom,age)
        self.matricule = matricule
        self.niveau = niveau
       
    def role(self):
        return "etudiant"
    
class Enseignant(Person):
    def __init__(self, nom, prenom, age, specialite):
        super().__init__(nom,prenom,age)
        self.specialite = specialite

    def role(self):
        return "enseignant"
    
class Personnel(Person):
    def __init__(self, nom, prenom, age, fonction):
        super().__init__(nom,prenom,age)
        self.fonction = fonction

    def role(self):
        return "personnel"
    
#--- Q2 :------
# les classes 
class Cours:
    def __init__(self, nom,code, specialite,max_etudiants=30):
        # Q5 :  regex pour les matricules, codes de cours
        if not verifier_code_cours(code):
            raise ValueError("Code du cours invalide")
        self.nom = nom
        self.code = code
        self.specialite=specialite
        self.max_etudiants = max_etudiants
        self.etudiants=[]

    # ajouter etudiant sans doublon 
    # Q6 :
    def ajouter_etudiant(self, etudiant):
        # if Etudiant not in self.etudiants:
        #     self.etudiants.append(Etudiant)
        #     print(f"{Etudiant.prenom} {Etudiant.nom} ajoute au cours {self.nom}")
        # else:
        #     print(f"{Etudiant.prenom} est deja inscrit au cours {self.nom}")
        try:
            # Verifier si le cours est complet
            if len(self.etudiants) >= self.max_etudiants:
                raise Exception(f"Le cours '{self.nom}' est deja complet.")
            
            # Verifier si l'etudiant est deja inscrit
            if etudiant in self.etudiants:
                raise Exception(f"{etudiant.prenom} est deja inscrit dans le cours '{self.nom}'.")
            
            # Ajouter l'etudiant
            self.etudiants.append(etudiant)
            print(f"{etudiant.prenom} a ete inscrit dans le cours '{self.nom}' avec succes.")

        except Exception as e:
            print(f" Erreur : {e}")

class Note:
    def __init__(self,note,cours,etudiant):
        # Q4 : encapsulation
        self.__note=note
        self.cours=cours
        self.etudiant=etudiant

    # Q4: encapsulation
    def get_note(self):
        return self.__note
        
    def set_note(self,note):
        self.__note=note

    def afficher_note(self):
        print(f"{self.etudiant.prenom} a eu {self.__note}/20 en {self.cours.nom}")

class Classe:
    def __init__(self, nom):
        self.nom = nom
        self.etudiants=[]

    #  ajouter etudiant sans doublon
    def ajouter_etudiant(self, Etudiant):
        if Etudiant not in self.etudiants:
            self.etudiants.append(Etudiant)
            print(f"{Etudiant.prenom} {Etudiant.nom}  {self.nom}")
        else:
            print(f"{Etudiant.prenom} est deja dans la classe {self.nom}")

# --Q3:----

#  classe `Ecole` qui gere l'ensemble des cours et des personnes
class Ecole:
    def __init__(self, nom):
        self.nom = nom
        self.personnels=[]
        self.etudiants=[]
        self.enseignants=[]
        self.cours=[]

    def ajouter_etudiant(self, etudiant):
        if etudiant not in self.etudiants:
            self.etudiants.append(etudiant)
            print(f"{etudiant.prenom} {etudiant.nom} ajoute comme etudiant")
        else:
            print(f"{etudiant.prenom} est deja inscrit.")

    def ajouter_enseignant(self, enseignant):
        if enseignant not in self.enseignants:
            self.enseignants.append(enseignant)
            print(f"{enseignant.prenom} {enseignant.nom} ajoute comme enseignant")
        else:
            print(f"{enseignant.prenom} est deja enseignant dans l'ecole")

    def ajouter_personnel(self, personnel):
        if personnel not in self.personnels:
            self.personnels.append(personnel)
            print(f"{personnel.prenom} {personnel.nom} ajoute comme personnel")
        else:
            print(f"{personnel.prenom} est deja enregistre")

    def ajouter_cours(self, cours):
        for cour in self.cours:
            if cour.code == cours.code:
                print(f"Le cours avec le code {cours.code} existe deja")
                return
        self.cours.append(cours)
        print(f"Cours {cours.nom} ajoute avec succes")
    # Q7. Sauvegarder/charger les données dans des fichiers JSON
    # ----- Sauvegarder -----
    def sauvegarder_etudiants(self, fichier):
        data = []
        for e in self.etudiants:
            data.append({
                "nom": e.nom,
                "prenom": e.prenom,
                "age": e.get_age(),
                "matricule": e.matricule,
                "niveau": e.niveau
            })
        with open(fichier, "w") as f:
            json.dump(data, f)

    def sauvegarder_enseignants(self, fichier):
        data = []
        for e in self.enseignants:
            data.append({
                "nom": e.nom,
                "prenom": e.prenom,
                "age": e.get_age(),
                "specialite": e.specialite
            })
        with open(fichier, "w") as f:
            json.dump(data, f)

    def sauvegarder_personnels(self, fichier):
        data = []
        for p in self.personnels:
            data.append({
                "nom": p.nom,
                "prenom": p.prenom,
                "age": p.get_age(),
                "fonction": p.fonction
            })
        with open(fichier, "w") as f:
            json.dump(data, f)

    # ----- Charger -----
    def charger_etudiants(self, fichier):
        try:
            with open(fichier, "r") as f:
                data = json.load(f)
                for e in data:
                    etu = Etudiant(e["nom"], e["prenom"], e["age"], e["matricule"], e["niveau"])
                    self.etudiants.append(etu)
        except FileNotFoundError:
            print(f"Fichier {fichier} introuvable.")

    def charger_enseignants(self, fichier):
        try:
            with open(fichier, "r") as f:
                data = json.load(f)
                for e in data:
                    ens = Enseignant(e["nom"], e["prenom"], e["age"], e["specialite"])
                    self.enseignants.append(ens)
        except FileNotFoundError:
            print(f"Fichier {fichier} introuvable.")

    def charger_personnels(self, fichier):
        try:
            with open(fichier, "r") as f:
                data = json.load(f)
                for p in data:
                    pers = Personnel(p["nom"], p["prenom"], p["age"], p["fonction"])
                    self.personnels.append(pers)
        except FileNotFoundError:
            print(f"Fichier {fichier} introuvable.")

    def exporter_bulletins_csv(self, fichier):
        with open(fichier, mode='w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Nom', 'Prénom', 'Cours', 'Note']) 
            for cours in self.cours:
                for etu in cours.etudiants:
                    if hasattr(etu, 'notes'):
                        for note in etu.notes:
                            if note.cours == cours:
                                writer.writerow([etu.nom, etu.prenom, cours.nom, note.get_note()])






    

