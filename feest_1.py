aanmeldingen = set()
playlist = []
statussen = {}


def toon_hoofdmenu():
    print()
    print("=== Schoolfeest Beheer ===")
    print("1 - Registreer aanmeldingen")
    print("2 - Bekijk aanmeldingen")
    print("3 - Voeg nummer toe aan playlist")
    print("4 - Bekijk playlist")
    print("5 - Verwerk betaling")
    print("6 - Verwerk aanwezigheid")
    print("7 - Bekijk status")
    print("8 - Einde programma")
    print()


def registreer_aanmeldingen(aanmeldingen, statussen):
    invoer = input("Voer namen in (gescheiden door een komma): ")
    namen = invoer.split(",")
    toegevoegd = 0

    for naam in namen:
        schone_naam = naam.strip().title()
        if schone_naam != "":
            if schone_naam in aanmeldingen:
                print(f"{schone_naam} is al aangemeld.")
            else:
                aanmeldingen.add(schone_naam)
                statussen[schone_naam] = (False, False)
                print(f"{schone_naam} is aangemeld!")
                toegevoegd += 1

    if toegevoegd == 0:
        print("Er zijn geen nieuwe aanmeldingen toegevoegd.")


def bekijk_aanmeldingen(aanmeldingen):
    if len(aanmeldingen) == 0:
        print("Er zijn nog geen aanmeldingen.")
    else:
        print("=== Aanmeldingen ===")
        for naam in aanmeldingen:
            print(f"- {naam}")


def voeg_nummer_toe(playlist):
    titel = input("Wat is de titel van het nummer? ").strip()
    artiest = input("Wie is de artiest? ").strip()

    if titel == "" or artiest == "":
        print("Vul zowel een titel als een artiest in.")
    else:
        nummer = (artiest, titel)
        playlist.append(nummer)
        print(f"'{artiest} - {titel}' is toegevoegd aan de playlist!")


def bekijk_playlist(playlist):
    if len(playlist) == 0:
        print("De playlist is nog leeg.")
    else:
        print("=== Playlist ===")
        nummer_index = 1
        for artiest, titel in playlist:
            print(f"{nummer_index}. {artiest} - {titel}")
            nummer_index += 1


def verwerk_betaling(aanmeldingen, statussen):
    naam = input("Voor welke persoon is er betaald? ").strip().title()

    if naam == "":
        print("Je hebt geen naam ingevuld.")
    elif naam in aanmeldingen:
        betaald, aanwezig = statussen[naam]
        if betaald:
            print(f"{naam} heeft al betaald.")
        else:
            statussen[naam] = (True, aanwezig)
            print(f"Betaling voor {naam} is verwerkt!")
    else:
        print(f"{naam} is niet aangemeld voor het schoolfeest.")


def verwerk_aanwezigheid(aanmeldingen, statussen):
    naam = input("Welke persoon is aangekomen op het feest? ").strip().title()

    if naam == "":
        print("Je hebt geen naam ingevuld.")
    elif naam in aanmeldingen:
        betaald, aanwezig = statussen[naam]
        if aanwezig:
            print(f"{naam} is al als aanwezig geregistreerd.")
        else:
            statussen[naam] = (betaald, True)
            print(f"{naam} is nu gemarkeerd als aanwezig!")
            if not betaald:
                print(f"Let op: {naam} heeft nog niet betaald.")
    else:
        print(f"{naam} is niet aangemeld voor het schoolfeest.")


def bekijk_status(aanmeldingen, statussen):
    naam = input("Voor welke naam wil je de status zien? ").strip().title()

    if naam == "":
        print("Je hebt geen naam ingevuld.")
    elif naam in aanmeldingen:
        betaald, aanwezig = statussen[naam]
        print(f"Status van {naam}:")
        print("- Aangemeld: Ja")
        if betaald:
            print("- Betaald: Ja")
        else:
            print("- Betaald: Nee")
        if aanwezig:
            print("- Aanwezig: Ja")
        else:
            print("- Aanwezig: Nee")
    else:
        print(f"{naam} is niet aangemeld voor het schoolfeest.")


print("Welkom bij het Schoolfeest programma!")

while True:
    toon_hoofdmenu()
    keuze = input("Kies je optie (1 t/m 8): ").strip()
    print()

    match keuze:
        case "1":
            registreer_aanmeldingen(aanmeldingen, statussen)
        case "2":
            bekijk_aanmeldingen(aanmeldingen)
        case "3":
            voeg_nummer_toe(playlist)
        case "4":
            bekijk_playlist(playlist)
        case "5":
            verwerk_betaling(aanmeldingen, statussen)
        case "6":
            verwerk_aanwezigheid(aanmeldingen, statussen)
        case "7":
            bekijk_status(aanmeldingen, statussen)
        case "8":
            print("Einde programma. Veel plezier op het schoolfeest!")
            break
        case _:
            print("Ongeldige invoer! Kies een getal van 1 t/m 8.")
