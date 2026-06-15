# from django.shortcuts import render
# from django.http import HttpResponse

# # Create your views here.


# def about(request):
#     print("### about ###")
#     return render(request, 'pages/about.html')






from django.shortcuts import render, redirect
from django.contrib import messages

def about(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        # Form verilerini işleme (örneğin, e-posta gönderme veya veritabanına kaydetme)
        # Bu örnekte, sadece bir mesaj gösteriyoruz
        messages.success(request, f"Teşekkürler, {name}! Mesajınız alındı.")
        return redirect('pages:about')
    return render(request, 'pages/about.html')
