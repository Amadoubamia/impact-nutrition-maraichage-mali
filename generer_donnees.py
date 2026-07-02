"""
Génère un jeu de données d'enquête d'impact simulé pour le tableau de bord.
Programme Nutrition & Maraîchage — comparaison Traitement vs Contrôle sur 12 mois.
Produit : donnees_enquete_impact_mali.csv
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

REGIONS = ['Ségou', 'Sikasso', 'Mopti', 'Koulikoro', 'Kayes']
GROUPES = ['Traitement', 'Contrôle']
MENAGES_PAR_CELLULE = 40          # ménages par région et par groupe
MOIS = range(1, 13)

# Effet du programme : trajectoire de progression (mois 1 -> 12), de 0 à 1
def progression(mois):
    return (mois - 1) / 11.0

lignes = []
menage_id = 0
for region in REGIONS:
    # petit effet fixe régional pour rendre les régions distinctes
    biais_region_rev = rng.normal(0, 3000)
    biais_region_sca = rng.normal(0, 1.5)
    for groupe in GROUPES:
        for _ in range(MENAGES_PAR_CELLULE):
            menage_id += 1
            base_rev = 45000 + biais_region_rev + rng.normal(0, 4000)
            base_sca = 28 + biais_region_sca + rng.normal(0, 2.5)
            for mois in MOIS:
                p = progression(mois)
                if groupe == 'Traitement':
                    gain_rev = 27000 * p        # +27 000 FCFA à terme
                    gain_sca = 24 * p           # SCA 28 -> ~52
                else:
                    gain_rev = 7000 * p         # progression naturelle faible
                    gain_sca = 6 * p            # SCA 28 -> ~34
                revenu = base_rev + gain_rev + rng.normal(0, 2500)
                sca = base_sca + gain_sca + rng.normal(0, 1.8)
                lignes.append({
                    'Menage_ID': menage_id,
                    'Region': region,
                    'Mois': mois,
                    'Groupe': groupe,
                    'Revenu_Mensuel_FCFA': int(max(0, round(revenu))),
                    'Score_Consommation_Alimentaire': round(float(max(0, sca)), 1),
                })

df = pd.DataFrame(lignes)
df.to_csv('donnees_enquete_impact_mali.csv', index=False, encoding='utf-8')
print(f"{len(df)} lignes écrites dans donnees_enquete_impact_mali.csv")
print(df.groupby(['Groupe'])[['Revenu_Mensuel_FCFA', 'Score_Consommation_Alimentaire']].mean().round(1))
