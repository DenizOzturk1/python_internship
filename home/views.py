from django.shortcuts import render, HttpResponse


def home_view(request): 
    if request.user.is_authenticated:
        context={
            "isim":"Deniz"
        }
    else:
        context={
            "isim": "Misafir"
        }
    return render(request, 'home.html',context)



# Create your views here.
# def home_view(request):
#     return render(request, 'home.html',{})


# def home_view(request): 
#     if request.user.is_authenticated:
#         context={
#             "isim":"Deniz"
#         }
#     else:
#         context={
#             "isim": "Misafir"
#         }
#     return render(request, 'home.html',context)
