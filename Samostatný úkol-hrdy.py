print("\nKonfigurátor zdícího systému")
print("  ****************************")

# identifikace autora
print("\nJméno a příjmení: Jonáš Hrdý")
print("Telefon:          753902123")
print("Email:            aon@seznam.cz")

#Heslo a přihlašovací jméno
jmeno = "stavebnik"
heslo = "stavba"
zadane_jmeno = input("\nZadejte uživatelské jméno: ")
zadane_heslo = input("Zadejte heslo: ")

#Rozměry
if (zadane_jmeno == jmeno and zadane_heslo == heslo):
    delka_steny = int(input("\nZadejte délku stěny (metry): "))
    vyska_steny = int(input("Zadejte výšku stěny (metry): "))
    delka_okna = int(input("Zadejte délku okna (metry): "))
    sirka_okna = int(input("Zadejte šířku okna (metry): "))
    
    tvarnice = 0.1
    cislo = float(tvarnice)
    Obsah = delka_steny * vyska_steny
    Obsah_okna = delka_okna * sirka_okna
    Obsah_steny = delka_steny * vyska_steny - delka_okna * sirka_okna
    tvarniceks = Obsah_steny / cislo

    #Vypis informací
    print(f"\nPlocha stěny včetně okna: ",Obsah, "m2")
    print(f"Plocha okna: ",Obsah_okna, "m2")
    print(f"Plocha stěny bez okna: ",Obsah_steny, "m2")
    print(f"Počet tvárnic potřebných k vyzdění plochy stěny: ",int(tvarniceks), "ks")
    
    print("\nDostupnost materiálu na pobočkách v ČR")
    print("**************************************")
    print("| Město      | Druh materiálu  | Počet kusů na pobočce |")
    print("********************************************************")
    praha = 500
    brno = 300
    ostrava = 700
    if (praha > tvarniceks):
        print("| Praha      | tvárnice        | 500                   |")
    else:
        exit
    if (brno > tvarniceks):
        print("| Brno       | tvárnice        | 300                   |")
    else:
        exit
    if (ostrava > tvarniceks):
        print("| Ostrava    | tvárnice        | 700                   |")
    else:
        exit
    print("\n")
else:
    print("\nZadali jste chybné jméno nebo heslo.")
    print("\n")