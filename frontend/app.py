import streamlit as st
import requests
import json

st.title("Extraction Automatique de CV (Rule-Based)")


uploaded_file = st.file_uploader("Choisissez un CV (PDF ou DOCX)", type=["pdf", "docx"]) 

if uploaded_file and st.button("Analyser le CV"): 
    # Utilisation du loader pendant l'appel API 
    with st.spinner("Analyse en cours..."):
        files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
        # Appel POST vers le backend FastAPI 
        try:
            response = requests.post("http://backend:8000/api/v1/upload-cv", files=files)
            
            if response.status_code == 200:
                st.session_state['cv_data'] = response.json()
            else:
                st.error("Erreur lors de l'extraction : " + str(response.status_code))
        except Exception as e:
            st.error(f"Impossible de contacter le backend : {e}")

#  Résultat (Affichage et modification) 
if 'cv_data' in st.session_state:
    data = st.session_state['cv_data']
    
    st.subheader("Informations extraites")
    
    # Champs modifiables 
    fn = st.text_input("Prénom", data.get('first_name', ''))
    ln = st.text_input("Nom", data.get('last_name', ''))
    em = st.text_input("Email", data.get('email', ''))
    ph = st.text_input("Téléphone", data.get('phone', ''))
    dg = st.text_input("Diplôme", data.get('degree', ''))
    
    final_json = {
        "first_name": fn,
        "last_name": ln,
        "email": em,
        "phone": ph,
        "degree": dg
    }
    
    # Bouton pour télécharger le JSON final
    st.download_button(
        label="Télécharger le JSON final",
        data=json.dumps(final_json, indent=4),
        file_name="cv_extracted.json",
        mime="application/json"
    )