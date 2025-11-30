class Animal:
    def parler(self):
        raise NotImplementedError("Cette methode doit etre redefinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


class Vache(Animal):
    def parler(self):
        return "Meuh !"


class Robot:
    def parler(self):
        return "Bip bip !"


def faire_parler(entite):
    print(entite.parler())


# Programme principal
if __name__ == "__main__":
    print("=== DEMONSTRATION DU POLYMORPHISME ===")
    
    # Creation d'une collection d'animaux
    animaux = [Chien(), Chat(), Chien(), Vache()]
    
    print("\n--- ANIMAUX QUI PARLENT ---")
    for animal in animaux:
        faire_parler(animal)
    
    # Demonstration du duck typing
    print("\n--- DUCK TYPING AVEC ROBOT ---")
    entites_mixtes = [Chien(), Chat(), Robot(), Vache(), Robot()]
    
    for entite in entites_mixtes:
        faire_parler(entite)
    
    # Test avec des methodes specifiques
    print("\n--- DETAILS DES ENTITES ---")
    for i, entite in enumerate(entites_mixtes, 1):
        type_entite = type(entite).__name__
        son = entite.parler()
        print(f"Entite {i}: {type_entite} -> {son}")
    
    # Verification du polymorphisme
    print(f"\n--- VERIFICATION POLYMORPHISME ---")
    chien = Chien()
    chat = Chat()
    vache = Vache()
    robot = Robot()
    
    print(f"Chien est un Animal: {isinstance(chien, Animal)}")
    print(f"Chat est un Animal: {isinstance(chat, Animal)}")
    print(f"Vache est un Animal: {isinstance(vache, Animal)}")
    print(f"Robot est un Animal: {isinstance(robot, Animal)}")
    print(f"Robot a une methode parler: {hasattr(robot, 'parler')}")
    
    # Demonstration avec fonction generique
    print(f"\n--- FONCTION GENERIQUE ---")
    def faire_parler_tous(entites):
        for entite in entites:
            if hasattr(entite, 'parler'):
                print(f"{type(entite).__name__}: {entite.parler()}")
            else:
                print(f"{type(entite).__name__}: ne sait pas parler")
    
    faire_parler_tous(entites_mixtes)