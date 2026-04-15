

# Version compacte pour l'exercice

def affine_chiffre(texte, a, b):
    return ''.join(chr(((a * (ord(c) - 65) + b) % 26) + 65) for c in texte.upper())

def affine_dechiffre(texte, a, b):
    # Calcul de l'inverse modulaire
    a_inv = next(i for i in range(26) if (a * i) % 26 == 1)
    return ''.join(chr(((a_inv * ((ord(c) - 65) - b)) % 26) + 65) for c in texte.upper())

# Paramètres
a, b = 5, 8

print("=== CHIFFREMENT AFFINE ===")
print(f"Clé : a={a}, b={b}\n")

# Question 1
print("Question 1 - Chiffrement :")
print(f"  MPSSIR → {affine_chiffre('MPSSIR', a, b)}")
print(f"  HELLO  → {affine_chiffre('HELLO', a, b)}")

# Question 2
print(f"\nQuestion 2 - Déchiffrement :")
print(f"  ZEBBW → {affine_dechiffre('ZEBBW', a, b)}")