from abc import ABC, abstractmethod

class Paiement(ABC):
    def __init__(self, montant):
        if montant <= 0:
            raise ValueError("Le montant doit être positif")
        self._montant = montant
    
    @abstractmethod
    def payer(self):
        pass
    
    def _valider_montant(self):
        if self._montant <= 0:
            raise ValueError("Montant invalide pour le paiement")


class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        self.numero = self._valider_numero(numero)
        self.cvv = self._valider_cvv(cvv)
    
    def _valider_numero(self, numero):
        if not numero.isdigit() or len(numero) != 16:
            raise ValueError("Numéro de carte invalide (16 chiffres requis)")
        return numero
    
    def _valider_cvv(self, cvv):
        if not cvv.isdigit() or len(cvv) != 3:
            raise ValueError("CVV invalide (3 chiffres requis)")
        return cvv
    
    def payer(self):
        self._valider_montant()
        masked_numero = f"**** **** **** {self.numero[-4:]}"
        return f"Paiement carte de {self._montant}€ - Carte {masked_numero}"


class PayPal(Paiement):
    def __init__(self, montant, email, token):
        super().__init__(montant)
        self.email = self._valider_email(email)
        self.token = token
    
    def _valider_email(self, email):
        if "@" not in email or "." not in email:
            raise ValueError("Email PayPal invalide")
        return email
    
    def payer(self):
        self._valider_montant()
        return f"Paiement PayPal de {self._montant}€ - Compte {self.email}"


class Crypto(Paiement):
    def __init__(self, montant, wallet_id, reseau="BTC"):
        super().__init__(montant)
        self.wallet_id = self._valider_wallet(wallet_id)
        self.reseau = reseau.upper()
    
    def _valider_wallet(self, wallet_id):
        if len(wallet_id) < 10:
            raise ValueError("ID de portefeuille trop court")
        return wallet_id
    
    def payer(self):
        self._valider_montant()
        short_wallet = f"{self.wallet_id[:8]}...{self.wallet_id[-4:]}"
        return f"Paiement crypto de {self._montant}€ - {self.reseau} vers {short_wallet}"


def traiter_paiements(liste_paiements):
    print("=== TRAITEMENT DES PAIEMENTS ===")
    for i, paiement in enumerate(liste_paiements, 1):
        try:
            confirmation = paiement.payer()
            print(f"{i}. ✅ {confirmation}")
        except Exception as e:
            print(f"{i}. ❌ Erreur: {e}")


def calculer_total_paiements(liste_paiements):
    total = sum(paiement._montant for paiement in liste_paiements)
    return total


# Programme principal
if __name__ == "__main__":
    print("=== SYSTÈME DE PAIEMENT POLYMORPHE ===\n")
    
    # Création des paiements
    try:
        paiements = [
            CarteBancaire(150.50, "1234567812345678", "123"),
            PayPal(75.25, "client@example.com", "tok_abc123"),
            Crypto(300.00, "1A2b3C4d5E6f7G8h9I0j", "BTC"),
            CarteBancaire(45.90, "8765432187654321", "456"),
            PayPal(200.00, "acheteur@site.com", "tok_xyz789"),
            Crypto(125.75, "zYxWvUtSrQpOnMlKjIhG", "ETH")
        ]
        
        # Traitement de tous les paiements
        traiter_paiements(paiements)
        
        # Calcul du total
        total = calculer_total_paiements(paiements)
        print(f"\n--- TOTAL DES PAIEMENTS ---")
        print(f"Montant total traité : {total}€")
        
        # Démonstration du polymorphisme
        print(f"\n--- DÉMONSTRATION POLYMORPHISME ---")
        for paiement in paiements:
            classe_reelle = type(paiement).__name__
            print(f"{classe_reelle:15} -> {paiement.payer()}")
        
        # Vérification de l'abstraction
        print(f"\n--- VÉRIFICATION ABSTRACTION ---")
        for paiement in paiements:
            est_paiement = isinstance(paiement, Paiement)
            print(f"{type(paiement).__name__:15} est un Paiement : {est_paiement}")
            
    except ValueError as e:
        print(f"Erreur de création : {e}")


# Tests unitaires simples
def tests_unitaires():
    print("\n=== TESTS UNITAIRES ===")
    
    # Test CarteBancaire
    try:
        carte = CarteBancaire(100, "1234567812345678", "123")
        resultat = carte.payer()
        assert "100" in resultat and "carte" in resultat.lower()
        print("✓ Test CarteBancaire OK")
    except Exception as e:
        print(f"✗ Test CarteBancaire échoué : {e}")
    
    # Test PayPal
    try:
        paypal = PayPal(50, "test@test.com", "token123")
        resultat = paypal.payer()
        assert "50" in resultat and "paypal" in resultat.lower()
        print("✓ Test PayPal OK")
    except Exception as e:
        print(f"✗ Test PayPal échoué : {e}")
    
    # Test Crypto
    try:
        crypto = Crypto(200, "wallet1234567890", "BTC")
        resultat = crypto.payer()
        assert "200" in resultat and "crypto" in resultat.lower()
        print("✓ Test Crypto OK")
    except Exception as e:
        print(f"✗ Test Crypto échoué : {e}")
    
    # Test validation montant
    try:
        carte_invalide = CarteBancaire(-100, "1234567812345678", "123")
        print("✗ Test montant négatif échoué")
    except ValueError:
        print("✓ Test montant négatif OK")
    
    # Test validation numéro carte
    try:
        carte_invalide = CarteBancaire(100, "1234", "123")
        print("✗ Test numéro carte invalide échoué")
    except ValueError:
        print("✓ Test numéro carte invalide OK")
    
    print("Tests terminés!")

# Exécution des tests
if __name__ == "__main__":
    tests_unitaires()