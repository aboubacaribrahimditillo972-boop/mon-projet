


# ==========================================
#       GESTIONNAIRE DE PROFIL PYTHON
# ==========================================
0

def afficher_titre():
    print("\n" + "=" * 45)
    print("       🐍 GESTIONNAIRE DE PROFIL")
    print("=" * 45)


def creer_profil():
    print("\n--- CRÉATION DU PROFIL ---")

    nom = input("👤 Nom : ")
    age = input("🎂 Âge : ")
    ville = input("📍 Ville : ")
    objectif = input("💻 Objectif : ")

    profil = {
        "nom": nom,
        "age": age,
        "ville": ville,
        "objectif": objectif
    }

    print("\n✅ Profil créé avec succès !")

    return profil


def afficher_profil(profil):

    if profil is None:
        print("\n❌ Aucun profil disponible.")
        return

    print("\n--- 📋 MON PROFIL ---")

    print(f"👤 Nom       : {profil['nom']}")
    print(f"🎂 Âge       : {profil['age']} ans")
    print(f"📍 Ville     : {profil['ville']}")
    print(f"💻 Objectif  : {profil['objectif']}")


def menu():

    profil = None

    while True:

        afficher_titre()

        print("""
1. 👤 Créer un profil
2. 📋 Afficher le profil
3. 🗑️ Supprimer le profil
0. 🚪 Quitter
""")

        choix = input("👉 Votre choix : ")

        if choix == "1":
            profil = creer_profil()

        elif choix == "2":
            afficher_profil(profil)

        elif choix == "3":
            profil = None
            print("\n🗑️ Profil supprimé.")

        elif choix == "0":
            print("\n👋 Merci d'avoir utilisé le programme.")
            break

        else:
            print("\n❌ Choix invalide.")

        input("\nAppuyez sur Entrée pour continuer...")


# Démarrage du programme
menu()
