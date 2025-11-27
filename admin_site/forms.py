from django import forms
from .models import *

class BaseFormationForm(forms.ModelForm):
    """Formulaire de base pour Formations avec bootstrap intégré"""
    class Meta:
        model = Formation
        fields = ['titre', 'image', 'description']
        labels = {
            'image':'Televerser une images'
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class FormationImagesForm(BaseFormationForm):
    def clean_file(self):
        file = self.cleaned_data.get('image')
        if file:
            if file.size > 3 * 1024 * 1024:  # 3 Mo
                raise forms.ValidationError("L'image ne doit pas dépasser 3 Mo.")
            valid_extensions = ['.jpg', '.jpeg', '.png', '.gif']
            if not any(file.name.lower().endswith(ext) for ext in valid_extensions):
                raise forms.ValidationError("Le fichier doit être une image (JPG, JPEG, PNG ou GIF).")
        return file

    def save(self, commit=True):
        instance = super().save(commit=False)
        if commit:
            instance.save()
        return instance

class CoursForm(forms.ModelForm):
    class Meta:
        model = Cours
        fields = ['titre', 'formation','file', 'description']
        widgets = {
            'file': forms.ClearableFileInput(attrs={'accept': '.pdf'}),
        }

    def clean_file(self):
        file = self.cleaned_data.get('file')
        if file:
            if file.size > 3 * 1024 * 1024:
                raise forms.ValidationError("Le fichier ne doit pas dépasser 3 Mo.")
            if not file.name.lower().endswith('.pdf'):
                raise forms.ValidationError("Le fichier doit être au format PDF.")
        return file

 
    def __init__(self, *args, **kwargs):
        super(CoursForm, self).__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})

class AbonnementForm(forms.ModelForm):
   class Meta:
        model=Apprenants
        fields = ['formation', 'user','duree']
        labels = {
            'duree':'Duree de la formation'
        }
        widgets ={
            'duree':forms.NumberInput(attrs={'class':'form-control'}),
            'user': forms.Select(attrs={'class':'form-control'}),
            'formation': forms.Select(attrs={'class':'form-control'}),
        }

class MessageForm(forms.ModelForm):
   class Meta:
        model=Message
        fields = ['nom', 'email','objet', 'description']
        labels = {
            'description':'Message'
        }
        widgets ={
             'nom':forms.TextInput(attrs={'class':'form-control'}),
             'objet':forms.TextInput(attrs={'class':'form-control'}),
             'email':forms.EmailInput(attrs={'class':'form-control'}),
             'description':forms.Textarea(attrs={'class':'form-control'}),
        }