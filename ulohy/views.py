from django.shortcuts import render, HttpResponse

def ahoj(request):
    return HttpResponse("<h1>ahoj.</h1>")

def o_mne(request):
    kontext = {
        "meno" : "Dano",
        "vek": 17,
        "zaluby": ["hudba", "pivo", "branik v petke", "programovanie"]
    }
    return render(request, "ulohy/o_mne.html", kontext)