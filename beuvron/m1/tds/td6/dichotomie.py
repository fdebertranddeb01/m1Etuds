import random

def trouve_par_dichotomie(vals : list[int],x : int) -> int:
    """ vals est une liste triée d'entiers, x est un entier
        retourne l'indice du premier élément de vals supérieur ou égal à x,
         ou len(vals) si x est plus grand que tous les éléments de vals"""
    debut = 0
    fin = len(vals)
    while debut < fin:
        milieu = (debut + fin) // 2
        if vals[milieu] < x:
            debut = milieu + 1
        else:
            fin = milieu
    return debut

def liste_triee_aleatoire(n : int, borne : int) -> list[int]:
    """ retourne une liste triée d'entiers aléatoires de longueur n
        dont les éléments sont compris entre 0 et borne"""
    from random import randint
    return sorted([randint(0,borne) for i in range(n)])

def test_trouve_par_dichotomie():
    """ teste la fonction trouve_par_dichotomie """
    for i in range(100):
        n = random.randint(0, 100)
        borne = random.randint(0, 100)
        vals = liste_triee_aleatoire(n, borne)
        x = random.randint(0, borne + 10)
        indice = trouve_par_dichotomie(vals, x)
        assert indice == len(vals) or vals[indice] >= x
        assert indice == 0 or vals[indice - 1] < x

if __name__ == "__main__":
    test_trouve_par_dichotomie()
    print("Tous les tests sont passés avec succès.")
    
