from django import forms

from .models import Planta


class PlantaForm(forms.ModelForm):
    class Meta:
        model = Planta
        fields = ['nome', 'categoria', 'rega_dias', 'descricao']
        labels = {
            'nome': 'Nome da planta',
            'categoria': 'Categoria',
            'rega_dias': 'Regar a cada quantos dias?',
            'descricao': 'Como cuidar?',
        }

    def clean_nome(self):
        nome = self.cleaned_data['nome'].strip()
        if len(nome) < 2:
            raise forms.ValidationError('O nome precisa ter pelo menos 2 letras.')
        if Planta.objects.filter(nome__iexact=nome).exists():
            raise forms.ValidationError('Já existe uma planta com esse nome!')
        return nome

    def clean_rega_dias(self):
        rega_dias = self.cleaned_data['rega_dias']
        if rega_dias < 1:
            raise forms.ValidationError('A rega precisa acontecer a cada 1 dia ou mais.')
        if rega_dias > 30:
            raise forms.ValidationError('O máximo é regar a cada 30 dias.')
        return rega_dias
