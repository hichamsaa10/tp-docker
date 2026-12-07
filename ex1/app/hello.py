import os

env = os.getenv("APP_ENV", "dev")
print(f"=== Mini-quiz Docker (environnement : {env}) ===")
reponse = input("Quelle commande liste les conteneurs actifs ? ")
if reponse.strip() == "docker ps":
    print("Bravo !")
else:
    print("Raté, la réponse était : docker ps")
