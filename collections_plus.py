def build_index(ecole):
    ecole.idx_etudiants = {e.matricule: e for e in ecole.etudiants}
    ecole.idx_cours     = {c.code: c for c in ecole.cours}
    return ecole

def get_etudiant(ecole, matricule):
    return ecole.idx_etudiants.get(matricule)

def get_cours(ecole, code):
    return ecole.idx_cours.get(code)
