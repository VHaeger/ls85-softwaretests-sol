"""
Baustein 03 – Testmethoden (Black-Box, White-Box, Grey-Box)
Startvorlage – bearbeite diese Datei für deine Aufgaben.
"""


# ============================================================
# Aufgabe 1 – Black-Box-Test (Implementierung absichtlich unten)
# ============================================================

def authentifiziere_benutzer(benutzername: str, passwort: str) -> bool:
    """
    Prüft, ob Benutzername und Passwort gültig sind.

    Spezifikation (für Black-Box-Tests):
    - Benutzername: 3–20 Zeichen, nur Buchstaben, Zahlen, Unterstrich
    - Passwort: mindestens 8 Zeichen
    - Bekannte gültige Kombination: 'admin' / 'geheim123'
    - Gibt True zurück wenn gültig, False wenn ungültig

    Hinweis: Schau dir die Implementierung erst NACH dem Erstellen
    deiner Black-Box-Testfälle an!
    """
    # --- Implementierung (erst nach Aufgabe 1a lesen!) ---
    import re

    if not benutzername or not passwort:
        return False

    if not re.match(r'^[a-zA-Z0-9_]{3,20}$', benutzername):
        return False

    if len(passwort) < 8:
        return False

    gueltige_benutzer = {"admin": "geheim123", "testuser": "passwort1"}
    return gueltige_benutzer.get(benutzername) == passwort

print(authentifiziere_benutzer('admin', 'geheim123'))
print(authentifiziere_benutzer('Tom', 'Passwort'))
print(authentifiziere_benutzer('Brauer', 'Passwor'))
print(authentifiziere_benutzer('0123456789abcdefghijklmn', 'Passwort'))
print(authentifiziere_benutzer('T_B_C_D_T_BTBTBT', 'Passwort'))
print(authentifiziere_benutzer('T+B+C+D+T+BTBTBT', 'Passwort'))
print(authentifiziere_benutzer('admin', 'Passw_/('))

# Aufgabe 1b) – Führe deine Testfälle hier aus:
if __name__ == "__main__":
    print("=== Aufgabe 1 – Black-Box-Tests: authentifiziere_benutzer ===")

    # TODO: Füge deine Testfälle aus der Tabelle ein
    # Beispiel (TC01):
    ergebnis = authentifiziere_benutzer("admin", "geheim123")
    print(f"TC01: admin/geheim123 → {ergebnis} (erwartet: True)")

    # TC02: TODO
    # TC03: TODO
    # ...


# ============================================================
# Aufgabe 2 – White-Box-Test: Kontrollflussgraph & Coverage
# ============================================================

def kategorisiere_bestellung(betrag: float, ist_neukunde: bool, gutscheincode: str) -> str:
    """
    Kategorisiert eine Bestellung und gibt eine Priorität zurück.

    Erstelle den Kontrollflussgraphen dieser Funktion für Aufgabe 2.
    """
    if betrag <= 0:
        return "UNGUELTIG"

    if ist_neukunde:
        prioritaet = "HOCH"
    else:
        prioritaet = "NORMAL"

    if gutscheincode == "VIP2024":
        prioritaet = "HOCH"

    if betrag >= 500:
        if prioritaet == "HOCH":
            return "EXPRESS"
        else:
            return "PRIORITAET"

    return prioritaet


# Aufgabe 2b+c) – Testfälle für Statement und Branch Coverage:
if __name__ == "__main__":
    print("\n=== Aufgabe 2 – White-Box Coverage: kategorisiere_bestellung ===")

    # es braucht mindestens 4 Testfälle und jede Anweisung einmal auszuführen
    # Anweisung
    print(kategorisiere_bestellung(-10, False, "")) # -> UNGUELTIG
    print(kategorisiere_bestellung(600, True, "")) # -> EXPRESS
    print(kategorisiere_bestellung(600, False, "")) # -> PRIORITAET
    print(kategorisiere_bestellung(100, False, "VIP2024")) # -> HOCH

    # branch
    print(kategorisiere_bestellung(100, True, "")) # -> HOCH
    print(kategorisiere_bestellung(100, False, "")) # -> NORMAL
    print(kategorisiere_bestellung(600, True, "VIP2024")) # -> EXPRESS
    # Es muss mehr Testfälle für Zweige geben, da sonst nicht alle Zweige abgedeckt werden.