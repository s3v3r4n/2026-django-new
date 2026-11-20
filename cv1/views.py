from django.shortcuts import render

def cv1_index(request):
    context = {
        'meno': 'Daniel Pokorný',
    }
    return render(request, 'cv1/cv1_index.html', context)

def cv1_obchod(request):
    produkty = [
        {'nazov': 'Zošit', 'cena': 3.50},
        {'nazov': 'Ceruzka', 'cena': 1.20},
        {'nazov': 'Taška', 'cena': 29.90},
        {'nazov': 'USB kľúč', 'cena': 8.00},
    ]

    max_cena_str = request.GET.get('max_cena', '').strip()

    if max_cena_str != '':
        try:
            max_cena = float(max_cena_str.replace(',', '.'))
            produkty = [p for p in produkty if p['cena'] <= max_cena]
        except ValueError:
            pass  

    context = {
        'produkty': produkty,
        'max_cena': max_cena_str,  
    }
    return render(request, 'cv1/cv1_obchod.html', context)


def cv1_body(request):
    context = {}
    
    if request.method == 'POST':
        
        body_str = request.POST.get('body', '').replace(',', '.')
        max_str = request.POST.get('maximum', '').replace(',', '.')
        
        try:
            body = float(body_str)
            maximum = float(max_str)
            
            if maximum > 0:
                percenta = (body / maximum) * 100
                
                if percenta >= 90:
                    znamka = 1
                elif percenta >= 75:
                    znamka = 2
                elif percenta >= 50:
                    znamka = 3
                elif percenta >= 30:
                    znamka = 4
                else:
                    znamka = 5
                
                
                body_fmt = f"{body:g}".replace('.', ',')
                max_fmt = f"{maximum:g}".replace('.', ',')
                perc_fmt = f"{percenta:.1f}".replace('.', ',')
                
                context['vysledok'] = f"{body_fmt} z {max_fmt} bodov = {perc_fmt} % → známka {znamka}"
            else:
                context['chyba'] = "Maximum musí byť väčšie ako 0."
        except ValueError:
            context['chyba'] = "Zadaj platné číselné hodnoty."

    return render(request, 'cv1/cv1_body.html', context)

