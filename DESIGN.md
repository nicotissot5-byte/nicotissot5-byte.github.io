---
name: Portfolio Nicolas Tissot
description: Le profil d'un élève-ingénieur imprimé comme la datasheet d'un composant.
colors:
  paper: "#ffffff"
  ink: "#121212"
  ink-muted: "#454545"
  hairline: "#c9c9c9"
  band: "#ececec"
  figure-ground: "#f4f4f2"
  datasheet-red: "#c8102e"
  datasheet-red-deep: "#a50d26"
typography:
  display:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(2.5rem, 7.4vw, 5.6rem)"
    fontWeight: 800
    lineHeight: 0.92
    letterSpacing: "-0.035em"
  project-title:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(1.45rem, 2.6vw, 2rem)"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "-0.02em"
  section-heading:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(1.05rem, 1.6vw, 1.2rem)"
    fontWeight: 800
    letterSpacing: "0.035em"
  body:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.55
    fontFeature: "tnum"
  value:
    fontFamily: "JetBrains Mono, ui-monospace, monospace"
    fontSize: "0.86rem"
    fontWeight: 400
rounded:
  none: "0px"
spacing:
  gutter: "clamp(1rem, 4vw, 3.5rem)"
  section: "clamp(2.5rem, 6vw, 4.5rem)"
  row: "0.42rem 0.6rem"
components:
  button-primary:
    backgroundColor: "{colors.datasheet-red}"
    textColor: "{colors.paper}"
    rounded: "{rounded.none}"
    padding: "0.78rem 1.15rem"
  button-primary-hover:
    backgroundColor: "{colors.datasheet-red-deep}"
    textColor: "{colors.paper}"
  button-ghost:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0.78rem 1.15rem"
  button-ghost-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  diagram-block:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0.5rem 0.7rem"
  diagram-block-active:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  table-head:
    backgroundColor: "{colors.band}"
    textColor: "{colors.ink}"
---

# Design System: Portfolio Nicolas Tissot

## Overview

**North star : la fiche technique.** Le site se lit comme la première page d'une datasheet de composant : un bandeau avec la référence, un filet rouge, des caractéristiques, un schéma bloc, puis des « exemples d'application » chiffrés et un historique des révisions. Le recruteur juge sur des valeurs mesurées, pas sur des adjectifs.

Caractéristiques clés :
- Papier blanc, encre noire, un seul rouge.
- Filets pleins et tableaux à lignes ; aucun arrondi, aucune ombre.
- Sections numérotées comme une datasheet (1 Description … 8 Informations de commande).
- Photos montrées entières, sur fond de figure, avec légende « Fig. n ».

## Colors

### Primary
- **Datasheet red `#c8102e`** : filet du bandeau et du pied de page, numéros de section, action principale (Télécharger le CV, Écrire un e-mail), sélection de texte, anneau de focus.

### Neutral
- **Paper `#ffffff`** fond de page, **Ink `#121212`** texte et filets, **Ink muted `#454545`** légendes et références, **Hairline `#c9c9c9`** lignes de tableau, **Band `#ececec`** en-têtes de tableau et bande de sous-titre, **Figure ground `#f4f4f2`** fond des figures et projet éclairé.

### Named Rules
**The One Red Rule.** Le rouge sert au filet, aux numéros et à l'action. Jamais à un fond de section, jamais à du texte courant.

**The Shape Not Hue Rule.** L'état d'un bloc du schéma se lit à son remplissage (encre pleine) et au trait de sa broche (pointillé au repos, plein une fois choisi), jamais à la couleur seule.

## Typography

Archivo (variable, auto-hébergée) pour tout le texte ; JetBrains Mono seulement pour les références, dates et valeurs mesurées. Chiffres tabulaires partout.

### Hierarchy
- **Display** : le nom, 800, très serré.
- **Section heading** : capitales espacées, numéro rouge en mono, filet de 2 px dessous.
- **Project title** : 800, -0.02em.
- **Body** : 1rem / 1.55, mesure ≤ 65 caractères.
- **Value** : mono 0.86rem dans la colonne « Valeur » des tableaux.

**The Measured Mono Rule.** La mono n'habille que des données : référence de fiche, dates, valeurs, broches du schéma. Jamais un titre ou un paragraphe.

## Layout

Largeur max 1240 px, gouttière fluide. Première page en deux colonnes (description et caractéristiques à gauche, schéma bloc à droite), une seule colonne sous 960 px. Projets : figure 5/12, texte 7/12. Barre de sections collante en haut.

## Elevation & Depth

Aucune ombre. La profondeur vient des filets (6 px rouge, 2 px et 1.5 px encre, 1 px gris) et des fonds de bande et de figure.

## Shapes

Angles droits partout (rayon 0). Puces carrées de 0.42rem. Bordures de 1.5 px pour les cadres, 1 px pour les étiquettes.

## Components

- **Bouton principal** rouge plein ; **bouton secondaire** cadre encre qui s'inverse au survol.
- **Bloc du schéma** : bouton cadré, numéro rouge en mono ; choisi, il passe en encre pleine et éclaire les projets qui le démontrent.
- **Tableau de caractéristiques** : légende en capitales, en-tête sur bande grise, valeurs en mono.
- **Figure** : cadre encre, fond de figure, légende « Fig. n » sur papier.
- **Historique des révisions** : tableau période / étape.

## Do's and Don'ts

- Do show every project with real values from its requirements or its measurements.
- Do keep photos whole, on the figure ground, with a numbered caption.
- Do keep one red action per region.
- Don't add rounded cards, soft shadows or gradients.
- Don't use mono for prose or headings.
- Don't invent levels, ratings or testimonials.
