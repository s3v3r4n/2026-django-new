from django.shortcuts import render

def domace(request):
    ulohy = {
        "uloha1": "Dokončiť projekt z programovania",
        "uloha2": "Naučiť sa na test z matematiky",
        "uloha3": "Napísať referát z dejepisu",
    }
    return render(request, 'domace/domace.html', ulohy)

def du2_vizitka(request):
    udaje = {
        "meno": "Daniel Pokorný",
        "trieda": "3. AT",
        "vek": 17,
        "predmety":["Programovanie","Odborná prax","3D technológie"],

    }
    return render(request, 'domace/du2_vizitka.html', udaje)

def du3_teplota(request):
    vysledok = None
    jednotka = ""
    chyba = ""
    teplota = ""
    smer = "c_f"

    if request.method == "POST":
        teplota = request.POST.get("teplota", "")
        smer = request.POST.get("smer", "c_f")
        try:
            hodnota = float(teplota)
            if smer == "c_f":
                vysledok = hodnota * 9 / 5 + 32
                jednotka = "°F"
            elif smer == "f_c":
                vysledok = (hodnota - 32) * 5 / 9
                jednotka = "°C"
            else:
                chyba = "Neplatný smer prevodu."
        except ValueError:
            chyba = "Zadajte platnú teplotu."

    return render(request, 'domace/du3_teplota.html', {
        "vysledok": vysledok,
        "jednotka": jednotka,
        "chyba": chyba,
        "teplota": teplota,
        "smer": smer,
    })
