import streamlit as st

st.title("Aliou Balde")

col1, col2 = st.columns([1, 2])

#  COLONNE GAUCHE
with col1:
    st.subheader(" Profil")
    st.write(" Technicien supérieur en sciences agricoles et alimentaires")
    st.write(" Dakar, Sénégal")
    
    st.write(" Email :alb75574@mail.com")

    st.subheader(" Objectif professionnel")
    st.write("""
    Contribuer au développement du secteur agroalimentaire en mettant en
    pratique mes compétences techniques pour améliorer la production,
    la transformation et la qualité des produits agricoles.
    """)

#  COLONNE DROITE
with col2:
    st.subheader(" Diplomes")
    st.write("""
    - Licence en Sciences Agricoles et Alimentaires  
    - Baccalauréat S2
    """)

    st.subheader(" Compétences")
    st.write("""
    - Analyse des systèmes agricoles  
    - Transformation et conservation des aliments  
    - Gestion de projet agricole  
    - Utilisation de base des outils informatiques
    """)

    st.subheader(" Compétences techniques")
    st.write("""
    - Python (bases de programmation et analyse de données)  
    - Microsoft Word (rédaction de documents professionnels)  
    - Microsoft Excel (tableaux, calculs, analyse de données)  
    - Microsoft PowerPoint (présentations professionnelles)  
    - Techniques de production agricole  
    - Contrôle qualité des produits alimentaires  
    - Notions en agroécologie  
    - Sécurité alimentaire
    """)
    # Projets
    st.header(" Projets")
    st.write(" Étude sur la production agricole au Sénégal")
    st.write(" Projet de transformation de produits locaux")
