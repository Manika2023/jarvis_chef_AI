from django.urls import path
from jarvischef import views

urlpatterns = [
    path('',views.Home.as_view(),name="home")
]
