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
""" création d'un type rationnel avec une classe
Note1 : cette classe n'a pas de raison d'être dans le dossier gui,
mais j'ai des problèmes d'importation avec le dossier m1, donc je la mets ici pour l'instant.
Note2 : je n'utilise volontairement pas les opérateurs magiques pour que les étudiants puissent 
voir comment utiliser des méthodes "normales"."""

from typing import Optional

def pgcd(a : int, b : int) -> int:
    """ calcule le pgcd de a et b """
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a

def ppcm(a : int, b : int) -> int:
    """ calcule le ppcm de a et b """
    return a * (b // pgcd(a, b))

# une classe définie un nouveau type de données
# la première ligne après la déclaration de la classe est la docstring de la classe,
# qui est une chaîne de caractères décrivant la classe
class Rationnel:
    """ classe représentant un nombre rationnel """

    # la méthode __init__ est le constructeur de la classe, 
    # elle est appelée lors de la création d'une instance de la classe
    # c'est ici que l'on initialise les attributs de l'instance
    # en respectant le principe d'encapsulation :
    # les attributs sont privés (préfixés par un underscore)
    # on en profite pour s'assurer que le rationnel est valide
    # et on signale une erreur dans le cas contraire
    #
    # ici, on décide en plus de normaliser (réduire 2/4 -> 1/2) le rationnel
    # dès la création de l'instance
    def __init__(self, num : int = 0, den : int = 1):
        if den == 0:
            raise ValueError("Le dénominateur ne peut pas être nul.")
        self._num = num
        self._den = den
        self.normalise()

    # de nouveau pour respecter le principe d'encapsulation,
    # on ne donne un accès en lecture à un attribut privé au travers 
    # d'une propriété : une méthode qui peut être appelée sans parenthèses,
    # comme si c'était un attribut public
    # l'accès en lecture est donné pour la plupart des attributs
    @property
    def num(self) -> int:
        """ retourne le numérateur du rationnel """
        return self._num

    # pour donner l'accès en écriture, on définit en plus un "setter"
    # notez la syntaxe un peu particulière : 
    # on redéclare la propriété avec le même nom que la méthode en lecture
    # mais cette fois avec un paramètre qui est la nouvelle valeur à affecter à l'attribut privé
    # et il faut ajouter le décorateur @<nom de l'attribut>.setter, ici @num.setter
    # vous pouvez alors modifier l'attribut privé en utilisant la syntaxe d'affectation normale :
    # r.num = 3
    #
    # il faut réfléchir si modifier la valeur de l'attribut privé est une bonne idée
    # ici, je le donne pour montrer la syntaxe, mais dans un projet réel, je ne le ferais pas
    # si l'on veut un autre numérateur : c'est un autre rationnel qu'il faut créer
    @num.setter
    def num(self, value: int) -> None:
        """ définit le numérateur du rationnel """
        self._num = value
        self.normalise()

    @property
    def den(self) -> int:
        """ retourne le dénominateur du rationnel """
        return self._den

    # même remarques que pour le setter du numérateur : 
    # normalement, on ne devrait pas permettre de modifier le dénominateur d'un rationnel existant
    # si vous définissez un setter, pensez bien à vérifier que la nouvelle valeur est valide
    @den.setter
    def den(self, value: int) -> None:
        """ définit le dénominateur du rationnel """
        if value == 0:
            raise ValueError("Le dénominateur ne peut pas être nul.")
        self._den = value
        self.normalise()

    # une méthode est comme une fonction, mais qui possède au moins un paramètre
    # du type de la classe en cours de définition, ici Rationnel, et qui est toujours nommé self
    # self est l'instance de la classe sur laquelle la méthode sera appelée
    # les méthodes sont appelées sur une instance de la classe, 
    # la syntaxe d'appel est différente de celle d'une fonction normale : 
    # le paramètre réel correspondant à self n'est pas dans la parenthèse,
    # mais devant, séparé du nom de la méthode par un point :
    # si r est un Rationnel, on n'écrit pas normalise(r), mais r.normalise()
    #
    # la méthode normalise modifie self, et ne crée pas un nouveau rationnel, 
    # c'est pour ça qu'elle ne retourne rien (None)
    def normalise(self) -> None:
        """ normalise le rationnel """
        if self.den < 0:
            self._num, self._den = -self._num, -self._den
        d = pgcd(self._num, self._den)
        self._num //= d
        self._den //= d

    # la méthode __str__ est une méthode spéciale
    # elle doit renvoyer une forme textuelle de l'objet lisible par un homme
    # elle est appelée automatiquement par la fonction str() et par la fonction print()
    def __str__(self) -> str:
        """ retourne une représentation sous forme de chaîne du rationnel """
        return f"{self.num}/{self.den}"

    # une méthode de classe n'est pas liée à une instance, mais à la classe elle-même
    # elle n'a donc pas de paramètre self, mais un paramètre cls qui représente la classe elle-même
    # l'appel normal est Rationnel.entree(), 
    # mais on peut aussi l'appeler sur une instance, par exemple r.entree(),
    # mais ce n'est pas recommandé puisque le rationnel r ne peut pas être utilisé
    # dans la méthode
    # Ces méthodes de classe sont souvent utilisées pour créer des instances de la classe,
    # comme ici pour créer un rationnel à partir d'une saisie utilisateur
    @classmethod
    def entree(cls, message : str = "Entrez un rationnel : ") -> Rationnel:
        """ demande à l'utilisateur de saisir un rationnel """
        print(message)
        num = int(input("Entrez le numérateur : "))
        den = int(input("Entrez le dénominateur : "))
        return cls(num, den)

    # une autre méthode de classse qui crée un rationnel à partir d'une chaine de la forme
    # "num/den" ou num et den doivent être une chaîne de caractères représentant un entier
    # la déclaration Optional[Rationnel] signifie que la fonction peut retourner un Rationnel 
    # ou None si la chaine n'est pas de la forme attendue ou si le dénominateur est nul
    # contre-exemples : "toto" "1/2/3", "1/a", "1/0", "1/", "/2", "1.5/2", "1/2.5"
    @classmethod
    def parse(cls, s : str) -> Optional[Rationnel]:
        parts = s.split("/")
        if len(parts) != 2:
            return None
        # la gestion des exceptions dépasse le cadre du module 1, 
        # c'est ici assez clair :
        # j'essaye de convertir les deux parties en entier, si ça ne marche pas, je retourne None
        try:
            num = int(parts[0])
            den = int(parts[1])
            if den == 0:
                return None
            return cls(num, den)
        except ValueError:
            return None

    # une méthode normale qui possède seulement un paramètre de type Rationnel
    # (traditionnellement on ne type pas self puisque c'est implicite,
    #  mais on pourrait le faire self : Rationnel)
    #
    # notez que comme pour la classe, la première ligne de la définition
    # de la méthode est une docstring qui décrit la méthode
    def est_nul(self) -> bool:
        """ teste si le rationnel est nul """
        return self.num == 0

    def egal(self, other: Rationnel) -> bool:
        """ teste si deux rationnels sont égaux
         comme les rationnels sont normalisés,
         on pourrait comparer les numérateurs et les dénominateurs directement 
         mais ici, on utilise la formule générale
         a/b = c/d <=> a*d = b*c"""
        return self.num * other.den == other.num * self.den

    # la méthode d'addition possède deux paramètres de type Rationnel : self et other
    # self est l'instance sur laquelle la méthode est appelée,
    # other est l'autre instance qui sera passée en paramètre 
    # dans les parenthèses lors de l'appel de la méthode
    # appel : r1.add(r2) où r1 sera self et r2 sera other 
    #
    # IMPORTANT : notez la sytaxe pour créer un nouveau rationnel : 
    # on utilise le nom de la classe, suivie entre parenthèses
    # des paramètres qui seront passés au constructeur __init__ de la classe
    def add(self, other: Rationnel) -> Rationnel:
        """ additionne deux rationnels """
        pg = pgcd(self.den, other.den)
        pp = ppcm(self.den, other.den)
        num = self.num * (other.den // pg) + other.num * (self.den // pg)
        return Rationnel(num, pp)

    def opp(self) -> Rationnel:
        """ retourne l'opposé du rationnel """
        return Rationnel(-self.num, self.den)

    # Notez l'imbrication des appels de méthodes :
    # on ne note pas add(self,opp(other)) comme dans le cas des fonctions,
    # mais self.add(other.opp())
    #
    # Note : en python, on pourrait définir les méthodes magiques 
    # __add__, __sub__, __mul__, __truediv__ pour pouvoir utiliser 
    # les opérateurs +, -, *, / sur les rationnels
    # On ne le fait pas dans ce module pour s'habituer à utiliser des méthodes "normales"
    def moins(self, other: Rationnel) -> Rationnel:
        """ soustrait deux rationnels """
        return self.add(other.opp())

    def mult(self, other: Rationnel) -> Rationnel:
        """ multiplie deux rationnels avec simplification par pgcd pour ne pas utiliser des entiers inutilement grands 
        non demandé aux étudiants"""
        pg1 = pgcd(self.num, other.den)
        pg2 = pgcd(other.num, self.den)
        num = (self.num // pg1) * (other.num // pg2)
        den = (self.den // pg2) * (other.den // pg1)
        return Rationnel(num, den)

    def inv(self) -> Rationnel:
        """ retourne l'inverse du rationnel """
        if self.num == 0:
            raise ValueError("Le numérateur ne peut pas être nul pour l'inverse.")
        return Rationnel(self.den, self.num)

    def div(self, other: Rationnel) -> Rationnel:
        """ divise deux rationnels """
        return self.mult(other.inv())

    @classmethod
    def menu(cls) -> None:
        """ affiche le menu et demande à l'utilisateur de choisir une opération """
        choix = -1
        while choix != 0 :
            print("Menu :")
            i = 1
            print(f"{i} : Addition de deux rationnels")
            i += 1
            print(f"{i} : Opposé d'un rationnel")
            i += 1
            print(f"{i} : Soustraction de deux rationnels")
            i += 1
            print(f"{i} : Multiplication de deux rationnels")
            i += 1
            print(f"{i} : Inverse d'un rationnel")
            i += 1
            print(f"{i} : Division de deux rationnels")
            i += 1
            print(f"0 : Quitter")
            choix = int(input("Entrez votre choix : "))
            j = 1
            if choix == j:
                r1 = Rationnel.entree("Entrez le premier rationnel : ")
                r2 = Rationnel.entree("Entrez le second rationnel : ")
                r3 = r1.add(r2)
                print(f"{r1} + {r2} = {r3}")
            j += 1
            if choix == j:
                r = Rationnel.entree("Entrez un rationnel : ")
                r2 = r.opp()
                print(f"L'opposé de {r} est {r2}")
            j += 1
            if choix == j:
                r1 = Rationnel.entree("Entrez le premier rationnel : ")
                r2 = Rationnel.entree("Entrez le second rationnel : ")
                r3 = r1.moins(r2)
                print(f"{r1} - {r2} = {r3}")
            j += 1
            if choix == j:
                r1 = Rationnel.entree("Entrez le premier rationnel : ")
                r2 = Rationnel.entree("Entrez le second rationnel : ")
                r3 = r1.mult(r2)
                print(f"{r1} * {r2} = {r3}")
            j += 1
            if choix == j:
                r = Rationnel.entree("Entrez un rationnel : ")
                try:
                    r2 = r.inv()
                    print(f"L'inverse de {r} est {r2}")
                except ValueError as e:
                    print(f"Erreur : {e}")
            j += 1
            if choix == j:
                r1 = Rationnel.entree("Entrez le premier rationnel : ")
                r2 = Rationnel.entree("Entrez le second rationnel : ")
                r3 = r1.div(r2)
                print(f"{r1} / {r2} = {r3}")
            j += 1
            if choix == j:
                r1 = Rationnel.entree("Entrez le premier rationnel : ")
                r2 = Rationnel.entree("Entrez le second rationnel : ")
                r3 = r1.div(r2)
                print(f"{r1} / {r2} = {r3}")
            j += 1
            if choix == j:
                r1 = Rationnel.entree("Entrez le premier rationnel : ")
                r2 = Rationnel.entree("Entrez le second rationnel : ")
                r3 = r1.div(r2)
                print(f"{r1} / {r2} = {r3}")
            j += 1
            if choix == j:
                r1 = Rationnel.entree("Entrez le premier rationnel : ")
                r2 = Rationnel.entree("Entrez le second rationnel : ")
                r3 = r1.div(r2)
                print(f"{r1} / {r2} = {r3}")

class Mat22Rationnel:
    """ classe représentant une matrice 2x2 de rationnels """
    def __init__(self, a1 : Rationnel, b1 : Rationnel, a2 : Rationnel, b2 : Rationnel):
        self._a1 = a1
        self._b1 = b1
        self._a2 = a2
        self._b2 = b2

    @property
    def a1(self) -> Rationnel:
        """ retourne le coefficient a1 de la matrice """
        return self._a1

    @property
    def b1(self) -> Rationnel:
        return self._b1

    @property
    def a2(self) -> Rationnel:
        return self._a2

    @property
    def b2(self) -> Rationnel:
        return self._b2

    def __str__(self) -> str:
        """ retourne une représentation sous forme de chaîne de la matrice """
        return f"[[{self.a1}, {self.b1}], [{self.a2}, {self.b2}]]"

    def determinant(self) -> Rationnel:
        """ calcule le déterminant de la matrice """
        return self.a1.mult(self.b2).moins(self.a2.mult(self.b1))

class Vec2Rationnel:
    """ classe représentant un vecteur 2D de rationnels """
    def __init__(self, x : Rationnel, y : Rationnel):
        self._x = x
        self._y = y

    @property
    def x(self) -> Rationnel:
        """ retourne la composante x du vecteur """
        return self._x

    @property
    def y(self) -> Rationnel:
        """ retourne la composante y du vecteur """
        return self._y

    def __str__(self) -> str:
        """ retourne une représentation sous forme de chaîne du vecteur """
        return f"[{self.x}, {self.y}]"

class Sol22Rationnel:
    """ classe représentant une solution d'un système de deux équations à deux inconnues
      avec des coefficients rationnels 
      prend en compte le cas où le système n'a pas de solution unique (dét = 0)"""
    def __init__(self, sol_unique : bool = False, sol : Vec2Rationnel = None):
        self._sol_unique = sol_unique
        self._sol = sol

    @property
    def sol_unique(self) -> bool:
        """ retourne si la solution est unique """
        return self._sol_unique

    @property
    def sol(self) -> Vec2Rationnel:
        """ retourne la solution """
        return self._sol

    @classmethod
    def cree_sol_unique(cls, sol : Vec2Rationnel) -> Sol22Rationnel:
        """ crée une solution unique """
        return cls(True, sol)

    @classmethod
    def cree_pas_de_solution_unique(cls) -> Sol22Rationnel:
        """ crée une solution non unique """
        return cls(False, None)

    def egal(self, other: Sol22Rationnel) -> bool:
        """ teste si deux solutions sont égales """
        if self.sol_unique != other.sol_unique:
            return False
        if not self.sol_unique:
            return True
        return self.sol.x.egal(other.sol.x) and self.sol.y.egal(other.sol.y)

    def __str__(self) -> str:
        """ retourne une représentation sous forme de chaîne de la solution """
        if self.sol_unique:
            return f"Solution unique : x = {self.sol.x}, y = {self.sol.y}"
        else:
            return "Pas de solution unique"

class Sys22Rationnel:
    """ classe représentant un système de deux équations à deux inconnues avec des coefficients rationnels """
    def __init__(self, mat : Mat22Rationnel, second_membre : Vec2Rationnel):
        self._mat = mat
        self._second_membre = second_membre

    @property
    def mat(self) -> Mat22Rationnel:
        return self._mat

    @property
    def second_membre(self) -> Vec2Rationnel:
        return self._second_membre

    def __str__(self) -> str:
        """ retourne une représentation sous forme de chaîne du système """
        return f"{self.mat} * [x, y] = {self.second_membre}\n"

    @classmethod
    def entree(cls) -> Sys22Rationnel:
        print("système de deux équations à deux inconnues dans le corps des rationnels :")
        print("Le système est de la forme :")
        print("a1 * x + b1 * y = c1")
        print("a2 * x + b2 * y = c2")
        print("Entrez les coefficients du système :")
        a1 = Rationnel.entree("Entrez le coefficient a1 : ")
        b1 = Rationnel.entree("Entrez le coefficient b1 : ")
        a2 = Rationnel.entree("Entrez le coefficient a2 : ")
        b2 = Rationnel.entree("Entrez le coefficient b2 : ")
        c1 = Rationnel.entree("Entrez le coefficient c1 : ")
        c2 = Rationnel.entree("Entrez le coefficient c2 : ")
        return cls(Mat22Rationnel(a1, b1, a2, b2), Vec2Rationnel(c1, c2))

    @classmethod
    def sys_test1(cls) -> Sys22Rationnel:
        """ crée un système de test """
        a1 = Rationnel(2, 3)
        b1 = Rationnel(5, 4)
        a2 = Rationnel(3, 5)
        b2 = Rationnel(-7, 6)
        c1 = Rationnel(13, 12)
        c2 = Rationnel(-1, 30)
        return cls(Mat22Rationnel(a1, b1, a2, b2), Vec2Rationnel(c1, c2))

    @classmethod
    def test1(cls) -> None:
        """ teste la résolution d'un système de test """
        sys = cls.sys_test1()
        print(f"Le système de test est :\n{sys}")
        sol = sys.resoud()
        print(f"La solution calculée est :\n{sol}")
        sol_attendue = Sol22Rationnel.cree_sol_unique(Vec2Rationnel(Rationnel(4, 5), Rationnel(11, 25)))
        print(f"La solution attendue est :\n{sol_attendue}")
        if sol.egal(sol_attendue):
            print("Le test est réussi !")
        else:
            print("!!!!! Le test a échoué !!!!")

    def resoud(self) -> Sol22Rationnel:
        """ résout le système et retourne la solution """
        det = self.mat.determinant()
        if det.est_nul():
            return Sol22Rationnel.cree_pas_de_solution_unique()
        x1 = Mat22Rationnel(self.second_membre.x, self.mat.b1, self.second_membre.y, self.mat.b2).determinant()
        x = x1.div(det)
        y1 = Mat22Rationnel(self.mat.a1, self.second_membre.x, self.mat.a2, self.second_membre.y).determinant()
        y = y1.div(det)
        return Sol22Rationnel.cree_sol_unique(Vec2Rationnel(x, y))

    @classmethod
    def demande_et_resoud(cls) -> None:
        """ demande à l'utilisateur de saisir un système et affiche la solution """
        sys = cls.entree()
        print(f"Le système saisi est :\n{sys}")
        sol = sys.resoud()
        print(f"La solution du système est :\n{sol}")

def menu_principal() -> None:
    """ affiche le menu principal et demande à l'utilisateur de choisir une opération """
    choix = -1
    while choix != 0 :
        print("Menu :")
        i = 1
        print(f"{i} : Opérations sur les rationnels")
        i += 1
        print(f"{i} : test résolutioon sur système connu")
        i += 1
        print(f"{i} : Résolution d'un système de deux équations à deux inconnues avec des coefficients rationnels")
        i += 1
        print(f"0 : Quitter")
        choix = int(input("Entrez votre choix : "))
        j = 1
        if choix == j:
            Rationnel.menu()
        j += 1
        if choix == j:
            Sys22Rationnel.test1()
        j += 1
        if choix == j:
            Sys22Rationnel.demande_et_resoud()

if __name__ == "__main__":
    menu_principal()
