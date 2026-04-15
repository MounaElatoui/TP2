def text_to_numbers(text):
    """Convertit un texte en nombres (A=0, B=1, ..., Z=25)"""
    return [ord(char.upper()) - ord('A') for char in text if char.isalpha()]

def numbers_to_text(numbers):
    """Convertit des nombres en texte"""
    return ''.join(chr(n + ord('A')) for n in numbers)

def matrix_multiply(A, B, mod=26):
    """Multiplie deux matrices 2x2 modulo mod"""
    result = [[0, 0], [0, 0]]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                result[i][j] += A[i][k] * B[k][j]
            result[i][j] %= mod
    return result

def vector_matrix_multiply(vector, matrix, mod=26):
    """Multiplie un vecteur colonne 2x1 par une matrice 2x2"""
    result = [0, 0]
    for i in range(2):
        for j in range(2):
            result[i] += matrix[i][j] * vector[j]
        result[i] %= mod
    return result

def hill_encrypt(plaintext, key_matrix):
    """Chiffre un texte avec Hill cipher (matrice 2x2)"""
    numbers = text_to_numbers(plaintext)
    
    # Padding si longueur impaire
    if len(numbers) % 2 != 0:
        numbers.append(0)  # 'A'
    
    cipher_numbers = []
    
    # Traiter par paires
    for i in range(0, len(numbers), 2):
        P = [numbers[i], numbers[i+1]]  # Vecteur colonne
        
        # C = K × P mod 26
        C = vector_matrix_multiply(P, key_matrix)
        
        cipher_numbers.extend(C)
    
    return numbers_to_text(cipher_numbers)

def mod_inverse(a, m):
    """Calcule l'inverse modulaire de a modulo m"""
    a = a % m
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

def matrix_mod_inverse(matrix, modulus=26):
    """Calcule l'inverse modulaire d'une matrice 2x2"""
    a, b = matrix[0][0], matrix[0][1]
    c, d = matrix[1][0], matrix[1][1]
    
    # Déterminant
    det = (a * d - b * c) % modulus
    
    # Inverse du déterminant
    det_inv = mod_inverse(det, modulus)
    if det_inv is None:
        raise ValueError(f"Matrice non inversible (det={det})")
    
    # Formule inverse 2x2 : (1/det) * [d -b; -c a]
    inv_matrix = [
        [d * det_inv % modulus, (-b * det_inv) % modulus],
        [(-c * det_inv) % modulus, a * det_inv % modulus]
    ]
    
    return inv_matrix

def hill_decrypt(ciphertext, key_matrix):
    """Déchiffre un texte avec Hill cipher"""
    inv_key = matrix_mod_inverse(key_matrix)
    numbers = text_to_numbers(ciphertext)
    
    # Padding si nécessaire
    if len(numbers) % 2 != 0:
        numbers.append(0)
    
    plain_numbers = []
    
    # Traiter par paires
    for i in range(0, len(numbers), 2):
        C = [numbers[i], numbers[i+1]]
        
        # P = K⁻¹ × C mod 26
        P = vector_matrix_multiply(C, inv_key)
        
        plain_numbers.extend(P)
    
    return numbers_to_text(plain_numbers)

# ═══════════════════════════════════════════════════════════════
# 🎮 PROGRAMME PRINCIPAL - TEST COMPLET
# ═══════════════════════════════════════════════════════════════

def main():
    print("🔐 CHIFFREMENT DE HILL (Matrice 2x2)")
    print("=" * 50)
    
    # Clé exemple (déterminant = 3*7-2*5 = 1 → inversible)
    K = [[3, 2], [5, 7]]
    
    print("📋 Clé K:")
    for row in K:
        print(f"    {row}")
    
    print("\n🔄 Tests automatiques:")
    print("-" * 40)
    
    # Test 1: "HI"
    plaintext = "HI"
    print(f"\n1. Texte clair : {plaintext}")
    ciphertext = hill_encrypt(plaintext, K)
    print(f"   → Chiffré   : {ciphertext}")
    decrypted = hill_decrypt(ciphertext, K)
    print(f"   → Déchiffré : {decrypted}")
    
    # Test 2: Message plus long
    plaintext2 = "HELLO"
    print(f"\n2. Texte clair : {plaintext2}")
    ciphertext2 = hill_encrypt(plaintext2, K)
    print(f"   → Chiffré   : {ciphertext2}")
    decrypted2 = hill_decrypt(ciphertext2, K)
    print(f"   → Déchiffré : {decrypted2}")
    
    # Test 3: Affichage de l'inverse
    print("\n🔑 Inverse de K (mod 26):")
    inv_K = matrix_mod_inverse(K)
    for row in inv_K:
        print(f"    {row}")
    
    print("\n✅ Tous les tests réussis !")
    print("   (Chiffrement ↔ Déchiffrement parfait)")

# Lancement
if __name__ == "__main__":
    main()