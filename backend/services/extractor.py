import re

def clean_text(text: str) -> str:
    
    return re.sub(r'\s+', ' ', text).strip()

def extract_info(raw_text: str):
    text_normal = clean_text(raw_text)
    text_lower = text_normal.lower()
    
    # Regex Email
    email = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text_lower)
    
    # Regex Téléphone améliorée
    phone = re.search(r'(\+?\d{1,3}[-.\s]?)?\(?\d{2,4}?\)?[-.\s]?\d{2,4}[-.\s]?\d{2,4}[-.\s]?\d{2,4}', text_normal)
    
    # Extraction simplifiée du Diplôme
    degrees_keywords = ["master", "licence", "bac", "doctorat", "ingénieur", "bts", "dut"]
    found_degree = "Non spécifié"
    for d in degrees_keywords:
        if d in text_lower:
            found_degree = d.capitalize()
            break

    # Tentative pour le nom : on prend souvent ce qui est au tout début du CV
    lines = [l.strip() for l in raw_text.split('\n') if len(l.strip()) > 2]
    name_guess = lines[0] if lines else "À compléter"

    return {
        "first_name": name_guess, # On met la 1ère ligne ici par défaut
        "last_name": "", 
        "email": email.group(0) if email else "Non trouvé",
        "phone": phone.group(0) if phone else "Non trouvé",
        "degree": found_degree
    }