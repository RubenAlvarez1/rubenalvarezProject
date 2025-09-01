from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

def montana(request):
    bicis_montana = [
        {
            'modelo': 'Trail 7',
            'marca': 'Trek',
            'precio': '$699.990',
            'foto': 'img/montaña1.jpg'
        },
        {
            'modelo': 'Rockhopper',
            'marca': 'Specialized',
            'precio': '$749.990',
            'foto': 'img/montaña2.jpg'
        },
        {
            'modelo': 'Talon',
            'marca': 'Giant',
            'precio': '$829.990',
            'foto': 'img/montaña3.jpg'
        }
    ]
    return render(request, 'bicis.html', {'bicis': bicis_montana, 'categoria': 'Montaña'})

def electrica(request):
    bicis_electrica = [
        {
            'modelo': 'RadCity',
            'marca': 'Rad Power',
            'precio': '$1,599.990',
            'foto': 'img/electrica1.webp'
        },
        {
            'modelo': 'Vado',
            'marca': 'Specialized',
            'precio': '$2,899.990',
            'foto': 'img/electrica2.webp'
        },
        {
            'modelo': 'CrossCurrent',
            'marca': 'Juiced',
            'precio': '$1,899.990',
            'foto': 'img/electrica3.webp'
        }
    ]
    return render(request, 'bicis.html', {'bicis': bicis_electrica, 'categoria': 'Eléctrica'})

def bmx(request):
    bicis_bmx = [
        {
            'modelo': 'Legion L100',
            'marca': 'Mongoose',
            'precio': '$299.990',
            'foto': 'img/bmx1.webp'
        },
        {
            'modelo': 'Dice',
            'marca': 'WeThePeople',
            'precio': '$449.990',
            'foto': 'img/bmx2.webp'
        },
        {
            'modelo': 'Complete',
            'marca': 'Sunday',
            'precio': '$379.990',
            'foto': 'img/bmx3.webp'
        }
    ]
    return render(request, 'bicis.html', {'bicis': bicis_bmx, 'categoria': 'BMX'})
