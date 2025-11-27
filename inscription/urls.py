from django.urls import path
from .views import *

urlpatterns = [
    path('',index, name='index'),
    path('contact/',SendMessage.as_view(), name='contact'),
    path('a-propos/',apropos, name='apropos'),
    path('nos-formations/', formation, name='formation'),
    path('formations/<int:formation_id>/cours/', get_cours , name="cours_forma"),
    path("cours/<int:cour_id>/telecharger/", download_cour, name="download"),

    path('s-inscrire/', register, name='inscription'),
    path('deconnexion/', logoutPage, name='logout'),
    path('login/', loginPage, name="login"),
]