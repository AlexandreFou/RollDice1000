import numpy as np

# 1️⃣ Simuler 1000 lancers d'un dé à 6 faces
lancers = np.random.randint(1, 7, size=1000)

# 2️⃣ Compter combien de fois chaque face apparaît
# np.bincount compte le nombre d’occurrences de chaque entier
# [1:] pour ignorer l’indice 0, car le dé commence à 1
counts = np.bincount(lancers)[1:]

# 3️⃣ Afficher les résultats sous forme de tableau lisible
print("Face : Nombre de sorties")
for face, count in enumerate(counts, start=1):
    print(f"{face} : {count}")
