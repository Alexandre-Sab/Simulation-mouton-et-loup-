from random import randint

class Tribu:
    def __init__(self, nb_betes, dimension_monde, classe_animal):
        self.nb_betes = nb_betes
        self.dimension_monde = dimension_monde
        self.classe_animal = classe_animal
        self.groupe = [classe_animal(dimension_monde) for i in range(nb_betes)]
        self.petits = []

    def clonage(self):
        self.petits = []
        for animal in self.groupe:
            # Vérifier si l'animal a assez d'énergie pour se reproduire
            if animal.energie > 1 and randint(1, 100) <= animal.taux_reproduction:
                # Diviser l'énergie par 2
                animal.energie //= 2
                self.nb_betes += 1
                # Créer un nouvel animal dans une case adjacente (ou même position)
                direction_i = randint(-1, 1)
                direction_j = randint(-1, 1)
                new_i = (animal.position[0] + direction_i) % self.dimension_monde
                new_j = (animal.position[1] + direction_j) % self.dimension_monde
                petit = self.classe_animal(self.dimension_monde)
                petit.position = (new_i, new_j)
                # Ajouter le petit à la liste des nouveaux animaux
                self.petits.append(petit)

        self.groupe.extend(self.petits)
        return self.petits