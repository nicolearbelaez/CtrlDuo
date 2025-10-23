# inmuebles/forms.py
from django import forms
from .models import Inmueble

class InmuebleForm(forms.ModelForm):
    class Meta:
        model = Inmueble
        fields = [
            'nombre', 'tipo', 'tipo_otro',
            'direccion', 'ciudad', 'descripcion',
            'valor_arriendo', 'disponible', 'imagen'
        ]
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 4}),
            'tipo_otro': forms.TextInput(attrs={'placeholder': 'Especifica otro tipo (p. ej. terreno baldío)'}),
        }

    def clean(self):
        cleaned = super().clean()
        tipo = cleaned.get('tipo')
        tipo_otro = cleaned.get('tipo_otro')
        if tipo == 'OTRA' and not tipo_otro:
            self.add_error('tipo_otro', 'Debes especificar el tipo cuando eliges "Otra".')
        return cleaned
