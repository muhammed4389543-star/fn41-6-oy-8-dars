from django.shortcuts import render, redirect
from .models import Mahsulot
from .forms import MahsuloForm


# Create your views here.

def home(request):
    mahsulotlar = Mahsulot.objects.all()

    return render(request, 'index.html', {'mahsulotlar':mahsulotlar})


def mahsulot_qoshish(request):
    if request.method == "POST":
        form = MahsuloForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MahsuloForm()
    return render(request, 'mahsulot_form.html', {'form':form})