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

from typing import Optional

import PySide6.QtWidgets as qtw
import PySide6.QtCore as qtc

from calc_rat import CalcRat
from boite_a_coucou import BoiteACoucou

# !!!!!!!!!!!!!! ce fichier est en cours de développement, il n'est pas encore terminé !!!!!!!!!!!!!!

# AVERTISSEMENT : la relation composant-sous composants est complexe en QT, il faut bien comprendre la différence entre un layout et un widget
# problème : je ne la maitrise pas, et je n'ai pas envie de passer du temps à l'apprendre, donc je vais simplifier :
# pour moi, un composant est un conteneur si et seulement si il possède un layout, et ce layout contient tous les sous-composants du composant conteneur
# cela simplifie la hiérarchie :
# . le composant n'a pas de layout, pour moi c'est un composant "atomique", il n'a pas de sous-composants
#   . j'entoure le composant d'une bordure avec le nom de son type en utilisant un TitleBorderGroup
# . le composant a un layout, pour moi c'est un composant "conteneur", il a des sous-composants :
#    . il me faut alors traiter le contenu du layout : chaque objet contenu dans le layout est soit :
#      . un Layout : je traite récursivement ce layout
#      . un Widget : je traite récursivement ce widget
#    . ensuite, je transforme le layout en un TitleBorderGroup avec le nom du type du layout,
#       et je fixe son layout à un clone du layout traité, qui contient tous les sous-composants traités
#
# traitement d'un Layout :
#  . je traite récursivement tous les sous-layouts et tous les sous-widgets du layout
#  . je crée un TitleBorderGroup avec le nom du type du layout, et je mets dedans le layout
#    avec tous les sous-layouts et tous les sous-widgets traités
#  . je crée un QVBoxLayout pour contenir le TitleBorderGroup, et je retourne ce QVBoxLayout
# traitement d'un Widget :
#  . si le widget n'a pas de layout
#    . je crée un TitleBorderGroup avec le nom du type du widget, et je mets dedans le widget
#  . si le widget a un layout
#    . je traite le layout du widget
#    . je crée un TitleBorderGroup avec le nom du type du widget, et je mets dedans le layout traité



class TitleBorderGroup(qtw.QGroupBox):
    """
    QGroupBox avec un titre intégré dans la bordure supérieure.
    """

    def __init__(self, title="", parent=None):
        super().__init__(title, parent)

        self.setStyleSheet("""
            QGroupBox {
                border: 1px solid #808080;
                border-radius: 5px;
                margin-top: 12px;
                padding: 10px;
            }

            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                left: 10px;
                padding: 0 5px;
                background-color: palette(window);
            }
        """)

    @classmethod
    def from_layout(cls, layout: qtw.QLayout) -> TitleBorderGroup:
        """
        Crée un TitleBorderGroup à partir d'un layout existant.
        Le layout est placé à l'intérieur du TitleBorderGroup.
        """
        # print(f"from_layout : {type(layout).__name__} avec {layout.count()} sous-composants")
        inside = cls(title=type(layout).__name__)
        # print(f"from_layout : en cours")
        # print("Layout :", layout)
        # print("Parent du layout :", layout.parent())
        # print("Widget propriétaire :", layout.parentWidget())
        # print("Layout déjà installé :", layout.parentWidget() is not None)
        inside.setLayout(layout)
        # print(f"from_layout : fini")
        return inside

    @classmethod
    def from_widget(cls, widget: qtw.QWidget) -> TitleBorderGroup:
        """
        Crée un TitleBorderGroup à partir d'un widget existant.
        Le widget est placé à l'intérieur du TitleBorderGroup.
        """
        group = cls(title=type(widget).__name__)
        layout = qtw.QVBoxLayout()
        widget.setParent(None)
        layout.addWidget(widget)
        group.setLayout(layout)
        return group

class TitleBorderGroupTesteur(qtw.QFrame):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Test TitleBorderGroup")
        self.setMinimumSize(300, 200)

        layout = qtw.QVBoxLayout()

        group1 = TitleBorderGroup("Groupe 1")
        group1_layout = qtw.QVBoxLayout()
        big_Button1 = qtw.QPushButton("Bouton dans le groupe 1")
        # je veux que le bouton occupe toute la place disponible dans le layout vertical du groupe 1
        big_Button1.setSizePolicy(qtw.QSizePolicy.Expanding, qtw.QSizePolicy.Expanding)
        group1_layout.addWidget(big_Button1)
        group1.setLayout(group1_layout)

        group2 = TitleBorderGroup("Groupe 2")
        group2_layout = qtw.QVBoxLayout()
        big_Button2 = qtw.QPushButton("Bouton dans le groupe 2")
        # je veux que le bouton occupe toute la place disponible dans le layout vertical du groupe 2
        big_Button2.setSizePolicy(qtw.QSizePolicy.Expanding, qtw.QSizePolicy.Expanding)
        group2_layout.addWidget(big_Button2)
        group2.setLayout(group2_layout)

        layout.addWidget(group1)
        layout.addWidget(group2)

        self.setLayout(layout)

def explode_layout(layout: qtw.QLayout,level: int = 0,debug: bool = False) -> qtw.QLayout:
    """
    ajoute une bordure contenant le type du layout et fait la même chose pour tous les enfants du layout
    en utilisant des TiteBorderGroup
    """
    class PosInGrid:
        def __init__(self, row: int, col: int, rowspan: int = 1, colspan: int = 1):
            self.row = row
            self.col = col
            self.rowspan = rowspan
            self.colspan = colspan

    class ItemDescription:
        def __init__(self, item: qtw.QLayoutItem, pos: Optional[PosInGrid] = None):
            self.item = item
            self.pos = pos

        def add_to_layout(self, layout: qtw.QLayout):
            if self.pos is not None and isinstance(layout, qtw.QGridLayout):
                layout.addItem(self.item, self.pos.row, self.pos.col, self.pos.rowspan, self.pos.colspan)
            else:
                layout.addItem(self.item)

    # commence par conserver tous les sous-composants du layout donné
    if debug:
        print(f"{'  |'*level} explode_layout : {type(layout).__name__} avec {layout.count()} sous-composants")
    childrenDes = []
    for i in range(layout.count()):
        subitem = layout.itemAt(i)
        if subitem is not None:
            if isinstance(layout, qtw.QGridLayout):
                row, col, rs, cs = layout.getItemPosition(i)
                pos = PosInGrid(row, col, rs, cs)
                childrenDes.append(ItemDescription(subitem, pos))
            else:
                childrenDes.append(ItemDescription(subitem))
    # il semble que takeAt retire l'item du layout, mais ne le supprime pas
    while layout.count() > 0:
        item = layout.takeAt(0)
    if debug:
        print(f"{'  |'*level} explode_layout : after delete {type(layout).__name__} contient {layout.count()} sous-composants")
    # je traite les sous-composants sauvegardés
    for subitemDes in childrenDes:
        subitem = subitemDes.item
        subwidget = subitem.widget()
        if subwidget is not None:
            exploded_widget = explode_qtwidget(subwidget,level=level+1,debug=debug)
            if debug:
                print(f"{'  |'*level} adding exploded widget : {type(exploded_widget).__name__} to layout : {type(layout).__name__}")
            if isinstance(layout, qtw.QGridLayout) and subitemDes.pos is not None:
                layout.addWidget(exploded_widget, subitemDes.pos.row, subitemDes.pos.col, subitemDes.pos.rowspan, subitemDes.pos.colspan)
            else:
                layout.addWidget(exploded_widget)
        else:
            sublayout = subitem.layout()
            if sublayout is not None:
                exploded_layout = explode_layout(sublayout,level=level+1,debug=debug)
                if debug:
                    print(f"{'  |'*level} adding exploded layout : {type(exploded_layout).__name__} to layout : {type(layout).__name__}")
                if isinstance(layout, qtw.QGridLayout) and subitemDes.pos is not None:
                    layout.addLayout(exploded_layout, subitemDes.pos.row, subitemDes.pos.col, subitemDes.pos.rowspan, subitemDes.pos.colspan)
                else:
                    layout.addLayout(exploded_layout)
            else:
                if debug:
                    print(f"{'  |'*level} adding unknown item type : {type(subitemDes.item).__name__} in layout : {type(layout).__name__}")
                layout.addItem(subitem)
    # je crée un TitleBorderGroup à partir du layout traité
    group = TitleBorderGroup.from_layout(layout)
    # je crée un QVBoxLayout pour contenir le TitleBorderGroup
    vbox = qtw.QVBoxLayout()
    vbox.addWidget(group)
    if debug:
        print(f"{'  |'*level} explode_layout :  {type(layout).__name__} traité avec {layout.count()} sous-composants")
    return vbox
    
def explode_qtwidget(widget: qtw.QWidget,level: int = 0,debug: bool = False) -> qtw.QWidget:
    """
    ajoute une bordure contenant le type du widget et fait la même chose pour tous les enfants du widget
    en utilisant des TiteBorderGroup
    """
    layout = widget.layout()
    if debug:
        print(f"{'  |'*level} explode_qtwidget : {type(widget).__name__} avec layout {type(layout).__name__ if layout is not None else 'None'}")
    if layout is not None:
        exploded_layout = explode_layout(layout,level=level+1,debug=debug)
        group = TitleBorderGroup(widget.__class__.__name__)
        group.setLayout(exploded_layout)
        if debug:
            print(f"{'  |'*level} explode_qtwidget :  {type(widget).__name__} traité, retourne un TitleBorderGroup avec layout {type(exploded_layout).__name__} contenant {exploded_layout.count()} sous-composants")
        return group
    else:
        group = TitleBorderGroup.from_widget(widget)
        if debug:
            print(f"{'  |'*level} explode_qtwidget :  {type(widget).__name__} traité, retourne un TitleBorderGroup avec widget {type(widget).__name__}")
        return group

class ExplodeTesteur(qtw.QFrame):
    def __init__(self,original: qtw.QWidget,to_explode: qtw.QWidget,debug: bool = False):
        super().__init__()
        self.original = original
        self.to_explode = to_explode
        self.debug = debug
        layout = qtw.QHBoxLayout()
        layout.addWidget(TitleBorderGroup.from_widget(original), alignment=qtc.Qt.AlignmentFlag.AlignTop)
        layout.addWidget(explode_qtwidget(to_explode, debug=debug), alignment=qtc.Qt.AlignmentFlag.AlignTop)
        self.setLayout(layout)

class ToTest(qtw.QFrame):
    def __init__(self):
        super().__init__()

        layout = qtw.QVBoxLayout()
        layout.addWidget(qtw.QPushButton("Bouton 1"))
        self.setLayout(layout)
        
def test_avec_boite_a_coucou() -> None:
    app = qtw.QApplication([])
    original = BoiteACoucou()
    to_explode = BoiteACoucou()
    window = ExplodeTesteur(original,to_explode, debug=True)
    window.show()
    app.exec()

def test_avec_calc_rat() -> None:
    app = qtw.QApplication([])
    original = CalcRat()
    to_explode = CalcRat()
    window = ExplodeTesteur(original,to_explode)
    window.show()
    app.exec()

def testDirect() -> None :
    app = qtw.QApplication([])
    window = TitleBorderGroupTesteur()
    window.show()
    app.exec()

def testFromWidget() -> None :
    app = qtw.QApplication([])
    button = qtw.QPushButton("Bouton")
    group = TitleBorderGroup.from_widget(button)
    window = qtw.QFrame()
    layout = qtw.QVBoxLayout()
    layout.addWidget(group)
    window.setLayout(layout)
    window.show()
    app.exec()

def testFromLayout() -> None :
    app = qtw.QApplication([])
    layout1 = qtw.QVBoxLayout()
    layout1.addWidget(qtw.QPushButton("Bouton 1"))
    layout1.addWidget(qtw.QPushButton("Bouton 2"))
    layout2 = qtw.QVBoxLayout()
    layout2.addWidget(qtw.QPushButton("Bouton 3"))
    layout2.addWidget(qtw.QPushButton("Bouton 4"))
    layout3 = qtw.QHBoxLayout()
    layout3.addLayout(layout1)
    spacer = qtw.QSpacerItem(100, 100, qtw.QSizePolicy.Minimum, qtw.QSizePolicy.Expanding)
    layout3.addItem(spacer)
    layout3.addLayout(layout2)
    group = qtw.QFrame()
    group.setLayout(layout3)
    window = qtw.QFrame()
    main_layout = qtw.QVBoxLayout()
    main_layout.addWidget(explode_qtwidget(group,debug=True))
    window.setLayout(main_layout)
    window.show()
    app.exec()

def testLayout() -> None :
    app = qtw.QApplication([])
    layout1 = qtw.QVBoxLayout()
    layout1.addWidget(qtw.QPushButton("Bouton 1"))
    layout1.addWidget(qtw.QPushButton("Bouton 2"))
    layout2 = qtw.QVBoxLayout()
    layout2.addWidget(qtw.QPushButton("Bouton 3"))
    layout2.addWidget(qtw.QPushButton("Bouton 4"))
    layout3 = qtw.QHBoxLayout()
    layout3.addLayout(layout1)
    layout3.addLayout(layout2)
    group = qtw.QFrame()
    group.setLayout(layout3)
    window = qtw.QFrame()
    main_layout = qtw.QHBoxLayout()
    main_layout.addWidget(explode_qtwidget(group,debug=True))
    window.setLayout(main_layout)
    window.show()
    app.exec()

if __name__ == "__main__":
    # testDirect()
    # testFromWidget()
    #testFromLayout()
    # testLayout()
    # test_avec_boite_a_coucou()
    test_avec_calc_rat()
