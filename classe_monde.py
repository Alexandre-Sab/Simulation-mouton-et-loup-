from random import randint

class Monde:

    def __init__(self, dimension):
        self.dimension = dimension
        self.duree_repousse = 35
        self.carte = []
        for i in range(self.dimension):
            ligne = []
            for j in range(self.dimension):
                if randint(0, 1) == 1:
                    ligne.append(self.duree_repousse)
                else:
                    ligne.append(randint(0, self.duree_repousse - 1))
            self.carte.append(ligne)

    def herbe_repousse(self):
        for i in range(len(self.carte)):
            for j in range(len(self.carte[i])):
                self.carte[i][j] += 1

    def herbe_mangee(self,i, j) :
            self.carte[i][j] = 0

    def bon_manger(self,i, j) :
        if self.carte[i][j] >= self.duree_repousse :
            return True
        else:
            return False

    def nb_herbe(self):
        herbe_comestible = 0
        for i in range(len(self.carte)):
            for j in range(len(self.carte[i])):
                if self.carte[i][j] >= self.duree_repousse:
                    herbe_comestible += 1
        return herbe_comestible

    def herbe_meurt(self):
        for i in range(len(self.carte)):
            for j in range(len(self.carte[i])):
                if self.carte[i][j] > self.duree_repousse + 15:
                    self.carte[i][j] = randint(0, self.duree_repousse - 1)



    def __repr__(self):
        return (f"Votre monde comporte une carte : {self.carte}.\n"
                f"Il fait {self.dimension}m² et l'herbe repousse en {self.duree_repousse} secondes.")