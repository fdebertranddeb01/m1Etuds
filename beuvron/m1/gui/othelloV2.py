""" programme permettant de jouer à l'Othello contre l'ordinateur
avec une interface textuelle (console)
ou une interface graphique réalisée en PySide6"""

import PySide6.QtWidgets as qtw
import PySide6.QtCore as qtc

import random
from enum import Enum
from typing import Optional

#------------ partie modèle : définition des données et opérations
# indépendament de l'interface graphique

# nous n'avons pas vu en cours la notion de "enum" (énumération)
# mais c'est très pratique pour définir un type de données qui ne peut prendre
# que certaines valeurs.
# Couleur est donc un cas particulier de classe, mais qui n'a qu'un nombre fixé d'instances
# (ici 2 instances : NOIR et BLANC) qui sont automatiquement créées lors de la définition 
# de la classe
# on peut faire référence à ces instances avec Couleur.NOM_DE_LA_VALEUR
# donc ici Couleur.NOIR et Couleur.BLANC
class Couleur(Enum):
    """couleur des pions"""
    NOIR = 1
    BLANC = 2

    # comme dans une classe normale, on peut définir des méthodes dans une énumération
    def initiale(self):
        """renvoie l'initiale de la couleur donc "N" pour NOIR et "B" pour BLANC"""
        return self.name[0]

    def adversaire(self):
        """renvoie la couleur adverse"""
        if self == Couleur.NOIR:
            return Couleur.BLANC
        else:
            return Couleur.NOIR

def exemple_utilisation_enum():
    # pour utiliser une valeur de l'énumération, on écrit Couleur.NOM_DE_LA_VALEUR
    c = Couleur.NOIR
    # pour tester si une variable est égale à une valeur de l'énumération
    # on peut simplement utiliser l'opérateur == (égalité)
    if c == Couleur.NOIR:
        print("La couleur est noire")
    # chaque valeur est bien un objet de type Couleur
    print(type(c)) # <enum 'Couleur'>
    # on peut récupérer le nom de la valeur (NOIR ou BLANC) avec l'attribut name
    print(c.name) # NOIR
    # on peut récupérer la valeur entière associée à la valeur de l'énumération
    # avec l'attribut value
    print(c.value) # 1
    # il est impossible de créer une nouvelle valeur de l'énumération
    # ni directement
    # c = Couleur.ROUGE # erreur : AttributeError: 'Couleur' object has no attribute 'ROUGE'
    # ni en utilisant le constructeur de l'énumération
    # c = Couleur(3) # erreur : ValueError: 3 is not a valid Couleur
    # mais on peut tout de même créer une nouvelle couleur valide
    c2 = Couleur(1) # c est maintenant Couleur.NOIR
    # est-ce réellement une nouvelle instance ? non, c'est bien Couleur.NOIR lui même
    # cette façon de faire référence à une des valeurs est donc possible,
    # mais beaucoup moins lisible que Couleur.NOIR et donc à éviter.
    print(c2 is Couleur.NOIR) # True
    # on peut utiliser un for pour parcourir toutes les valeurs de l'énumération
    for coul in Couleur:
        print(coul.name, coul.value)
    # on peut aussi récupérer la liste des valeurs de l'énumération avec la fonction list()
    print(list(Couleur)) # [<Couleur.NOIR: 1>, <Couleur.BLANC: 2>]
    # les méthodes de l'énumération s'appellent comme pour une classe normale
    print(c.initiale()) # N

class Case:
    """ une case contient soit un pion de couleur, soit rien (None)"""
    def __init__(self, contenu : Optional[Couleur] = None):
        self._contenu = contenu
   
    @property
    def contenu(self) -> Optional[Couleur]:
        return self._contenu

    def __str__(self):
        if self.est_vide():
            return "."
        else:
            return self.contenu.initiale()

    def est_vide(self) -> bool:
        return self.contenu is None

    def contient_couleur(self, couleur : Couleur) -> bool:
        """renvoie True si la case contient un pion de la couleur donnée"""
        return self.contenu == couleur

# on va devoir se déplacer dans le damier dans les 8 directions possibles,
# on pourrait utiliser directement des entiers dx et dy 
# mais c'est plus lisible de définir une énumération Direction qui contient les 8 directions possibles
# chaque direction est définie par un couple d'entiers (dx, dy) qui indique le déplacement à effectuer
# et que l'on pourra récupérer avec les propriétés dx et dy de la direction
class Direction(Enum):
    NORD       = ( 0,  1)
    NORD_EST   = ( 1,  1)
    EST        = ( 1,  0)
    SUD_EST    = ( 1, -1)
    SUD        = ( 0, -1)
    SUD_OUEST  = (-1, -1)
    OUEST      = (-1,  0)
    NORD_OUEST = (-1,  1)

    @property
    def dlig(self):
        return self.value[0]

    @property
    def dcol(self):
        return self.value[1]

class Position:
    """ une position est définie par ses coordonnées x et y (entiers)"""
    def __init__(self, lig : int, col : int):
        self._col = col
        self._lig = lig

    @property
    def lig(self) -> int:
        return self._lig

    @property
    def col(self) -> int:
        return self._col

    def __str__(self):
        return f"({self.lig}, {self.col})"

    def bouger(self, direction : Direction) -> 'Position':
        """renvoie la position obtenue en se déplaçant dans la direction donnée"""
        return Position(self.lig + direction.dlig, self.col + direction.dcol)

    def dans_damier(self) -> bool:
        """renvoie True ssi la position est dans le damier (0 <= x < 8 et 0 <= y < 8)"""
        return 0 <= self.lig < 8 and 0 <= self.col < 8
    
class Othello:
    """ un damier est une grille de cases carrée de taille 8x8"""
    def __init__(self):
        self._cases = [[Case() for _ in range(8)] for _ in range(8)]
        # initialisation des 4 pions du centre
        self._cases[3][3] = Case(Couleur.BLANC)
        self._cases[3][4] = Case(Couleur.NOIR)
        self._cases[4][3] = Case(Couleur.NOIR)
        self._cases[4][4] = Case(Couleur.BLANC)

    @property
    def cases(self) -> list[list[Case]]:
        return self._cases

    def __str__(self):
        res = "  | " + " | ".join(str(i) for i in range(1, 9)) + " |\n"
        res += "--" + "+---"*8 + "+\n"
        for lig in range(8):
            res += str(lig + 1) + " | "
            for col in range(8):
                res += str(self.cases[lig][col]) + " | "
            res += "\n"
            res += "--" + "+---"*8 + "+\n"
        return res

    def case(self, position : Position) -> Case:
        """renvoie la case à la position donnée"""
        return self.cases[position.lig][position.col]

    def set_case(self, position : Position, couleur : Couleur) -> None:
        """place un pion de la couleur donnée à la position donnée"""
        self.cases[position.lig][position.col] = Case(couleur)

    # pour pouvoir jouer sur une case, il faut :
    # .que la case soit vide 
    # . on "retourne" au moins un pion adverse dans au moins une direction
    # on retourne un/des pions adverses dans une direction si :
    # . quand on se déplace dans la direction donnée et on rencontre au moins un pion adverse
    # . on rencontre ensuite un pion de la couleur du joueur
    def jouable_direction(self, position : Position, direction : Direction, couleur : Couleur) -> bool:
        """renvoie True ssi le coup est jouable dans la direction donnée"""
        res = False
        # il faut d'abord vérifier que la case est vide
        if self.case(position).est_vide():
            # on se déplace dans la direction donnée
            pos = position.bouger(direction)
            nbr_pions_adverses = 0
            # on compte le nombre de pions adverses rencontrés dans la direction donnée
            while pos.dans_damier() and \
                    not self.case(pos).est_vide() and \
                    self.case(pos).contenu == couleur.adversaire():
                nbr_pions_adverses += 1
                pos = pos.bouger(direction)
            # si 
            # . on a trouvé au moins un pion adverse et 
            # . on est toujours dans le damier et 
            # . la case contient un pion de la couleur donnée
            # alors le coup est jouable dans la direction donnée
            if nbr_pions_adverses > 0 and \
                    pos.dans_damier() and \
                    not self.case(pos).est_vide() and \
                    self.case(pos).contenu == couleur:
                res = True
        return res

    def jouable(self, position : Position, couleur : Couleur) -> bool:
        """renvoie True ssi le coup est jouable dans au moins une direction"""
        res = False
        for direction in Direction:
            if self.jouable_direction(position, direction, couleur):
                res = True
                break
        return res

    # même principe que jouable, mais cette fois on modifie effectivement le damier
    # on suppose que le coup est jouable (on ne vérifie pas) dans la direction donnée
    def jouer_direction(self, position : Position, direction : Direction, couleur : Couleur) -> None:
        """joue le coup dans la direction donnée"""
        # on se déplace dans la direction donnée
        pos = position.bouger(direction)
        # on retourne les pions adverses rencontrés dans la direction donnée
        while pos.dans_damier() and \
                not self.case(pos).est_vide() and \
                self.case(pos).contenu == couleur.adversaire():
            self.set_case(pos, couleur)
            pos = pos.bouger(direction)

    def jouer(self, position : Position, couleur : Couleur) -> None:
        """joue le coup dans toutes les directions"""
        # puis retourne les pions adverses dans toutes les directions jouables
        for direction in Direction:
            if self.jouable_direction(position, direction, couleur):
                self.jouer_direction(position, direction, couleur)
        # fini en plaçant le pion du joueur à la position donnée
        self.set_case(position, couleur)

    def coups_jouables(self, couleur : Couleur) -> list[Position]:
        """renvoie la liste des positions jouables pour la couleur donnée"""
        res = []
        for x in range(8):
            for y in range(8):
                pos = Position(x, y)
                if self.jouable(pos, couleur):
                    res.append(pos)
        return res

    def compte_pions(self, couleur : Couleur) -> int:
        """renvoie le nombre de pions de la couleur donnée"""
        res = 0
        for ligne in self.cases:
            for case in ligne:
                if case.contenu == couleur:
                    res += 1
        return res
    
    def coup_humain(self,couleur : Couleur) -> Position:
        """demande à l'humain de jouer un coup
        suppose qu'au moins un coup est jouable pour l'humain"""
        print(f"Joueur {couleur.name}, à vous de jouer")
        ok = False
        while not ok:
            # on demande à l'humain de saisir les coordonnées du coup
            lig = int(input("Entrez la ligne du coup (1-8) : ")) - 1
            col = int(input("Entrez la colonne du coup (1-8) : ")) - 1
            position = Position(lig, col)
            # on vérifie que le coup est jouable
            if position.dans_damier() and self.jouable(position, couleur):
                ok = True
            else:
                print("Coup non jouable")
        return position

    def coup_ordinateur(self, couleur : Couleur) -> Position:
        """choisit un coup pour l'ordinateur
        suppose qu'au moins un coup est jouable pour l'ordinateur"""
        # on choisit le premier coup jouable trouvé
        # pour l'instant on choisi au hasard parmi les coups jouables
        coups = self.coups_jouables(couleur)
        return random.choice(coups)

    def partie_terminee(self) -> bool:
        """renvoie True ssi la partie est terminée"""
        # rappelez vous qu'une liste vide est évaluée à False et une liste non vide est évaluée à True
        # dans un contexte booléen
        return not self.coups_jouables(Couleur.NOIR) and not self.coups_jouables(Couleur.BLANC)
    
    def continu_partie(self,noir_is_humain : bool,blanc_is_humain : bool,
                    noir_commence : bool = True) -> None:
        """joue une partie d'Othello chacun des joueurs est soit humain soit ordinateur
        en partant d'une position définie par le damier
        le plus souvent, le damier fournit sera le damier initial, 
        mais on peut aussi fournir un damier intermédiaire et poursuivre la partie
        à partir de cette configuration"""
        if noir_commence:
            couleur_courante = Couleur.NOIR
        else:
            couleur_courante = Couleur.BLANC
        humains = [noir_is_humain, blanc_is_humain]
        cur_joueur = 0
        # la partie se termine quand aucun des deux joueurs ne peut jouer
        while not self.partie_terminee():
            print(self)
            if len(self.coups_jouables(couleur_courante)) == 0:
                print(f"Pas de coup jouable pour {couleur_courante.name}")
            else:
                if humains[cur_joueur]:
                    position = self.coup_humain(couleur_courante)
                else:
                    position = self.coup_ordinateur(couleur_courante)
                print(f"Joueur {couleur_courante.name} joue en {position}")
                self.jouer(position, couleur_courante)
            couleur_courante = couleur_courante.adversaire()
            cur_joueur = 1 - cur_joueur
        noirs = self.compte_pions(Couleur.NOIR)
        blancs = self.compte_pions(Couleur.BLANC)
        print(f"Partie terminée : {noirs} pions noirs et {blancs} pions blancs")
        if noirs > blancs:
            print("Le joueur noir a gagné")
        elif noirs < blancs:
            print("Le joueur blanc a gagné")
        else:
            print("Match nul")

    @classmethod
    def partie_complete(cls) -> None:
        """joue une partie complète d'Othello chacun des joueurs est soit humain soit ordinateur
        en partant de la position initiale"""
        damier = cls()
        rep = ""
        while rep not in ["o", "n"]:
            rep = input("Le joueur noir est-il humain ? (o/n) : ")
        noir_is_humain = rep == "o"
        rep = ""
        while rep not in ["o", "n"]:
            rep = input("Le joueur blanc est-il humain ? (o/n) : ")
        blanc_is_humain = rep == "o"
        damier.continu_partie(noir_is_humain, blanc_is_humain)

#------------ partie interface graphique : définition des widgets et de la logique de l'interface
# principes : 
# . on associe le modèle à la vue (la fenêtre principale) et on met à jour la vue en fonction du modèle
# . la vue principale contient des sous-vues (le damier, les paramètres,...) 
#   chaque sous-vue contient une référence vers la vue principale et peut donc accéder au modèle (le damier) via la vue principale
# chaque vue et sous-vue contient une méthode updateView() qui met à jour l'affichage en fonction du modèle (le damier)


class PionRep(qtw.QPushButton):
    def __init__(self, main:VuePrincipale, pos:Position):
        """un PionRep est un bouton qui représente une case du damier
        il a besoin de connaitre sa position dans le damier pour pouvoir jouer un coup quand il est cliqué"""
        super().__init__()
        self._main = main
        self._pos = pos
        self.setFixedSize(50, 50)
        self.clicked.connect(self.doJouer)

    def doJouer(self):
        """gère le clic sur un pion pour jouer un coup"""
        self._main.affiche_message(f"Joueur {self._main.etat.joueur_courant.name} joue en {self._pos}")
        self._main.damier.jouer(self._pos, self._main.etat.joueur_courant)
        self._main.etat.switch_joueur()
        self._main.updateView()
        

    def updateView(self):
        """met à jour l'affichage du pion en fonction de la couleur de la case correspondante"""
        case = self._main.damier.case(self._pos)
        if case.est_vide():
            jouable = self._main.damier.jouable(self._pos, self._main.etat.joueur_courant)
            if jouable:
                if self._main.etat.joueur_courant == Couleur.NOIR:
                    self.setStyleSheet(f"background-color: {self._main.etat.couleur_cases_jouables_noir};")
                else:
                    self.setStyleSheet(f"background-color: {self._main.etat.couleur_cases_jouables_blanc};")
            else:
                self.setStyleSheet(f"background-color: {self._main.etat.couleur_cases_vide};")
        else:
            if case.contenu == Couleur.NOIR:
                self.setStyleSheet(f"background-color: {self._main.etat.couleur_pions_noir};")
            else:
                self.setStyleSheet(f"background-color: {self._main.etat.couleur_pions_blanc};")
        clickable = self._main.etat.joueur_courant_est_humain()
        if clickable:
            clickable = self._main.damier.jouable(self._pos, self._main.etat.joueur_courant)
        self.setEnabled(clickable)


class DamierRep(qtw.QFrame):
    def __init__(self,main:VuePrincipale):
        super().__init__()
        self._main = main
        self._pions = []
        for lig in range(8):
            ligne = []
            for col in range(8):
                pos = Position(lig, col)
                pion = PionRep(main, pos)
                ligne.append(pion)
            self._pions.append(ligne)
        self._layout = qtw.QGridLayout()
        for lig in range(8):
            for col in range(8):
                self._layout.addWidget(self._pions[lig][col], lig, col)
        self.setLayout(self._layout)
        self.updateView()

    def updateView(self):
        """met à jour l'affichage du damier en fonction du modèle (le damier)"""
        for lig in range(8):
            for col in range(8):
                self._pions[lig][col].updateView()
                

class EtatJeu : 
    """ classe qui contient l'état du jeu (qui joue, qui est humain, qui est ordinateur,...)
    il est normalement conseillé de séparer
    . le modèle (les données et les opérations sur les données)
    . la vue (l'interface utilisateur)
    . le contrôleur (la logique de gestion des interactions)
    Ce contrôleur a besoin en général d'information supplémentaires pour connaitre l'état du jeu 
    (qui joue, qui est humain, qui est ordinateur,...) ce qui lui permet de gérer les interactions avec l'utilisateur 
    en fonction de cet état (demander à l'humain de jouer un coup, afficher le résultat de la partie,...)
    Donc avec le principe MVC, (Modèle-Vue-Contrôleur), les infos d'état seraient dans le contrôleur, 
    Dans cette interface simple, il n'y a pas de contrôleur, les actions vont être directement gérées par la vue
    on va donc également associer l'état à la vue principale (la fenêtre principale)
    j'y ajoute quelques informations de configuration : 
    . la couleur des pions noirs
    . la couleur pour indiquer quelles sont les cases jouables par noir
    . la couleur des pions blanc
    . la couleur pour indiquer quelles sont les cases jouables par blanc
    . la couleur des cases vides non jouables
    """
    def __init__(self, noir_is_humain : bool = True, blanc_is_humain : bool= True,
                  joueur_courant : Couleur = Couleur.NOIR,
                  pause_avant_coup_ordi : bool = False,
                  couleur_pions_noir : str = "#0000FF",
                  couleur_cases_jouables_noir = "#C5D3E0",
                  couleur_pions_blanc : str = "#FF0000",
                  couleur_cases_jouables_blanc = "#E0C5C5",
                  couleur_cases_vide ="#E0E0E0"
                  ):
        self._humains = [noir_is_humain, blanc_is_humain]
        self._joueur_courant = joueur_courant
        self._pause_avant_coup_ordi = pause_avant_coup_ordi
        if self._joueur_courant == Couleur.NOIR:
            self._cur_joueur = 0
        else:
            self._cur_joueur = 1
        self._couleur_pions_noir = couleur_pions_noir
        self._couleur_cases_jouables_noir = couleur_cases_jouables_noir
        self._couleur_pions_blanc = couleur_pions_blanc
        self._couleur_cases_jouables_blanc = couleur_cases_jouables_blanc
        self._couleur_cases_vide = couleur_cases_vide

    @property
    def joueur_courant(self) -> Couleur:
        return self._joueur_courant

    @joueur_courant.setter
    def joueur_courant(self, value : Couleur) -> None:
        self._joueur_courant = value
        if self._joueur_courant == Couleur.NOIR:
            self._cur_joueur = 0
        else:
            self._cur_joueur = 1

    @property
    def noir_is_humain(self) -> bool:
        return self._humains[0]

    @noir_is_humain.setter
    def noir_is_humain(self, value : bool) -> None:
        self._humains[0] = value

    @property
    def blanc_is_humain(self) -> bool:
        return self._humains[1]

    @property
    def couleur_pions_noir(self) -> str:
        return self._couleur_pions_noir

    @property
    def couleur_cases_jouables_noir(self) -> str:
        return self._couleur_cases_jouables_noir

    @property
    def couleur_pions_blanc(self) -> str:
        return self._couleur_pions_blanc

    @property
    def couleur_cases_jouables_blanc(self) -> str:
        return self._couleur_cases_jouables_blanc

    @property
    def couleur_cases_vide(self) -> str:
        return self._couleur_cases_vide

    @blanc_is_humain.setter
    def blanc_is_humain(self, value : bool) -> None:
        self._humains[1] = value

    def switch_joueur(self) -> None:
        """change le joueur courant"""
        self._joueur_courant = self._joueur_courant.adversaire()
        self._cur_joueur = 1 - self._cur_joueur

    def joueur_courant_est_humain(self) -> bool:
        """renvoie True ssi le joueur courant est humain"""
        return self._humains[self._cur_joueur]

    def joueur_courant_est_ordinateur(self) -> bool:
        """renvoie True ssi le joueur courant est ordinateur"""
        return not self._humains[self._cur_joueur]

    @property
    def pause_avant_coup_ordi(self) -> bool:
        return self._pause_avant_coup_ordi

    @pause_avant_coup_ordi.setter
    def pause_avant_coup_ordi(self, value : bool) -> None:
        self._pause_avant_coup_ordi = value
        # le fait de faire jouer l'ordi si plus de pause et que c'est son tour est géré par la vue principale

class VueParametres(qtw.QFrame):
    def __init__(self, main:VuePrincipale):
        super().__init__()
        self._main = main
        self._layout = qtw.QVBoxLayout()
        self.setLayout(self._layout)
        self._layout_joueur_courant = qtw.QHBoxLayout()
        self._layout.addLayout(self._layout_joueur_courant)
        self._label_joueur_courant = qtw.QLabel("joueur courant : ")
        self._layout_joueur_courant.addWidget(self._label_joueur_courant)
        self._bouton_couleur_joueur_courant = qtw.QPushButton()
        self._bouton_couleur_joueur_courant.enabled = False
        self._layout_joueur_courant.addWidget(self._bouton_couleur_joueur_courant)
        self._check_noir_humain = qtw.QCheckBox("Joueur noir est humain")
        self._check_noir_humain.setChecked(self._main.etat.noir_is_humain)
        self._check_noir_humain.stateChanged.connect(self.doChangeNoirHumain)
        self._layout.addWidget(self._check_noir_humain)
        self._check_blanc_humain = qtw.QCheckBox("Joueur blanc est humain")
        self._check_blanc_humain.setChecked(self._main.etat.blanc_is_humain)
        self._check_blanc_humain.stateChanged.connect(self.doChangeBlancHumain)
        self._layout.addWidget(self._check_blanc_humain)
        self._layout_ordi_joue = qtw.QHBoxLayout()
        self._check_pause_avant_coup_ordi = qtw.QCheckBox("Pause avant coup ordinateur")
        self._check_pause_avant_coup_ordi.setChecked(self._main.etat.pause_avant_coup_ordi)
        self._check_pause_avant_coup_ordi.stateChanged.connect(self.doChangePauseAvantCoupOrdi)
        self._layout_ordi_joue.addWidget(self._check_pause_avant_coup_ordi)
        self._button_ordi_joue = qtw.QPushButton("Ordinateur joue")
        self._button_ordi_joue.clicked.connect(self.doOrdiJoue)
        self._layout_ordi_joue.addWidget(self._button_ordi_joue)
        self._layout.addLayout(self._layout_ordi_joue)
        self._bouton_reset = qtw.QPushButton("Nouvelle partie")
        self._bouton_reset.clicked.connect(self.doReset)
        self._layout.addWidget(self._bouton_reset)
        self.updateView()

    def updateView(self):
        """met à jour l'affichage des paramètres en fonction de l'état du jeu"""
        if self._main.etat.pause_avant_coup_ordi and self._main.etat.joueur_courant_est_ordinateur() and not self._main.damier.partie_terminee():
            self._button_ordi_joue.setEnabled(True)
        else:
            self._button_ordi_joue.setEnabled(False)
        if self._main.etat.joueur_courant == Couleur.NOIR:
            self._bouton_couleur_joueur_courant.setStyleSheet(f"background-color: {self._main.etat.couleur_pions_noir};")
        else:
            self._bouton_couleur_joueur_courant.setStyleSheet(f"background-color: {self._main.etat.couleur_pions_blanc};")

    def doChangeNoirHumain(self, state):
        """change le paramètre de l'état du jeu pour le joueur noir"""
        self._main.etat.noir_is_humain = self._check_noir_humain.isChecked()
        self._main.updateView()

    def doChangeBlancHumain(self, state):
        """change le paramètre de l'état du jeu pour le joueur blanc"""
        self._main.etat.blanc_is_humain = self._check_blanc_humain.isChecked()
        self._main.updateView()

    def doChangePauseAvantCoupOrdi(self, state):
        """change le paramètre de l'état du jeu pour la pause avant le coup de l'ordinateur"""
        self._main.etat.pause_avant_coup_ordi = self._check_pause_avant_coup_ordi.isChecked()
        # TODO : ne pas oublier de mettre à jour l'interface, et faire éventuellement jouer le coup de l'ordinateur si c'est son tour et qu'il n'y a plus de pause
        self._main.updateView()

    def doReset(self):
        self._main.damier = Othello()
        self._main.etat.joueur_courant = Couleur.NOIR
        self._main.updateView()

    def doOrdiJoue(self):
        jouables = self._main.damier.coups_jouables(self._main.etat.joueur_courant)
        if len(jouables) == 0:
            self._main.affiche_message(f"Pas de coup jouable pour {self._main.etat.joueur_courant.name} l'ordinateur passe")
        else:
            coup = self._main.damier.coup_ordinateur(self._main.etat.joueur_courant)
            self._main.affiche_message(f"Ordinateur joue en {coup}")
            self._main.damier.jouer(coup, self._main.etat.joueur_courant)
        self._main.etat.switch_joueur()
        self._main.updateView()

class VuePrincipale(qtw.QMainWindow):
    def __init__(self,damier:Othello):
        super().__init__()
        self._damier = damier
        self._etat = EtatJeu()
        self.setWindowTitle("Othello")
        self._mainFrame = qtw.QFrame()
        self._main_layout = qtw.QVBoxLayout()
        self._main_layout.addWidget(qtw.QLabel("Paramètres"))
        self._parametres = VueParametres(self)
        self._main_layout.addWidget(self._parametres)
        self._damier_rep = DamierRep(self)
        self._main_layout.addWidget(self._damier_rep)
        self._mainFrame.setLayout(self._main_layout)
        self.setCentralWidget(self._mainFrame)
        self.affiche_message("Bienvenue dans Othello !")

    @property
    def damier(self) -> Othello:
        return self._damier

    @damier.setter
    def damier(self, value : Othello) -> None:
        self._damier = value

    @property
    def etat(self) -> EtatJeu:
        return self._etat

    def affiche_message(self, message : str) -> None:
        """affiche un message dans une boite de dialogue"""
        self.statusBar().showMessage(message, 5000) # affiche le message pendant 5 secondes

    def updateView(self):
        """met à jour l'affichage de la vue principale en fonction du modèle (le damier)"""
        # on fait jour l'ordinateur, éventuellement jusqu'à la fin de partie si les deux joueurs sont des ordis sans pause
        while not self._damier.partie_terminee() and self._etat.joueur_courant_est_ordinateur() and not self._etat.pause_avant_coup_ordi:
            jouables = self._damier.coups_jouables(self._etat.joueur_courant)
            if len(jouables) == 0:
                self.affiche_message(f"Pas de coup jouable pour {self._etat.joueur_courant.name} l'ordinateur passe")
            else:
                coup = self._damier.coup_ordinateur(self._etat.joueur_courant)
                self.affiche_message(f"Ordinateur joue en ({coup.lig + 1}, {coup.col + 1})")
                self._damier.jouer(coup, self._etat.joueur_courant)
            self._etat.switch_joueur()
        self._damier_rep.updateView()
        self._parametres.updateView()
        if self._damier.partie_terminee():
            self.affiche_message(f"Partie terminée : NOIR : {self._damier.compte_pions(Couleur.NOIR)} BLANC : {self._damier.compte_pions(Couleur.BLANC)}")

def gogogo() -> None :
    app = qtw.QApplication([])
    damier = Othello()
    window = VuePrincipale(damier)
    window.show()
    app.exec()

if __name__ == "__main__":
    gogogo()
    # Othello.partie_complete()