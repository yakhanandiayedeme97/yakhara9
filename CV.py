import streamlit as st

# ----- CONFIG PAGE -----
st.set_page_config(page_title="CV -Yakhara Ndiaye DEME", layout="wide")

# ----- SIDEBAR -----
with st.sidebar:
    st.title("Yakhara Ndiaye DEME")
    st.write("📍  Dakar 20.000 Rufisque")
    st.write("📧 evanishdeme08@gmail.com")
    

# ----- MAIN -----
st.title("Géomaticienne - SIG & Cartographe")

st.write("""
Déterminée, sérieuse, autonome et consciente du travail qui m'attend, 
je suis persuadée que je serais un élément moteur au sein de votre structure.
""")

st.markdown("---")

# ----- FORMATION -----
st.header("🎓 Parcours Académique")
st.write("2025 - Licence en Géomatique - CEDT Sénégal-Inde (G15)")
st.write("2024 - Licence En Multimedia informatique et communication - Université Cheikh Hamidou Kane")

st.markdown("---")

# ----- COMPÉTENCES -----
st.header("🛠 Compétences")
col1, col2 = st.columns(2)

with col1:
    st.write("✔️ Capacité à manipuler PostgreSQL, WampServer pour la création de bases de données")
    st.write("✔️ Traitement d'images de drone avec Agisoft Metashape, PIX4D Mapper, Global Mapper")
    st.write("✔️Connaissance en webmapping")

with col2:
    st.write("✔️ Traitement d'images satellitaires avec Erdas Imagine et ENVI")
    st.write("✔️ Maîtrise des logiciels bureautiques : Word, Excel, PowerPoint, Access")
    st.write("✔️Confection de cartes sur QGIS et ArcGIS")

st.markdown("---")

# ----- EXPERIENCES -----
st.header("🚀 Expériences Académiques")
st.write("📌Traitement de données spatiatiales")
st.write("📌 Analyse et classification des données géographiques")
st.write("📌 Création de cartes thématiques (occupation du sol,topographie,réseau routier")

st.markdown("---")

# ----- LANGUES -----
st.header("🌐 Langues")
st.write("Français – courant")
st.write("Wolof – courant")

st.markdown("---")

# ----- LOISIRS -----
st.header("🎯 Loisirs")
st.write("Lecture")
st.write("Conduire")
