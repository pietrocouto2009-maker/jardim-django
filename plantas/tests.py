from django.test import TestCase
from django.urls import reverse

from .forms import PlantaForm
from .models import Planta


class PlantaTests(TestCase):
    def setUp(self):
        self.planta = Planta.objects.create(
            nome='Manjericão', categoria='erva', rega_dias=2
        )

    def test_home_lista_plantas(self):
        resposta = self.client.get(reverse('home'))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, 'Manjericão')

    def test_contador_de_visitas_na_sessao(self):
        self.client.get(reverse('home'))
        self.client.get(reverse('home'))
        self.assertEqual(self.client.session['visitas'], 2)

    def test_detalhe_404(self):
        resposta = self.client.get(reverse('detalhe', args=[999]))
        self.assertEqual(resposta.status_code, 404)

    def test_regar_so_aceita_post(self):
        url = reverse('regar', args=[self.planta.id])
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.post(url)
        self.planta.refresh_from_db()
        self.assertEqual(self.planta.regas, 1)

    def test_validacoes_do_formulario(self):
        dados = {'nome': 'A', 'categoria': 'flor', 'rega_dias': 0}
        form = PlantaForm(dados)
        self.assertFalse(form.is_valid())
        self.assertIn('nome', form.errors)
        self.assertIn('rega_dias', form.errors)

    def test_nome_duplicado(self):
        form = PlantaForm({'nome': 'manjericão', 'categoria': 'erva', 'rega_dias': 3})
        self.assertFalse(form.is_valid())
        self.assertIn('nome', form.errors)

    def test_cadastro_valido(self):
        resposta = self.client.post(reverse('cadastrar'), {
            'nome': 'Girassol', 'categoria': 'flor', 'rega_dias': 4,
            'descricao': 'Gosta de sol.',
        })
        nova = Planta.objects.get(nome='Girassol')
        self.assertRedirects(resposta, reverse('detalhe', args=[nova.id]))
