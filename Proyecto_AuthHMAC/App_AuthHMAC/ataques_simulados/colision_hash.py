from hashlib import sha256

contraseña1 = "abc123"
contraseña2 = "xyz789"

hash1 = sha256(contraseña1.encode()).hexdigest()
hash2 = sha256(contraseña2.encode()).hexdigest()

print(f"{contraseña1} → {hash1}")
print(f"{contraseña2} → {hash2}")

if hash1 == hash2:
    print("⚠️ ¡Colisión detectada!")
else:
    print("✅ No hay colisión.")
