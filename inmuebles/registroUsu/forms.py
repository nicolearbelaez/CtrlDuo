from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile, TipoUsuario

class RegistroUsuarioForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label='Correo electrónico',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'ejemplo@correo.com'
        })
    )
    first_name = forms.CharField(
        max_length=100,
        required=True,
        label='Nombre',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Tu nombre'
        })
    )
    last_name = forms.CharField(
        max_length=100,
        required=True,
        label='Apellido',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Tu apellido'
        })
    )
    
    # Campos del perfil
    tipo_usuario = forms.ChoiceField(
        choices=TipoUsuario.choices,
        label='Tipo de usuario',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    tipo_documento = forms.ChoiceField(
        choices=[
            ('CC', 'Cédula de Ciudadanía'),
            ('CE', 'Cédula de Extranjería'),
            ('PASAPORTE', 'Pasaporte'),
        ],
        label='Tipo de documento',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    documento_identidad = forms.CharField(
        max_length=20,
        required=True,
        label='Número de documento',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '1234567890'
        })
    )
    
    telefono = forms.CharField(
        max_length=15,
        required=True,
        label='Teléfono',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '+57 300 123 4567'
        })
    )
    
    ciudad = forms.CharField(
        max_length=100,
        required=True,
        label='Ciudad',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Tu ciudad'
        })
    )
    
    direccion = forms.CharField(
        max_length=255,
        required=False,
        label='Dirección',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Calle 123 #45-67'
        })
    )
    
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']
        labels = {
            'username': 'Nombre de usuario',
        }
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre de usuario'
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget = forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Contraseña'
        })
        self.fields['password2'].widget = forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirmar contraseña'
        })
        self.fields['password1'].label = 'Contraseña'
        self.fields['password2'].label = 'Confirmar contraseña'
    
    def clean_documento_identidad(self):
        documento = self.cleaned_data.get('documento_identidad')
        if Profile.objects.filter(documento_identidad=documento).exists():
            raise forms.ValidationError('Este documento ya está registrado.')
        return documento
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        
        if commit:
            user.save()
            # Actualizar el perfil
            profile = user.profile
            profile.tipo_usuario = self.cleaned_data['tipo_usuario']
            profile.tipo_documento = self.cleaned_data['tipo_documento']
            profile.documento_identidad = self.cleaned_data['documento_identidad']
            profile.telefono = self.cleaned_data['telefono']
            profile.ciudad = self.cleaned_data['ciudad']
            profile.direccion = self.cleaned_data.get('direccion', '')
            profile.save()
        
        return user