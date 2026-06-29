Aufgabe 0

a 
    - Was ist der grundlegende Unterschied zwischen Black-Box- und White-Box-Test?
        Bei Whitebox kennt der Tester den Code der Software bei Black box kennt er diesen nicht
    - Welche Frage stellt der Tester beim Black-Box-Test?
        Passen die ausgegebenen zu den eingegebenen Werte
    - Welche Frage stellt der Tester beim White-Box-Test?
        Fuktionieren alle möglichen Programmabläufe fehlerfrei

b
    | Situation                                                             | Methode |
    |-----------------------------------------------------------------------|---------|
    | Ein Kunde testet, ob er sich einloggen kann                           | Black   |
    | Ein Entwickler prüft, ob alle if-Zweige durchlaufen werden            | White   |
    | Ein Tester gibt verschiedene Passwörter ein und schaut, was passiert  | Black   |
    | Ein Entwickler misst die Testabdeckung (Coverage)                     | White   |
    | Ein externes Testteam prüft das System gegen die Spezifikation        | Black   |

c
    Es ist sinnvol Black-box und White-box zu kombinieren da beide einen anderen Blickwinkel auf das Programm liefern. Da bei beiden unterschieliche Aktionen durchgeführt werden können.


Aufgabe 2 a

                           +------------------+
                           |      Start       |
                           +------------------+
                                     |
                                     v
                         +----------------------+
                         | betrag <= 0 ?        |
                         +----------------------+
                          | Ja             | Nein
                          v                v
                +----------------+   +----------------------+
                | return          |   | ist_neukunde ?      |
                | "UNGUELTIG"     |   +----------------------+
                +----------------+      | Ja           | Nein
                                        v              v
                              +---------------+   +----------------+
                              | prioritaet =  |   | prioritaet =   |
                              | "HOCH"        |   | "NORMAL"       |
                              +---------------+   +----------------+
                                       \            /
                                        \          /
                                         v        v
                                 +------------------------+
                                 | gutscheincode ==       |
                                 | "VIP2024" ?            |
                                 +------------------------+
                                   | Ja             | Nein
                                   v                |
                           +----------------+        |
                           | prioritaet =   |        |
                           | "HOCH"         |        |
                           +----------------+        |
                                   \                /
                                    \              /
                                     v            v
                             +----------------------+
                             | betrag >= 500 ?      |
                             +----------------------+
                              | Ja             | Nein
                              v                v
                    +----------------------+   +------------------+
                    | prioritaet ==        |   | return           |
                    | "HOCH" ?             |   | prioritaet       |
                    +----------------------+   +------------------+
                      | Ja            | Nein
                      v               v
            +----------------+   +-------------------+
            | return         |   | return            |
            | "EXPRESS"      |   | "PRIORITAET"      |
            +----------------+   +-------------------+