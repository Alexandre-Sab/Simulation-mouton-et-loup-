import tkinter
import time
from random import randint, random
from classe_monde import *
from classe_mouton import *
from classe_loup import *
#from degrade import *
from classe_tribu import *


LARGEUR_FENETRE = 800
HAUTEUR_FENETRE = 800
RAFRAICHISSEMENT = 0.2
##couleur_brun = "#F5F5DC"
couleur_vert = "#149414"
couleurs_monde = ["#625933", "#88795D", "#A4A477", "#70793B", "#459f1D", "#63C429", "#2B9E2B",
                  "#149414"]  # "#47572E", "#384621"


def animation_sprite(liste_animaux, liste_sprites, l_case=None, h_case=None):
    for time in range(20):
        for i in range(liste_animaux):
            animal = liste_animaux[i]
            x = animal.position[0]
            y = animal.position[1]
            x_ancien = animal.position_anterieure[0]
            y_ancien = animal.position_anterieure[1]
            """
            self.position[0] = (self.position[0] + self.direction_mvt_i) % dimension_monde
            self.position[1] = (self.position[1] + self.direction_mvt_j) % dimension_monde
            direction = animal.direction_mvt
            """
            sprite_animal = liste_sprites[i]
            canvas.coords(sprite_animal, (((x + animal.direction_i / (20 - time)) * l_case) % l_univers + 1,
                                          ((y + animal.direction_j / (20 - time)) * h_case) % h_univers + 1,
                                          ((x + animal.direction_i / (20 - time) + 1) * l_case) % l_univers - 1,
                                          ((y + animal.direction_j / (20 - time) + 1) * h_case) % h_univers - 1))
            fenetre.update()
            time.sleep(0.01)
    for i in range(liste_animaux):
        animal = liste_animaux[i]
        x = animal.position[0]
        y = animal.position[1]
        canvas.coords(sprite_animal, x * l_case + 1, y * h_case + 1,
                      (x + 1) * l_case - 1, (y + 1) * h_case - 1)
        fenetre.update()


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
            # attention au 5, pour correspondre Ã  5 * 7 couleurs = 35 durÃ©e_repousse
            couleur = couleurs_monde[indice]
            sprites_monde_ligne.append(canvas.create_rectangle(x, y,
                                                               x + l_case, y + h_case,
                                                               fill=couleur, outline=couleur))  #
            x = x + l_case
        sprites_monde.append(sprites_monde_ligne)
        x = 0
        y = y + l_case

    sprites_moutons = []
    for mouton in troupeau_moutons.groupe:
        x = mouton.position[0]
        y = mouton.position[1]
        beeh = canvas.create_oval(y * l_case + 1, x * h_case + 1,
                                  (y + 1) * l_case - 1, (x + 1) * h_case - 1,
                                  fill="white", outline="white")
        sprites_moutons.append(beeh)

    sprites_loups = []
    for loup in meute_loups.groupe:
        x = loup.position[0]
        y = loup.position[1]
        ouhouh = canvas.create_oval(y * l_case + 1, x * h_case + 1,
                                    (y + 1) * l_case - 1, (x + 1) * h_case - 1,
                                    fill="black", outline="black")
        sprites_loups.append(ouhouh)

    while True:
        # Partie mÃ©tier : l'herbe
        monde.herbe_repousse()
        monde.herbe_meurt()
        # Partie mÃ©tier : les moutons se dÃ©placent, dÃ©pensent de l'Ã©nergie, mangent
        moutons_morts = []  # cette liste contient les objets Mouton qui meurent
        for mouton in troupeau_moutons.groupe:
            mouton.deplacement(monde.dimension)
            mouton.fatigue()
            x = mouton.position[0]
            y = mouton.position[1]
            if monde.bon_manger(x, y):
                mouton.mange()
                monde.herbe_mangee(x, y)
            if mouton.energie <= 0:
                moutons_morts.append(mouton)

        # Partie mÃ©tier : les loups se dÃ©placent, dÃ©pensent de l'Ã©nergie, mangent Ã©ventuellement
        # attention un loup ne peut manger un mouton que si ce dernier a une Ã©nergie strictement positive
        loups_morts = []
        for loup in meute_loups.groupe:
            loup.deplacement(monde.dimension)
            loup.fatigue()

        x = loup.position[0]
        y = loup.position[1]
        for mouton in troupeau_moutons.groupe:
            x = mouton.position[0]
            y = mouton.position[1]
            if loup.position == mouton.position and mouton.energie > 0 :
                loup.mange()
                moutons_morts.append(mouton)

            if loup.energie <= 0:
                loups_morts.append(loup)

        # Partie mÃ©tier : suppression des moutons et des loups morts de faim
        for mouton in moutons_morts:
            troupeau_moutons.groupe.remove(mouton)
            troupeau_moutons.nb_betes -= 1

        for loup in loups_morts:
            meute_loups.groupe.remove(loup)
            meute_loups.nb_betes -= 1
        # Partie graphique : supression des sprites des moutons et des loups morts :
        for mouton in moutons_morts:
            sprite_m = sprites_moutons[moutons_morts.index(mouton)]
            canvas.delete(sprite_m)
            sprites_moutons.remove(sprite_m)

        for loup in loups_morts:
            sprite_l = sprites_loups[loups_morts.index(loup)]
            canvas.delete(sprite_l)
            sprites_loups.remove(sprite_l)

        # Partie mÃ©tier : reproduction des moutons et des loups A MODIFIER
        agneaux = []
        louveteaux = []

        nouveaux_agneaux = troupeau_moutons.clonage()
        for agneau in nouveaux_agneaux:
            agneaux.append(agneau)

        nouveaux_louveteaux = meute_loups.clonage()
        for louveteau in nouveaux_louveteaux:
            louveteaux.append(louveteau)

        # Partie graphique : ajout des sprites des agneaux et louveteaux
        for agnel in agneaux:
            x = agnel.position[0]
            y = agnel.position[1]
            beeh = canvas.create_oval(y * l_case + 1, x * h_case + 1,
                                      (y + 1) * l_case - 1, (x + 1) * h_case - 1,
                                      fill="white", outline="white")
            sprites_moutons.append(beeh)

        for loupiot in louveteaux:
            x = loupiot.position[0]
            y = loupiot.position[1]
            ouhouh = canvas.create_oval(y * l_case + 1, x * h_case + 1,
                                        (y + 1) * l_case - 1, (x + 1) * h_case - 1,
                                        fill="black", outline="black")
            sprites_loups.append(ouhouh)

        # Partie graphique : mise Ã  jour de la position des sprites des moutons et des loups vivants :
        for i in range(len(troupeau_moutons.groupe)):
            mouton = troupeau_moutons.groupe[i]
            x = mouton.position[0]
            y = mouton.position[1]
            sprite_m = sprites_moutons[i]
            canvas.coords(sprite_m, y * l_case + 1, x * h_case + 1,
                          (y + 1) * l_case - 1, (x + 1) * h_case - 1)
            # print("sprite mouton en : ", x, y)
        for i in range(len(meute_loups.groupe)):
            loup = meute_loups.groupe[i]
            x = loup.position[0]
            y = loup.position[1]
            sprite_l = sprites_loups[i]
            canvas.coords(sprite_l, y * l_case + 1, x * h_case + 1,
                          (y + 1) * l_case - 1, (x + 1) * h_case - 1)

        # Partie graphique : mise Ã  jour de la couleur de l'herbe
        for i in range(monde.dimension):
            for j in range(monde.dimension):
                indice = min(int((monde.carte[i][j] // 5)), len(couleurs_monde) - 1)
                couleur = couleurs_monde[indice]
                a_modifier = sprites_monde[i][j]
                canvas.itemconfigure(a_modifier, fill=couleur, outline=couleur)

        #        #Partie graphique : mise Ã  jour des compteurs
        label_nb_herbe.configure(text="Cases comestibles : " + str(monde.nb_herbe()))
        label_nb_moutons.configure(text="Nombre de moutons : " + str(troupeau_moutons.nb_betes))
        label_nb_loups.configure(text="Nombre de loups : " + str(meute_loups.nb_betes))

        fenetre.update()
        time.sleep(RAFRAICHISSEMENT)


l_univers = LARGEUR_FENETRE - 100
h_univers = HAUTEUR_FENETRE - 100
taille_monde = 50
nb_moutons = 50
nb_loups = 20
monde = Monde(taille_monde)  # Monde de taille 50 x 50, modifiable suivant la puissance de l'ordinateur
troupeau_moutons = Tribu(nb_moutons, taille_monde, Mouton)
meute_loups = Tribu(nb_loups, taille_monde, Loup)

fenetre = tkinter.Tk()
fenetre.title("Simulation Ã©cologique")
fenetre.geometry(f'{LARGEUR_FENETRE}x{HAUTEUR_FENETRE}')

canvas = tkinter.Canvas(fenetre, width=l_univers, height=h_univers)
canvas.pack(anchor=tkinter.CENTER, expand=True)
label_nb_herbe = tkinter.Label(fenetre, text="Cases comestibles : " + str(monde.nb_herbe()))
label_nb_herbe.pack()
label_nb_moutons = tkinter.Label(fenetre, text="Nombre de moutons : " + str(troupeau_moutons.nb_betes))
label_nb_moutons.pack()
label_nb_loups = tkinter.Label(fenetre, text="Nombre de loups : " + str(meute_loups.nb_betes))
label_nb_loups.pack()

simulation()
