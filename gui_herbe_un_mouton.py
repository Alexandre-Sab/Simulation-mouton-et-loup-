import tkinter
import time
from random import randint, random
from classe_monde import *
from classe_mouton import *


LARGEUR_FENETRE = 800
HAUTEUR_FENETRE = 800
RAFRAICHISSEMENT = 0.25
##couleur_brun = "#F5F5DC"
couleur_vert = "#149414"
couleurs_monde = ["#625933", "#88795D", "#A4A477", "#70793B", "#459f1D", "#63C429", "#2B9E2B",
                  "#149414"]  # "#47572E", "#384621"


def simulation():
    global canvas, fenetre
    # Dessin initial du Monde

    l_case = int(l_univers / monde.dimension)  # dimension d'un case du monde en pixels (14 avec les donnÃ©es initiales)
    h_case = int(h_univers / monde.dimension)

    sprites_monde = []
    x = 0
    y = 0
    for i in range(monde.dimension):
        sprites_monde_ligne = []
        for j in range(monde.dimension):
            indice = min(int((monde.carte[i][j] // 5)), len(couleurs_monde) - 1)
            # attention au 5 ligne prÃ©cÃ©dente, pour correspondre Ã  5 * 7 couleurs = 35 durÃ©e_repousse
            couleur = couleurs_monde[indice]
            sprites_monde_ligne.append(canvas.create_rectangle(x, y,
                                                               x + l_case, y + h_case,
                                                               fill=couleur, outline=couleur))  #
            x = x + l_case
        sprites_monde.append(sprites_monde_ligne)
        x = 0
        y = y + l_case

    sprite_mouton = canvas.create_oval(y * l_case + 1, x * h_case + 1,
                                       (y + 1) * l_case - 1, (x + 1) * h_case - 1,
                                       fill="white", outline="white")

    while True:
        # A COMPLETER Partie mÃ©tier : l'herbe
        monde.herbe_meurt()
        monde.herbe_repousse()
        # A COMPLETER
        # Partie mÃ©tier : le moutons se dÃ©place, dÃ©pense de l'Ã©nergie, mange Ã©ventuellement
        # Dans cette partie, on ne fait pas mourir l'unique mouton, et il ne se reproduit pas non plus
        # Ceci pour limiter la difficultÃ© de la gestion de plusieurs moutons.
        # Partie graphique : mise Ã  jour de la position des sprites des moutons vivants :
        x = mouton.position[0]
        y = mouton.position[1]
        mouton.deplacement(dimension_monde)
        mouton.fatigue()
        if monde.bon_manger(x, y):
            mouton.mange()
            monde.herbe_mangee(x, y)

        canvas.coords(sprite_mouton, y * l_case + 1, x * h_case + 1,
                      (y + 1) * l_case - 1, (x + 1) * h_case - 1)
        # print("sprite mouton en : ", x, y)
        print("sprite mouton en : ", x, y)
        # A COMPLETER Partie mÃ©tier : mise Ã  jour de l'ancienne position du mouton
        mouton.position_anterieure = mouton.position

        # Partie graphique : mise Ã  jour de la couleur de l'herbe
        for i in range(monde.dimension):
            for j in range(monde.dimension):
                indice = min(int((monde.carte[i][j] // 5)), len(couleurs_monde) - 1)
                couleur = couleurs_monde[indice]
                a_modifier = sprites_monde[i][j]
                canvas.itemconfigure(a_modifier, fill=couleur, outline=couleur)

        ##Partie graphique : mise Ã  jour des compteurs
        label_nb_herbe.configure(text="Cases comestibles : " + str(monde.nb_herbe()))

        fenetre.update()
        time.sleep(RAFRAICHISSEMENT)


l_univers = LARGEUR_FENETRE - 100
h_univers = HAUTEUR_FENETRE - 100
dimension_monde = 50
taille_monde = 50
nb_moutons = 50
monde = Monde(taille_monde)  # Monde de taille 50 x 50, modifiable suivant la puissance de l'ordinateur
mouton = Mouton(taille_monde)

fenetre = tkinter.Tk()
fenetre.title("Simulation Ã©cologique")
fenetre.geometry(f'{LARGEUR_FENETRE}x{HAUTEUR_FENETRE}')

canvas = tkinter.Canvas(fenetre, width=l_univers, height=h_univers)
canvas.pack(anchor=tkinter.CENTER, expand=True)
label_nb_herbe = tkinter.Label(fenetre, text="Cases comestibles : " + str(monde.nb_herbe()))
label_nb_herbe.pack()
label_nb_moutons = tkinter.Label(fenetre, text="Nombre de moutons : 1")
label_nb_moutons.pack()

simulation()