from rest_framework.routers import DefaultRouter
from . import views
from django.urls import path

urlpatterns = [
    path('users/',views.users_listview),
    path('users/create/',views.users_create),
    path('users/<int:pk>/',views.users_detail),
    path('users/<int:pk>/update/',views.users_update),
    path('users/<int:pk>/delete/',views.users_delete),
    path('users/<int:pk>/patch/',views.users_patch)

]



    

