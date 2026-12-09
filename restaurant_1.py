menu = {
    "pizza": 12.50,
    "soep": 6.00,
    "pasta": 11.00,
    "salade": 8.50,
    "ijs": 4.50
}


def toon_hoofdmenu():
    print()
    print("=== Hoofdmenu ===")
    print("1 - toon het menu")
    print("2 - doe een bestelling")
    print("3 - rond de bestelling af")
    print()


def toon_menu(menu):
    print("=== Menu van Restaurant Illia ===")
    for gerecht, prijs in menu.items():
        print(f"- {gerecht.capitalize():<10} €{prijs:.2f}")


def doe_bestelling(menu):
    gerecht = input("Wat wilt u bestellen? ").strip().lower()
    if gerecht in menu:
        prijs = menu[gerecht]
        print(f"Uw bestelling is bevestigd: {gerecht} voor €{prijs:.2f}.")
    else:
        print("Dit gerecht staat helaas niet op het menu.")


print("Welkom bij Restaurant Illia!")

bezig = True

while bezig:
    toon_hoofdmenu()
    keuze = input("Maak een keuze (1, 2 of 3): ").strip()
    print()

    match keuze:
        case "1":
            toon_menu(menu)
        case "2":
            doe_bestelling(menu)
        case "3":
            print("Bedankt voor uw bezoek aan Restaurant Illia! Tot ziens!")
            bezig = False
        case _:
            print("Ongeldige invoer! Kies 1, 2 of 3.")
