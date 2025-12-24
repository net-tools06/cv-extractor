from fastapi import FastAPI, UploadFile, File, HTTPException
from services.pdf_parser import parse_pdf
from services.extractor import extract_info
from models.cv_result import CVResult

app = FastAPI(title="CV Extractor API")

@app.post("/api/v1/upload-cv", response_model=CVResult)
async def upload_cv(file: UploadFile = File(...)):
    # Validation du type de fichier
    if not file.filename.endswith(('.pdf', '.docx')):
        raise HTTPException(status_code=400, detail="Format de fichier non supporté.")
    
    try:
        # Extraction du texte
        content = await file.read()
        raw_text = parse_pdf(content) 
        
        # --- AJOUT DE DÉBOGAGE 
        print(f"\n--- DÉBUT DU TEXTE EXTRAIT ({file.filename}) ---")
        print(raw_text[:1000]) # Affiche les 1000 premiers caractères dans ton terminal
        print("--- FIN DU TEXTE EXTRAIT ---\n")
        # -----------------------------

        # Extraction des infos via Regex
        data = extract_info(raw_text)
        
        # Vérification de ce qui est renvoyé
        print(f"DEBUG - Données extraites : {data}")
        
        return data
    except Exception as e:
        print(f"ERREUR CRITIQUE : {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))