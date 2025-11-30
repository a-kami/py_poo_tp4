from abc import ABC, abstractmethod
import math

class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} - aire : {self.aire():.2f}"


class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur


class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur


class Carre(Rectangle):
    def __init__(self, cote):
        super().__init__(cote, cote)
        self.cote = cote

    def __str__(self):
        return f"Carre (cote={self.cote}) - aire : {self.aire():.2f}"


class ColorMixin:
    def __init__(self, couleur="noir"):
        self.couleur = couleur
    
    def avec_couleur(self):
        return f"{self.__class__.__name__} {self.couleur} - aire : {self.aire():.2f}"


class CercleColore(Cercle, ColorMixin):
    def __init__(self, rayon, couleur="noir"):
        Cercle.__init__(self, rayon)
        ColorMixin.__init__(self, couleur)
    
    def __str__(self):
        return self.avec_couleur()


# Tests unitaires simples
def tester_aires():
    print("=== TESTS UNITAIRES ===")
    
    # Test Cercle
    cercle = Cercle(3)
    attendu_cercle = math.pi * 9
    assert abs(cercle.aire() - attendu_cercle) < 0.01, "Erreur calcul cercle"
    print("✓ Test cercle OK")
    
    # Test Rectangle
    rectangle = Rectangle(4, 5)
    assert rectangle.aire() == 20, "Erreur calcul rectangle"
    print("✓ Test rectangle OK")
    
    # Test Triangle
    triangle = Triangle(6, 2)
    assert triangle.aire() == 6, "Erreur calcul triangle"
    print("✓ Test triangle OK")
    
    # Test Carre
    carre = Carre(4)
    assert carre.aire() == 16, "Erreur calcul carre"
    print("✓ Test carre OK")
    
    print("Tous les tests sont passes !")


# Programme principal
if __name__ == "__main__":
    print("=== CALCUL D'AIRES - POLYMORPHISME ===")
    
    # Collection heterogene de formes
    formes = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2),
        Carre(4),
        CercleColore(2, "rouge"),
        Rectangle(3, 7)
    ]
    
    print("\n--- LISTE DES FORMES ---")
    for forme in formes:
        print(forme)
    
    # Calcul de l'aire totale
    print(f"\n--- AIRE TOTALE ---")
    aire_totale = sum(forme.aire() for forme in formes)
    print(f"Aire totale de toutes les formes : {aire_totale:.2f}")
    
    # Demonstration du polymorphisme
    print(f"\n--- DEMONSTRATION POLYMORPHISME ---")
    for forme in formes:
        nom_classe = type(forme).__name__
        aire_calculee = forme.aire()
        print(f"{nom_classe:15} -> aire() = {aire_calculee:6.2f}")
    
    # Verification abstraction
    print(f"\n--- VERIFICATION ABSTRACTION ---")
    for forme in formes:
        print(f"{type(forme).__name__:15} est une Forme : {isinstance(forme, Forme)}")
    
    # Tests unitaires
    print(f"\n")
    tester_aires()
    
    # Demonstration erreur avec classe abstraite
    print(f"\n--- TEST CLASSE ABSTRAITE ---")
    try:
        forme_abstraite = Forme()  # Doit echouer
    except TypeError as e:
        print(f"Erreur attendue : {e}")