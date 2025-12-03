from django.shortcuts import render
from .models import Taom,TaomKategoriyasi

# Create your views here.

def menu_bosh_sahifa(request):
    taomlar = Taom.objects.all()
    kategoriyalar = TaomKategoriyasi.objects.all()
    context = {'taomlar': taomlar,'kategoriyalar': kategoriyalar, 'title': 'Resoran Menusi'}
    
    return render(request,'menu_bosh_sahifa.html', context)

def kategoriyalar_royxati(request):
    kategoriyalar = TaomKategoriyasi.objects.all()
    context = {'kategoriyalar': kategoriyalar, 'title': 'Taomlar Kategoriyasi'}
    
    return render(request, 'kategoriyalar_royxati.html', context)

def kategoriya_taomlari(request, kategoriya_id):
    kategoriya = TaomKategoriyasi.objects.filter(id=kategoriya_id).first()
    taomlar = Taom.objects.filter(kategoriya=kategoriya)
    context = {
        'kategoriya': kategoriya,'taomlar': taomlar,'title': f"{kategoriya.nomi} Taomlari"}
    
    return render(request, 'kategoriya_taomlari.html', context)

def taom_detali(request, taom_id):
    taom = Taom.objects.filter(id=taom_id).first()
    kategoriyalar = TaomKategoriyasi.objects.all()
    
    context = {'taom': taom,'kategoriyalar': kategoriyalar,'title': taom.sarlavha}
    
    return render(request, 'taom_detail.html', context)

