# Moutons et loups

Simulation écologique en Python : de l’herbe pousse, des moutons la mangent et des loups chassent les moutons. Une interface graphique montre l’évolution en direct.

<p align="center">
  <img src="simulation.png" alt="Simulation : herbe en vert et brun, moutons en blanc, loups en noir" width="400">
</p>

## Sommaire
- [Lire l’interface](#lire-linterface)
- [Les règles](#les-règles)
- [Organisation du code](#organisation-du-code)
- [Lancer la simulation](#lancer-la-simulation)
- [Ce que j’ai appris](#ce-que-jai-appris)

## Lire l’interface
| Élément | Signification |
|---|---|
| Case verte foncée | Herbe prête à être mangée |
| Case brune ou vert clair | Herbe en train de repousser |
| Point blanc | Mouton |
| Point noir | Loup |

Sous la carte, trois compteurs indiquent les cases comestibles, les moutons et les loups.

## Les règles

### Le monde
La carte est une grille de 50 × 50 cases dont les bords se rejoignent : un animal qui sort d’un côté revient de l’autre. L’herbe est comestible à partir de 35 tours de pousse. Au-delà de 50, elle meurt et recommence à pousser.

### Les animaux
À chaque tour, un animal se déplace dans l’une des 8 directions au hasard et perd 1 point d’énergie. À court d’énergie, il meurt.

| | Mouton | Loup |
|---|---|---|
| Population de départ | 50 | 20 |
| Nourriture | Herbe | Moutons |
| Énergie gagnée par repas | 3 | 22 |
| Énergie de départ | 1 à 6 | 1 à 44 |
| Chance de reproduction par tour | 5 % | 5 % |

Lorsqu’un animal se reproduit, son énergie est divisée par deux et un petit apparaît sur sa case ou une case voisine.

## Organisation du code
| Fichier | Rôle |
|---|---|
| `classe_monde.py` | La carte et la pousse de l’herbe |
| `classe_mouton.py` | Le comportement d’un mouton |
| `classe_loup.py` | Le comportement d’un loup |
| `classe_tribu.py` | Un groupe d’animaux et sa reproduction |

Le projet a été construit par étapes, chacune avec son interface :

1. `gui_herbe.py` : l’herbe seule
2. `gui_herbe_un_mouton.py` : un premier mouton
3. `gui_herbe_moutons.py` : un troupeau
4. `gui_herbe_moutons_loups.py` : la simulation complète

## Lancer la simulation
Il faut Python 3 avec Tkinter, inclus dans l’installation habituelle sous Windows.

```bash
python gui_herbe_moutons_loups.py
```

Les populations de départ se règlent à la fin du fichier avec `nb_moutons` et `nb_loups`.

## Ce que j’ai appris
- Représenter les éléments d’une simulation avec des classes
- Faire évoluer un système à partir de règles simples et de hasard
- Relier la logique à une interface Tkinter
- Avancer par étapes, en ajoutant un élément à la fois

## Auteur
Projet réalisé seul par Alexandre Sabater, à partir d’une base de départ fournie (interface de l’herbe signée « Fred »).
