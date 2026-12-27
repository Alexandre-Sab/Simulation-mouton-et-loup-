# -*- coding: utf-8 -*-
"""

@author: Fred
"""

import tkinter
import time
from random import randint, random
from classe_monde import *

LARGEUR_FENETRE = 800
HAUTEUR_FENETRE = 800
RAFRAICHISSEMENT = 0.5

couleurs_monde = ["#625933", "#88795D", "#A4A477", "#70793B", "#459f1D", "#63C429", "#149414"]  # "#47572E", "#384621"


def simulation():
    global canvas, fenetre
    # Dessin initial du Monde

    l_case = int(
        l_univers / monde.dimension)  # dimension d'une case du monde en pixels (14 avec les donnÃ©es initiales)
    h_case = int(h_univers / monde.dimension)

    sprites_monde = []
    x = 0
    y = 0
    for i in range(monde.dimension):
        sprites_monde_ligne = []
        for j in range(monde.dimension):
            indice = min(int((monde.carte[i][j] // 5)), len(couleurs_monde) - 1)
            # le 5 en ligne prÃ©cÃ©dente correspond Ã  5 * 7 couleurs = 35 durÃ©e_repousse. AprÃ¨s 35 la couleur est le vert final "#149414"
            couleur = couleurs_monde[indice]
            sprites_monde_ligne.append(canvas.create_rectangle(x, y,
                                                               x + l_case, y + h_case,
                                                               fill=couleur, outline=couleur))
            x = x + l_case
        sprites_monde.append(sprites_monde_ligne)
        x = 0
        y = y + l_case

    while True:
        # A COMPLETER Partie mÃ©tier : l'herbe
        monde.herbe_repousse()
        monde.herbe_meurt()
        # Partie graphique : mise Ã  jour de la couleur de l'herbe
        label_nb_herbe.configure(text="Cases comestibles : " + str(monde.nb_herbe()))
        for i in range(monde.dimension):
            for j in range(monde.dimension):
                indice = min(int((monde.carte[i][j] // 5)), len(couleurs_monde) - 1)
                couleur = couleurs_monde[indice]
                a_modifier = sprites_monde[i][j]
                canvas.itemconfigure(a_modifier, fill=couleur, outline=couleur)

        fenetre.update()
        time.sleep(RAFRAICHISSEMENT)


l_univers = LARGEUR_FENETRE - 100
h_univers = HAUTEUR_FENETRE - 100
monde = Monde(50)  # Monde de taille 50 x 50, modifiable suivant la puissance de l'ordinateur

fenetre = tkinter.Tk()
fenetre.title("Simulation Ã©cologique")
fenetre.geometry(f'{LARGEUR_FENETRE}x{HAUTEUR_FENETRE}')

canvas = tkinter.Canvas(fenetre, width=l_univers, height=h_univers)
canvas.pack(anchor=tkinter.CENTER, expand=True)
label_nb_herbe = tkinter.Label(fenetre, text="Cases comestibles : " + str(monde.nb_herbe()))
label_nb_herbe.pack()

simulation()
