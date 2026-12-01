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
'''
Created on 25 juin 2022

@author: Francois de Bertrand de Beuvron
'''

import PySide6.QtWidgets as qtw
import random

class JeuNim(qtw.QFrame) :
    def __init__(self):
        super().__init__()
        self._nbr_restant = 21
        lmain = qtw.QVBoxLayout()
        self.setLayout(lmain)
        self._ta_messages = qtw.QPlainTextEdit()
        self._ta_messages.setReadOnly(True)
        lmain.addWidget(self._ta_messages)
        boutons = qtw.QHBoxLayout()
        self._b_p1 = qtw.QPushButton("Prendre 1")
        self._b_p1.clicked.connect(lambda : self.doPrendre(1))
        boutons.addWidget(self._b_p1)
        self._b_p2 = qtw.QPushButton("Prendre 2")
        self._b_p2.clicked.connect(lambda : self.doPrendre(2))
        boutons.addWidget(self._b_p2)
        self._b_p3 = qtw.QPushButton("Prendre 3")
        self._b_p3.clicked.connect(lambda : self.doPrendre(3))
        boutons.addWidget(self._b_p3)
        lmain.addLayout(boutons)
        self._b_rejouer = qtw.QPushButton("Rejouer")
        lmain.addWidget(self._b_rejouer)
        self._b_rejouer.clicked.connect(self.nouvelle_partie)
        self.nouvelle_partie()

    def nouvelle_partie(self) -> None:
        self._ta_messages.clear()
        self._nbr_restant = 21
        self.appendMessage(f"debut de la partie, il reste {self._nbr_restant} batons\n")

    def doPrendre(self,nbr : int) -> None:
        if nbr > self._nbr_restant :
            self._ta_messages.appendPlainText(f"Impossible, il ne reste que {self._nbr_restant} batons")
        elif nbr == self._nbr_restant :
            self.appendMessage(f"Vous prenez les {self._nbr_restant} restants")
            self.appendMessage("Vous gagnez")
            self._nbr_restant = 0
        else :
            self._nbr_restant = self._nbr_restant - nbr;
            self.appendMessage(f"Vous avez pris {nbr} batons");
            self.appendMessage(f"il reste {self._nbr_restant} batons");
            self.ordiJoue();

    def ordiJoue(self) :
        if self._nbr_restant <= 3 :
            self.appendMessage(f"L'ordi prend les {self._nbr_restant} restants");
            self.appendMessage("L'ordi gagne");
            self._nbr_restant = 0;
        else :
            nbr = random.randint(1, 3)
            self.appendMessage(f"l'ordi prend {nbr} batons");
            self._nbr_restant = self._nbr_restant - nbr;
            self.appendMessage(f"il reste {self._nbr_restant} batons");

    def appendMessage(self,mess : str) -> None:
        self._ta_messages.appendPlainText(mess)


class MainJeuNim(qtw.QMainWindow) :
    def __init__(self, titre : str = "Jeux de Nim"):
        super().__init__()
        self.setWindowTitle(titre)
        self.setCentralWidget(JeuNim())

if __name__ == '__main__':
    app = qtw.QApplication()
    one = MainJeuNim()
    one.show()
    app.exec()

