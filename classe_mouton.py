from random import randint

class Mouton:
    def __init__(self, dimension_monde):
        self.gain_nourriture = 3
        self.energie = randint(1, 2 * self.gain_nourriture)
        self.position = (randint(0, dimension_monde - 1), randint(0, dimension_monde - 1))
        self.position_anterieure = self.position
        self.taux_reproduction = 5
        self.direction_mvt = 0
        self.direction_mvt_i = 0
        self.direction_mvt_j = 0

    def fatigue(self):
        self.energie -= 1
        return self.energie

    def mange(self):
        self.energie += self.gain_nourriture
        return self.energie

    def deplacement(self, dimension_monde):

        self.position_anterieure = self.position

        self.direction_mvt = randint(1, 8)


        if self.direction_mvt == 1:
            self.direction_mvt_i, self.direction_mvt_j = -1, -1
        elif self.direction_mvt == 2:
            self.direction_mvt_i, self.direction_mvt_j = -1, 0
        elif self.direction_mvt == 3:
            self.direction_mvt_i, self.direction_mvt_j = -1, 1
        elif self.direction_mvt == 4:
            self.direction_mvt_i, self.direction_mvt_j = 0, 1
        elif self.direction_mvt == 5:
            self.direction_mvt_i, self.direction_mvt_j = 1, 1
        elif self.direction_mvt == 6:
            self.direction_mvt_i, self.direction_mvt_j = 1, 0
        elif self.direction_mvt == 7:
            self.direction_mvt_i, self.direction_mvt_j = 1, -1
        else :
            self.direction_mvt_i, self.direction_mvt_j = 0, -1

        new_i = (self.position[0] + self.direction_mvt_i) % dimension_monde
        new_j = (self.position[1] + self.direction_mvt_j) % dimension_monde



        self.position = (new_i, new_j)

    def maj_pos_anterieure(self):

        self.position_anterieure = self.position
        self.direction_mvt_a = self.direction_mvt
        self.direction_mvt_i_a = self.direction_mvt_i
        self.direction_mvt_j_a = self.direction_mvt_j

    def __repr__(self):
        return f"Mouton à {self.position} - Énergie: {self.energie}"