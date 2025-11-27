from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic.edit import UpdateView, DeleteView, CreateView
from django.contrib import messages
from admin_site.forms import *
from admin_site.models import *
from django.contrib.auth import get_user_model, login,logout
from .forms import *
from django.http import HttpResponse, HttpResponseForbidden

# Create your views here.
def index(request):
    return render(request, "index.html")


def apropos(request):
    url=request.path
    return render(request, "a_propos.html", {'url':url})

def formation(request):
    formations = Formation.objects.all()
    return render(request, "formation.html", {'formations':formations})

def  get_cours(request, formation_id):
    formation = Formation.objects.filter(id=formation_id).first()
    cours = Cours.objects.filter(formation=formation_id)
    context = {
        'formation':formation,
        'cours':cours
    }
    return render(request, 'lecons.html', context)

def  download_cour(request, cour_id):
  # 1️⃣ On récupère le cours
    cours = get_object_or_404(Cours, id=cour_id)
    formation = cours.formation

   # Vérifier si utilisateur connecté
    if not request.user.is_authenticated:
        messages.error(request, "Veuillez vous connecter pour télécharger ce cours.")
        return redirect(request.META.get('HTTP_REFERER', 'cours_forma'))

    # Vérifier si utilisateur est un apprenant de cette formation
    try:
        apprenant = Apprenants.objects.get(user=request.user, formation=formation)
    except Apprenants.DoesNotExist:
        messages.error(request, "Vous n'êtes pas inscrit à cette formation.")
        return redirect(request.META.get('HTTP_REFERER', 'cours_forma'))

    # Vérifier la validité de la formation
    if timezone.now() > apprenant.expiration_date:
        messages.error(request, "Votre accès à cette formation a expiré.")
        return redirect(request.META.get('HTTP_REFERER', 'cours_forma'))

    # 5️⃣ Si tout est bon, on télécharge le fichier
    filename = f"cours_{cours.titre}.pdf"
    response = HttpResponse(cours.file, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response


def equipe(request):
    url=request.path
    return render(request, "equipe.html", {'url':url})


class SendMessage(CreateView):
   model = Message
   form_class = MessageForm
   template_name = "contact.html"
   success_url="/contact/"

   def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Votre  message a ete envoye avec success !")
        return response

# Create your views here
def loginPage(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():   
           email = form.cleaned_data.get('email')
           password = form.cleaned_data.get('password')
           UserModel = get_user_model()
           try:
                user = UserModel.objects.get(email=email)
                if user.check_password(password):
                    if not user.is_active:
                        messages.error(request, "Votre compte est bloqué. Veuillez contacter l'administration.")
                    else:
                        login(request,user)
                        messages.success(request, f'Bienvenue {user.first_name}!')
                        return redirect('formation')  # Remplacez 'home' par le nom de l'URL de votre page d'accueil
                else:  
                    messages.error(request, 'Email ou mot de passe incorrect.')
           except UserModel.DoesNotExist:
                messages.error(request, 'Email ou mot de passe incorrect.')    
    else:
        form = LoginForm()
    return render(request, 'connexion.html', {'form':form})

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():   
            last_name = form.cleaned_data.get('last_name')
            first_name = form.cleaned_data.get('first_name')
            telephone = form.cleaned_data.get('telephone')
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')
            user = User.objects.create_user(username=first_name,first_name=first_name,telephone=telephone,last_name=last_name, email=email, password=password)
            if user is not None :
                login(request,user)
                messages.success(request, f'Bienvenue {user.first_name}! votre a ete cree avec sucess')
                return redirect('formation')  # Remplacez 'home' par le nom de l'URL de votre page d'accueil

            else:
                messages.error('erreur')
    else:
        form = RegisterForm()
    
    return render(request, 's_inscrire.html', {'form':form})

def logoutPage(request):
    logout(request)
    messages.success(request, 'Vous avez été déconnecté avec succès.')
    return redirect('login')