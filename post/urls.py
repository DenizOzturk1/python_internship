from django.urls import path
from . import views

urlpatterns = [
    path('index/', views.post_index, name='post_index'),
    path('create/', views.post_create, name='post_create'),
    path('post/detail/<slug:slug>/', views.post_detail, name='post_detail'),
    path('update/<slug:slug>/', views.post_update, name='post_update'),
    path('delete/<slug:slug>/', views.post_delete, name='post_delete'),
]



# urlpatterns = [
#     path("", views.home_view, name="home"),
# ]
#  path("index/",views,post_index, name="index"),
#     path("detail/",views.post_detail, name="detail"),
#     path("create/",views.post_create, name="create"),
#     path("update/",views.post_update, name="update"),
#     path("delete/",views.post_delete, name="delete"),
