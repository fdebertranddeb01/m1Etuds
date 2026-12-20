# 20261219 : titi: fini: gui: V2 ==> programme fini
# 20261219 : titi: en cours: gui: V2
# 20261219 : toto: fini: model : complet ok
# 20261219 : toto: encours: model : joue partie sur console
# 20261219 : titi: fini: gui V1
# 20261219 : toto: fini: gui: init
# 20261219 : toto: en cours: gui: init
# 20261219 : titi : fini : model : jouer et jouable
# 20261219 : titi : fini: model initial
# 20261219 : titi : en cours: model initial
# 20261219 : toto+titi : fini : def initiale du modèle
# 20261219 : toto+titi : en cours : def initiale du modèle


#------------- définition du modèle
# matrice 8x8 de case, chaque case est vide,blanc, ou noir
# joueur courant
#
# class Othello
# damier : list[list[int]]
# chaque case : 0 : vide ; 1 : noir ; 2 : blanc
# joueur courant : int : 1 : noir ; 2 : blanc

import PySide6.QtWidgets as qtw
import random

#--------------------- Model
class Othello:
    def __init__(self,damier : list[list[int]] = None,joueur_courant : int = 1):
        if damier == None:
            self._damier = [[0 for _ in range(8)] for _ in range(8)]
            self.set_case(3,3,1)
            self.set_case(3,4,2)
            self.set_case(4,3,2)
            self.set_case(4,4,1)
        else :
            self._damier = damier
        self._joueur_courant = joueur_courant

    @property
    def joueur_courant(self):
        return self._joueur_courant

    @joueur_courant.setter
    def joueur_courant(self,joueur_courant : int):
        self._joueur_courant = joueur_courant

    def get_case(self,lig : int,col :int) -> int:
        return self._damier[lig][col]

    def set_case(self,lig : int,col :int,val :int):
        self._damier[lig][col] = val

    def rep_case(self,code : int) -> str:
        if code == 0:
            return "."
        elif code == 1:
            return "X"
        else:
            return "O"

    def __str__(self) -> str:
        res = ""
        for lig in range(8):
            for col in range(8):
               res += self.rep_case(self.get_case(lig,col))
            res = res + "\n"
        return res

    def dans_damier(self,lig : int,col : int) -> bool:
        return lig >= 0 and lig < 8 and col >= 0 and col < 8

    def adversaire(self,joueur : int) -> int:
        return 3 - joueur

    def compte_pions(self,joueur : int) -> int:
        res = 0;
        for lig in range(8):
            for col in range(8):
                if self.get_case(lig,col) == joueur:
                    res += 1
        return res

    def jouable_direction(self,lig : int,col : int,dlig :int,dcol : int,joueur : int) -> bool:
        cur_lig = lig + dlig
        cur_col = col + dcol
        nbrAdversaire = 0
        while self.dans_damier(cur_lig,cur_col) and self.get_case(cur_lig,cur_col) == self.adversaire(joueur):
            nbrAdversaire += 1
            cur_lig = cur_lig + dlig
            cur_col = cur_col + dcol
        if nbrAdversaire > 0 and self.dans_damier(cur_lig,cur_col) and self.get_case(cur_lig,cur_col) == joueur:
            return True
        else:
            return False

    def jouable(self,lig : int,col : int,joueur :int) -> bool:
        """teste si une case est jouable"""
        # la case doit être vide
        res = False
        if self.get_case(lig,col) == 0 :
            res = False
            for dlig in range (-1,2):
                for dcol in range (-1,2):
                    if not (dlig == 0 and dcol == 0):
                        res = res or self.jouable_direction(lig,col,dlig ,dcol,joueur)
        return res

    def positions_jouable(self,joueur : int) -> list[tuple[int,int]]:
        res = []
        for lig in range(8):
            for col in range(8):
                if self.jouable(lig,col,joueur):
                    res.append((lig,col))
        return res

    def au_moins_un_jouable(self,joueur : int) -> bool:
        return len(self.positions_jouable(joueur)) != 0

    def partie_finie(self):
        return not (self.positions_jouable(1) or self.positions_jouable(2))

    def jouer_direction(self,lig : int,col : int,dlig : int,dcol : int,joueur : int) -> None:
        """ !!! suppose que jouable_direction(lig,col,dlig,dcol,joueur) est vrai"""
        cur_lig = lig + dlig
        cur_col = col + dcol
        while self.get_case(cur_lig,cur_col) == self.adversaire(joueur):
            self.set_case(cur_lig,cur_col,joueur)
            cur_lig = cur_lig + dlig
            cur_col = cur_col + dcol

    def jouer(self,lig : int,col : int,joueur :int) -> None:
        """!! suppose que jouer(lig,col,joueur) est vrai"""
        for dlig in range(-1, 2):
            for dcol in range(-1, 2):
                if not (dlig == 0 and dcol == 0):
                    if self.jouable_direction(lig,col,dlig,dcol,joueur):
                        self.jouer_direction(lig,col,dlig,dcol,joueur)
        self.set_case(lig,col,joueur)

    def humain_joue(self) -> tuple[int,int]:
        """suppose qu'il y a au moins une case jouable"""
        print(f"joueur {self.rep_case(self.joueur_courant)} : à vous de jouer")
        ok = False
        while not ok:
            lig = int(input("ligne (1-8)")) -1
            col = int(input("col (1-8)")) -1
            if not self.jouable(lig,col,self.joueur_courant):
                print("position invalide")
            else :
                ok = True
        return (lig,col)

    def ordi_joue(self) -> tuple[int,int]:
        """ suppose qu'il y a au moins une case jouable"""
        possibles = self.positions_jouable(self.joueur_courant)
        return random.choice(possibles)

    def continue_partie(self):
        while not self.partie_finie():
            print(self)
            if not self.au_moins_un_jouable(self.joueur_courant):
                print(f"le joueur {self.rep_case(self.joueur_courant)} doit passer")
            else :
                if self.joueur_courant == 1:
                    pos = self.humain_joue()
                else :
                    pos = self.ordi_joue()
                self.jouer(pos[0],pos[1],self.joueur_courant)
            self.joueur_courant = self.adversaire(self.joueur_courant)
        print("partie finie")
        nNoir = self.compte_pions(1)
        nBlanc = self.compte_pions(2)
        print(f"Noir : {nNoir} ; Blanc : {nBlanc}")
        if nNoir == nBlanc:
            print("match nul")
        elif nNoir > nBlanc:
            print("Noir Gagne")
        else:
            print("Blanc Gagne")

def joue_partie() -> None :
    oth = Othello()
    oth.continue_partie()


#---------------------- GUI
# principe Model, Vue, Controleur
# ici Vue = Controleur

class BoutonCase(qtw.QPushButton):
    def __init__(self,main : VuePrincipale,lig : int,col : int):
        super().__init__()
        self._main = main
        self._lig = lig
        self._col = col
        self.clicked.connect(self.doJouer)
        self.updateView()

    def doJouer(self) -> None:
        model = self._main.model
        if model.jouable(self._lig,self._col,model.joueur_courant) :
            model.jouer(self._lig ,self._col,model.joueur_courant)
            if model.partie_finie() :
                self._main.statusBar().showMessage("partie finie")
            else :
                model.joueur_courant = model.adversaire(model.joueur_courant)
                if model.au_moins_un_jouable(model.joueur_courant) :
                    coup = model.ordi_joue()
                    model.jouer(coup[0],coup[1],model.joueur_courant)
                    model.joueur_courant = model.adversaire(model.joueur_courant)
                else :
                    self._main.statusBar().showMessage("l'ordinateur passe")
            self._main.updateView()
        else:
            self._main.statusBar().showMessage("coup non valide")

    def updateView(self):
        model = self._main.model
        contenu = model.get_case(self._lig ,self._col)
        if contenu == 0 :
            self.setText(".")
        elif contenu == 1 :
            self.setText("X")
        else:
            self.setText("O")

class DamierRep(qtw.QFrame):
    def __init__(self,main : VuePrincipale):
        super().__init__()
        self._main = main
        self._cases = []
        for lig in range(8):
            ligne = []
            for col in range(8):
                ligne.append(BoutonCase(self._main,lig,col))
            self._cases.append(ligne)
        self._layout = qtw.QGridLayout()
        self.setLayout(self._layout)
        for lig in range(8):
            for col in range(8):
                self._layout.addWidget(self._cases[lig][col],lig,col)

    def updateView(self):
        for lig in range(8):
            for col in range(8):
                self._cases[lig][col].updateView()

class VuePrincipale(qtw.QMainWindow) :
    def __init__(self,model : Othello) :
        super().__init__()
        self._model = model
        self._damier = DamierRep(self)

        self.setCentralWidget(self._damier)

    @property
    def model(self) -> Othello :
        return self._model

    def updateView(self):
        self._damier.updateView()

def gogogo() -> None :
    app = qtw.QApplication([])
    oth = Othello()
    window = VuePrincipale(oth)
    window.show()
    app.exec()




if __name__ == "__main__":
    # joue_partie()
    gogogo()


