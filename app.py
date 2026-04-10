import streamlit as st
import pdfplumber
import json

# Configuration de la page
st.set_page_config(page_title="IA Recruitment Assistant", page_icon="🚗")
st.title("🚗 Agent IA : Tri de CV Automobile")
st.write("Analyse automatique selon la fiche de poste : Chargé de Recrutement")

# 1. Chargement des critères depuis votre JSON
with open('criteria.json', 'r') as f:
    criteria = json.load(f)

# 2. Zone d'upload du CV
uploaded_file = st.file_uploader("Choisissez un CV (format PDF)", type="pdf")

if uploaded_file is not None:
    # Extraction du texte
    with pdfplumber.open(uploaded_file) as pdf:
        text = ""
        for page in pdf.pages:
            text += page.extract_text()
    
    # Calcul du score
    score = 0
    found_elements = []

    # Logique de tri simple
    for cat, keywords in criteria.items():
        for word in keywords:
            if word.lower() in text.lower():
                score += 25  # Pondération simple pour l'exemple
                found_elements.append(f"✅ {cat.capitalize()} : {word}")
                break

    # 3. Affichage des résultats (L'interface)
    st.divider()
    st.subheader(f"Résultat de l'analyse : {score}/100")
    
    if score >= 75:
        st.success("Candidat à contacter d'urgence (Profil Match)")
    elif score >= 50:
        st.warning("Candidat intéressant à étudier")
    else:
        st.error("Ne correspond pas aux critères essentiels")

    st.write("### Détails de l'analyse :")
    for item in found_elements:
        st.write(item)
