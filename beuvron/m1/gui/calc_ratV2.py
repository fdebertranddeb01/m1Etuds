# Copyright 2022 Francois de Bertrand de Beuvron
#
# This file is part of CoursBeuvron.
#
# CoursBeuvron is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# CoursBeuvron is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with CoursBeuvron.  If not, see <http://www.gnu.org/licenses/>.

from typing import Callable, Optional

from rationnel import Rationnel
import PySide6.QtWidgets as qtw

class CalcRat(qtw.QFrame):
    """ petite calculatrice graphique pour les rationnels 
    sur le principe d'une calculatrice postfix :
    On a une pile de rationnels, et les opérations sont appliquées sur le/les
    rationnels du haut de la pile
    Modification par rapport à la version précédente :
     on essaye au maximum d'empécher l'utilisateur de faire des actions incorrectes :
     . entrer un rationnel invalide
     . effectuer une opération sur une pile insuffisante
    en désactivant les boutons correspondants
    Les tests de validité sont faits dans la méthode update_view, qui est appelée à chaque modification de la pile
    pour être plus réactif, on ajoute un signal textChanged sur la zone de saisie du rationnel, 
    pour vérifier à chaque modification si le rationnel est valide ou non, et activer ou désactiver le bouton d'empilement en conséquence"""
    def __init__(self, parent=None):
        super().__init__(parent)
        # le modèle associé à la vue est une pile de rationnels, que je représente par une liste
        self._pile : list[Rationnel] = []
        
        self.setWindowTitle("Calculatrice de rationnels")
        self.setMinimumSize(400, 300)

        self._editRationnel = qtw.QLineEdit()
        # on veut qu'il "se passe quelque chose" à chaque fois que le texte change
        # en plus de l'évènement "clicked" sur un bouton, il existe de nombreux autres évènements en QT,
        # qui sont des signaux, et on peut se "connecter" à ces signaux pour exécuter une action
        # ici, on se connecte au signal textChanged de la zone de saisie du rationnel
        # pour pouvoir tester à chaque modification si le rationnel est valide ou non,
        # et activer ou désactiver le bouton d'empilement en conséquence
        # note : on pourrait aussi connecter à update_view, qui est sensée régénérer toute la vue
        # cela fonctionnerait aussi, mais ce serait moins efficace, car update_view fait beaucoup d'autres choses
        self._editRationnel.textChanged.connect(self.testRatValide)
        self._bPush = qtw.QPushButton("Empiler")
        # il faut associer au bouton la fonction qui sera automatiquement appelée
        # quand on clique dessus
        # si vous voulez appeler une méthode de la classe sans paramètre, 
        # vous pouvez faire self.ma_methode
        self._bPush.clicked.connect(self.push_rationnel)
        self._hEntete = qtw.QHBoxLayout()
        self._hEntete.addWidget(self._editRationnel)
        self._hEntete.addWidget(self._bPush)
        self._layout = qtw.QVBoxLayout()
        self._layout.addLayout(self._hEntete)

        self._hCur_value = qtw.QHBoxLayout()
        self._hCur_value.addWidget(qtw.QLabel("top :"))
        self._topPile = qtw.QLineEdit()
        self._topPile.setReadOnly(True)
        # je veux ce texte en gras
        self._topPile.setStyleSheet("font-weight: bold;")
        self._hCur_value.addWidget(self._topPile)
        self._layout.addLayout(self._hCur_value)

        self._gOperations = qtw.QGridLayout()
        self._bAdd = qtw.QPushButton("+")
        # je vais utiliser trois façon différentes pour gérer les boutons d'opérations,
        # pour montrer les différentes possibilités
        # bien sûr dans un programme "normal", pas un tutoriel,
        # on choisirait une seule façon de faire pour toutes les opérations
        # la première est d'avoir une méthode spécifique pour chaque opération, 
        # comme ici pour l'addition
        self._bAdd.clicked.connect(self.doAdd)
        self._bMoins = qtw.QPushButton("-")
        # la deuxième est de nouveau d'avoir une méthode spécifique pour chaque opération, 
        # cette méthode va un peu factorise le code commun
        # je dois alors passer un paramètre à la méthode appelée
        # l'utilisation des lambda dépasse le cadre du module 1, 
        # mais vous pouvez comme ci-dessous l'utiliser de façon basique 
        # pour passer un paramètre à une méthode appelée par un signal
        # retenez simplement que si l'action à réaliser n'est pas une simple méthode
        # sans paramètre, vous devez utiliser la syntaxe lambda : <sera exécuté lors du clic>
        # par exemple pour passer un paramètre à la méthode appelée : 
        #  pour passer un paramètre à la méthode appelée
        self._bMoins.clicked.connect(lambda : self.opstring_2arg("MOINS"))
        self._bOpp = qtw.QPushButton("+/-")
        # au lieu de passer le nom de l'opération, je peux passer directement la fonction à appeler
        # mais cela dépasse nettement le cadre du module 1,
        # je le montre ci-dessous à titre d'exemple, mais vous n'êtes pas sensés le comprendre
        # entièrement  pour le moment
        self._bOpp.clicked.connect(lambda : self.operation_1arg(Rationnel.opp))
        self._bMult = qtw.QPushButton("*")
        self._bMult.clicked.connect(lambda : self.operation_2arg(Rationnel.mult))
        self._bDiv = qtw.QPushButton("/")
        self._bDiv.clicked.connect(lambda : self.operation_2arg(Rationnel.div))
        self._bInv = qtw.QPushButton("1/x")
        self._bInv.clicked.connect(lambda : self.operation_1arg(Rationnel.inv))
        self._bAC = qtw.QPushButton("AC")
        self._bAC.clicked.connect(self.doAC)
        self._gOperations.addWidget(self._bAdd, 0, 0)
        self._gOperations.addWidget(self._bMoins, 0, 1)
        self._gOperations.addWidget(self._bOpp, 0, 2)
        self._gOperations.addWidget(self._bMult, 1, 0)
        self._gOperations.addWidget(self._bDiv, 1, 1)
        self._gOperations.addWidget(self._bInv, 1, 2)
        self._gOperations.addWidget(self._bAC, 2, 0, 1, 3)
        self._layout.addLayout(self._gOperations)


        self._taPile = qtw.QTextEdit()
        self._taPile.setReadOnly(True)
        # je veux une zone de texte d'au moins 5 lignes de haut
        self._taPile.setMinimumHeight(5 * self._taPile.fontMetrics().height())
        # et au moins 20 colonnes de large
        self._taPile.setMinimumWidth(20 * self._taPile.fontMetrics().averageCharWidth());
        self._layout.addWidget(self._taPile)

        self._lMessage = qtw.QLabel("messages...")
        self._layout.addWidget(self._lMessage)

        self.setLayout(self._layout)
        # prise en compte de l'état initial de la pile
        self.update_view()

    def doAC(self):
        """ efface la pile """
        self._pile.clear()
        self.update_view()

    def erreur_message(self,mess : str) -> None:
        """ affiche un message d'erreur dans la zone de message """
        # je veux le message en rouge
        self._lMessage.setStyleSheet("color: red;")
        self._lMessage.setText(mess)

    def info_message(self, mass : str) -> None:
        """ affiche un message d'information dans la zone de message """
        # je veux le message en vert
        self._lMessage.setStyleSheet("color: green;")
        self._lMessage.setText(mass)
    
    def push(self, r):
        """ empile un rationnel """
        self._pile.append(r)
    
    def pop(self):
        """ dépile un rationnel """
        if len(self._pile) == 0:
            raise ValueError("La pile est vide.")
        return self._pile.pop()
    
    def top(self):
        """ retourne le rationnel du haut de la pile sans le dépiler """
        if len(self._pile) == 0:
            raise ValueError("La pile est vide.")
        return self._pile[-1]

    def push_rationnel(self):
        """ empile le rationnel saisi dans la zone de saisie """
        rstr = self._editRationnel.text()
        r = Rationnel.parse(rstr)
        if r is None:
            self.erreur_message("Format de rationnel incorrect.")
        else:
            self.push(r)
            self._topPile.setText(str(r))
            self.update_view()

    def testRatValide(self):
        """ teste si le rationnel en cours de saisie est valide, et active ou désactive le bouton d'empilement en conséquence """
        rstr = self._editRationnel.text()
        r = Rationnel.parse(rstr)
        if r is None:
            self._bPush.setEnabled(False)
            self._bPush.setText("Invalide")
        else:
            self._bPush.setEnabled(True)
            self._bPush.setText("Empiler")

    def update_view(self):
        """ met à jour l'interface graphique en fonction de l'état de la pile
         et du contenu de la zone de saisie"""
        self._taPile.clear()
        for i, r in enumerate(reversed(self._pile)):
            self._taPile.append(f"{len(self._pile) - i - 1} : {r}")
        if len(self._pile) > 0:
            self._topPile.setText(str(self.top()))
        else:
            self._topPile.setText("")
        if len(self._pile) < 2:
            self._bAdd.setEnabled(False)
            self._bMoins.setEnabled(False)
            self._bMult.setEnabled(False)
            self._bDiv.setEnabled(False)
        else:
            self._bAdd.setEnabled(True)
            self._bMoins.setEnabled(True)
            self._bMult.setEnabled(True)
            self._bDiv.setEnabled(True)
        if len(self._pile) < 1:
            self._bOpp.setEnabled(False)
            self._bInv.setEnabled(False)
        else:
            self._bOpp.setEnabled(True)
            self._bInv.setEnabled(True)
        self.testRatValide()

    def doAdd(self) -> None:
        """ additionne les deux rationnels du haut de la pile et empile le résultat """
        if len(self._pile) < 2:
            self.erreur_message("Il faut au moins deux rationnels dans la pile pour effectuer une addition.")
        else:
            r1 = self.pop()
            r2 = self.pop()
            r3 = r1.add(r2)
            self.push(r3)
            self.info_message(f"Addition : {r1} + {r2} = {r3}")
            self.update_view()

    def opstring_2arg(self,op : str) -> None:
        """ effectue une opération sur les deux rationnels du haut de la pile et empile le résultat
        op : chaîne de caractères représentant l'opération à effectuer
        """
        if len(self._pile) < 2:
            self.erreur_message(f"Il faut au moins deux rationnels dans la pile pour effectuer {op}.")
        else:
            r1 = self.pop()
            r2 = self.pop()
            if op == "MOINS":
                r3 = r1.moins(r2)
            # en fait pas utilisé dans ce programme, 
            # mais je le laisse pour montrer le principe de l'utilisation 
            # d'une chaîne de caractères pour choisir l'opération
            elif op == "MULT":
                r3 = r1.mult(r2)
                self.push(r3)
                self.info_message(f"Multiplication : {r1} * {r2} = {r3}")
            self.push(r3)
            self.info_message(f"{op}({r1},{r2}) = {r3}")
            self.update_view()

    # cette partie dépasse le cadre du module 1, 
    # je la donne à titre indicatif, vous n'êtes pas sensés la comprendre entièrement pour le moment
    # Callable[[Rationnel, Rationnel], Rationnel] signale que op est en fait une fonction
    # qui prend deux rationnels et retourne un rationnel
    def operation_2arg(self,op : Callable[[Rationnel, Rationnel], Rationnel]) -> None:
        """ effectue une opération sur les deux rationnels du haut de la pile et empile le résultat
        op : fonction qui prend deux rationnels et retourne un rationnel
        cela dépasse le cadre de ce module 1.
        Sinon, il faudrait faire une petite fonction pour chaque opération,
        comme la fonction add() ci-dessus, que j'ai gardé comme exemple plus basique
        """
        if len(self._pile) < 2:
            self.erreur_message(f"Il faut au moins deux rationnels dans la pile pour effectuer {op.__name__}.")
        else:
            r1 = self.pop()
            r2 = self.pop()
            # on recupère les éventuelles exceptions
            # la encore, cela dépasse le cadre du module 1, 
            # mais c'est pour montrer comment on peut gérer les exceptions
            try :
                r3 = op(r1, r2)
                self.push(r3)
                self.info_message(f"Opération : {r1} {op.__name__} {r2} = {r3}")
                self.update_view()
            except Exception as e:
                self.erreur_message(f"{op.__name__} erreur : {e}")
                # on remet les rationnels sur la pile
                self.push(r2)
                self.push(r1)
                self.update_view()

    # même princique que pour operation_2arg, mais pour une opération à un seul argument
    def operation_1arg(self,op : Callable[[Rationnel], Rationnel]) -> None:
        """ effectue une opération sur le rationnel du haut de la pile et empile le résultat
        op : fonction qui prend un rationnel et retourne un rationnel
        comme pour operation_2arg, cela dépasse le cadre du module 1
        """
        if len(self._pile) < 1:
            self.erreur_message(f"Il faut au moins un rationnel dans la pile pour effectuer {op.__name__}.")
        else:
            r1 = self.pop()
            try:
                r3 = op(r1)
                self.push(r3)
                self.info_message(f"Opération : {op.__name__} {r1} = {r3}")
                self.update_view()
            except Exception as e:
                self.erreur_message(f"{op.__name__} erreur : {e}")
                # on remet le rationnel sur la pile
                self.push(r1)
                self.update_view()

def gogogo() -> None :
    app = qtw.QApplication([])
    window = CalcRat()
    window.show()
    app.exec()

if __name__ == "__main__":
    gogogo()