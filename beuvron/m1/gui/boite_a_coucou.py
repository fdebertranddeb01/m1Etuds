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
import PySide6.QtWidgets as qtw

class BoiteACoucou(qtw.QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Boîte à coucou")
        self.setMinimumSize(300, 200)

        self._entete = qtw.QHBoxLayout()
        self._lnom = qtw.QLabel("Nom :")
        self._tfnom = qtw.QLineEdit()
        self._entete.addWidget(self._lnom)
        self._entete.addWidget(self._tfnom)

        self._taMessage = qtw.QTextEdit()
        self._taMessage.setReadOnly(True)

        self._boutons = qtw.QHBoxLayout()
        self._bCoucou = qtw.QPushButton("Coucou!")
        self._bCoucou.clicked.connect(self.dis_coucou)
        self._boutons.addWidget(self._bCoucou)
        self._bSalut = qtw.QPushButton("Salut!")
        self._bSalut.clicked.connect(self.dis_salut)
        self._boutons.addWidget(self._bSalut)


        self._main = qtw.QVBoxLayout()
        self._main.addLayout(self._entete)
        self._main.addWidget(self._taMessage)
        self._main.addLayout(self._boutons)
        self.setLayout(self._main)

    def dis_coucou(self):
        nom = self._tfnom.text().strip()
        self._taMessage.append(f"Coucou {nom} !")

    def dis_salut(self):
        nom = self._tfnom.text().strip()
        self._taMessage.append(f"Salut {nom} !")

def gogogo() -> None :
    app = qtw.QApplication([])
    window = BoiteACoucou()
    window.show()
    app.exec()

if __name__ == "__main__":
    gogogo()
