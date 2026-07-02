import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Impact Mali", layout="wide")

# Fonction de chargement sécurisée
def charger_donnees():
    nom_fichier = 'donnees_enquete_impact_mali.csv'
    if os.path.exists(nom_fichier):
        return pd.read_csv(nom_fichier)
    else:
        return None

df = charger_donnees()

if df is None:
    st.error("❌ Erreur : Le fichier 'donnees_enquete_impact_mali.csv' est introuvable.")
    st.info("Assurez-vous d'avoir exécuté le premier script Python pour générer les données dans ce dossier.")
else:
    # --- Barre latérale ---
    st.sidebar.header("Filtres")
    regions = df['Region'].unique().tolist()
    selection_regions = st.sidebar.multiselect("Régions", regions, default=regions)

    # Filtrage
    df_filtre = df[df['Region'].isin(selection_regions)]
    df_moyennes = df_filtre.groupby(['Mois', 'Groupe']).mean(numeric_only=True).reset_index()

    # --- KPI d'impact ---
    st.title("📊 Impact Programme Nutrition & Maraîchage")
    
    rev_traitement = df_moyennes[df_moyennes['Groupe'] == 'Traitement']['Revenu_Mensuel_FCFA'].mean()
    rev_controle = df_moyennes[df_moyennes['Groupe'] == 'Contrôle']['Revenu_Mensuel_FCFA'].mean()
    diff = rev_traitement - rev_controle

    col_a, col_b = st.columns(2)
    col_a.metric("Revenu Moyen (Traitement)", f"{int(rev_traitement)} FCFA", f"+{int(diff)} vs Contrôle")
    col_b.metric("SCA Moyen Final", f"{int(df_moyennes[df_moyennes['Mois']==12]['Score_Consommation_Alimentaire'].mean())}")

    # --- Graphiques ---
    fig_sca = px.line(df_moyennes, x='Mois', y='Score_Consommation_Alimentaire', color='Groupe', title="Évolution du Score Nutritionnel")
    st.plotly_chart(fig_sca, use_container_width=True)