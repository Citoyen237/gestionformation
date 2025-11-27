from django.shortcuts import render,redirect,get_object_or_404
from django.views.generic.edit import UpdateView, DeleteView, CreateView
from django.views.generic import ListView
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy


from .models import *
from .forms import *
# Create your views here.

@login_required
def dashboard(request):
    users = CustomUser.objects.count()
    apprenants= Apprenants.objects.count()
    abonnements= Apprenants.objects.all()
    cours=Cours.objects.count()
    formations=Formation.objects.count()

    context = {
        'users':users,
        'apprenants':apprenants,
        'cours':cours,
        'formations':formations,
        'abonnements':abonnements
    }
    return render(request, 'dasboard.html', context)

@login_required
def liste_user(request):
    users = CustomUser.objects.all()
    return render(request, 'users/liste.html', {'users':users})

@login_required
def toggle_user_status(request, user_id):
        user = CustomUser.objects.get(id=user_id)
        if user.is_active:
            message= 'bloqué'
            user.is_active = 0
            # status_message = "Votre compte chez a été bloqué."       
        else:
            # Débloquer l'utilisateur
            message= 'débloqué'
            user.is_active = 1
            # status_message = "Votre compte a été réactivé."
        # Sauvegarder le changement
        user.save()

        messages.success(request, f'Utilisateur {message} avec success.')
        return redirect('users')  # Redirigez vers la liste des utilisateurs


class ListLecon(LoginRequiredMixin,ListView):
    model=Cours
    context_object_name = 'lecons'
    template_name = "lecons/liste.html"

class CreateCours(LoginRequiredMixin, CreateView):
   model = Cours
   form_class = CoursForm
   template_name = "lecons/create.html"
   success_url="../../cours/"

   def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "cours ajouté avec succès !")
        return response
   
class DeleteCours(LoginRequiredMixin,DeleteView):
   model = Cours
   template_name = "lecons/delete.html"
   success_url = reverse_lazy('cours')

   def delete(self, request, *args, **kwargs):
      response = super().delete(request, *args, **kwargs)
      message = messages.success(self.request, "Le cours a été supprimé avec succès")
      reponses = [response,message]
      return reponses

class UpdateCours(LoginRequiredMixin, UpdateView):
    model = Cours
    form_class = CoursForm
    template_name = "lecons/update.html"  # ou ton chemin réel
    success_url = reverse_lazy('cours')

    def put(self, request, *args, **kwargs):
      response = super().put(request, *args, **kwargs)
      message = messages.success(self.request, "le cours a été modifier avec succès")
      reponses = [response,message]
      return reponses

class ListFormation(LoginRequiredMixin,ListView):
    model=Formation
    context_object_name = 'formations'
    template_name = "formations/liste.html"

class CreateFormation(LoginRequiredMixin, CreateView):
   model = Formation
   form_class = FormationImagesForm
   template_name = "formations/create.html"
   success_url="../../formations/"

   def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "formation ajouté avec succès !")
        return response

class DeleteFormation(LoginRequiredMixin,DeleteView):
   model = Formation
   template_name = "formations/delete.html"
   success_url = reverse_lazy('formations')

   def delete(self, request, *args, **kwargs):
      response = super().delete(request, *args, **kwargs)
      message = messages.success(self.request, "La formation a été supprimé avec succès")
      reponses = [response,message]
      return reponses

class UpdateFormation(LoginRequiredMixin, UpdateView):
    model = Formation
    form_class = FormationImagesForm
    template_name = "formations/update.html" # ou ton chemin réel
    success_url = reverse_lazy('formations')

    def put(self, request, *args, **kwargs):
      response = super().put(request, *args, **kwargs)
      message = messages.success(self.request, "la formation a été modifier avec succès")
      reponses = [response,message]
      return reponses
    
class ListApprenant(LoginRequiredMixin,ListView):
    model=Apprenants
    context_object_name = 'apprenants'
    template_name = "apprenants/liste.html"

class CreateAbonnement(LoginRequiredMixin, CreateView):
   model = Apprenants
   form_class = AbonnementForm
   template_name = "apprenants/create.html"
   success_url="../../apprenants/"

   def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Abonnement ajouté avec succès !")
        return response

class DeleteAbonnement(LoginRequiredMixin,DeleteView):
   model = Apprenants
   template_name = "apprenants/delete.html"
   success_url = reverse_lazy('apprenants/')

   def delete(self, request, *args, **kwargs):
      response = super().delete(request, *args, **kwargs)
      message = messages.success(self.request, "Abonnement a été supprimé avec succès")
      reponses = [response,message]
      return reponses

class UpdateAbonnement(LoginRequiredMixin, UpdateView):
    model = Apprenants
    form_class = AbonnementForm
    template_name = "apprenants/update.html" # ou ton chemin réel
    success_url = reverse_lazy('apprenants')

    def put(self, request, *args, **kwargs):
      response = super().put(request, *args, **kwargs)
      message = messages.success(self.request, "Abonnement a été modifier avec succès")
      reponses = [response,message]
      return reponses

class ListMessage(LoginRequiredMixin,ListView):
    model=Message
    context_object_name = 'messages'
    template_name = "messages/liste.html"
