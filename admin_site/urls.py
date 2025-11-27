from django.urls import path
from .views import *

urlpatterns = [
   path('', dashboard, name='dashboard'),
   path('utilisateur/', liste_user, name='users'),
   path('utilisateur/<int:user_id>/locked', toggle_user_status, name="toggle_user_status"),

path('cours/', ListLecon.as_view(), name='cours'),
path('cours/ajouter-une-cour/', CreateCours.as_view(), name='cours_create'),
path("cours/<int:pk>/supprimer-un-cour", DeleteCours.as_view(), name="cours_delete"),
path("cours/<int:pk>/modifier-un-cour", UpdateCours.as_view(), name="cours_update"),


path('formations/', ListFormation.as_view(), name='formations'),
path('formations/ajouter-une-formation/', CreateFormation.as_view(), name='formations_create'),
path('formations/<int:pk>/supprimer-une-formation/', DeleteFormation.as_view(), name='formations_delete'),
path('formations/<int:pk>/modifier-une-formation/', UpdateFormation.as_view(), name='formations_update'),

path('apprenants/', ListApprenant.as_view(), name='apprenants'),
path('apprenants/cree-un-abonnement/', CreateAbonnement.as_view(), name='apprenants_create'),
path('apprenants/<int:pk>/supprimer-un-abonnement/', DeleteAbonnement.as_view(), name='apprenants_delete'),
path('apprenants/<int:pk>/modifier-un-abonnement/', UpdateAbonnement.as_view(), name='apprenants_update'),

path('messages/', ListMessage.as_view(), name='messages'),
]