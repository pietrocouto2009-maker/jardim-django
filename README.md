# 🌱 Jardim Django

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![Licença](https://img.shields.io/badge/licença-MIT-green)
![Nível](https://img.shields.io/badge/nível-iniciante-7bed9f)

> Um site de **jardinagem** feito com **Django** para organizar e cuidar das suas plantas.
> Projeto desenvolvido a partir da apostila **“Construindo o Fliperama Django”**, adaptando o tema de jogos para plantas.

<!-- Dica: tire um print da página inicial, salve em docs/preview.png e descomente a linha abaixo -->
<!-- ![Prévia do Jardim Django](docs/preview.png) -->

---

## ✨ O que o site faz

- 🪴 **Lista as plantas** do jardim em cartões coloridos
- 🔎 **Abre a página de cada planta** com categoria, frequência de rega e cuidados
- 💧 **Registra regas** (e guarda no banco de dados)
- 🚿 **Minijogo "Treino de regador"** direto no navegador
- ➕ **Cadastra plantas novas**, com um formulário que confere as respostas
- 🎟️ **Conta quantas vezes** você visitou o jardim (usando a sessão)

---

## 🧱 Bases tecnológicas praticadas

| Base | Onde aparece no projeto |
|---|---|
| **Renderização de HTML** | `render()` transforma templates em páginas |
| **Templates e estilização** | `base.html`, `home.html` e `style.css` (tema verde e terra) |
| **Componentes** | `_card.html` e `_menu.html`, usados com `{% include %}` |
| **Estados** | Banco de dados (plantas e regas), sessão (visitas) e variável JavaScript (gotas do minijogo) |
| **Roteamento e navegação** | `urls.py`, rotas com parâmetro, `{% url %}`, menu e links |
| **Eventos** | Botões em JavaScript e botão de regar (POST) |
| **Formulários e validação** | `PlantaForm` com regras `clean_nome` e `clean_rega_dias` |

---

## 🛠️ Tecnologias

- [Python](https://www.python.org/) 3.10 ou superior
- [Django](https://www.djangoproject.com/) 5.x
- HTML, CSS e JavaScript puros (sem frameworks de front-end)
- SQLite (já vem com o Django)

---

## 🚀 Como rodar o projeto

```bash
# 1. Clone o repositório
git clone https://github.com/pietrocouto2009-maker/jardim-django.git
cd jardim-django

# 2. Crie e ative o ambiente virtual
python -m venv venv

# Windows:
venv\Scripts\activate
# Linux ou Mac:
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Crie o banco de dados
python manage.py migrate

# 5. (Opcional) Carregue 5 plantas de exemplo
python manage.py loaddata plantas_exemplo

# 6. (Opcional) Crie um usuário para entrar no painel /admin
python manage.py createsuperuser

# 7. Ligue o jardim!
python manage.py runserver
```

Abra **http://127.0.0.1:8000** no navegador. 🎉

> Sem plantas cadastradas a página inicial fica vazia. Carregue os exemplos (passo 5), cadastre em **/nova/** ou use o painel **/admin/**.

Para rodar os testes automáticos:

```bash
python manage.py test
```

---

## 🗺️ Rotas do site

| Endereço | O que mostra | Apelido (`name`) |
|---|---|---|
| `/` | Lista de plantas | `home` |
| `/planta/<id>/` | Detalhes de uma planta | `detalhe` |
| `/planta/<id>/regar/` | Registra uma rega (somente POST) | `regar` |
| `/nova/` | Formulário de cadastro | `cadastrar` |
| `/admin/` | Painel de administração | — |

---

## 📁 Estrutura do projeto

```
jardim-django/
├── manage.py
├── requirements.txt
├── jardim/                  # configurações do projeto
│   ├── settings.py
│   └── urls.py
└── plantas/                 # app principal
    ├── models.py            # model Planta
    ├── views.py             # home, detalhe, regar, cadastrar
    ├── urls.py              # rotas do app
    ├── forms.py             # PlantaForm e validações
    ├── admin.py
    ├── tests.py
    ├── fixtures/plantas_exemplo.json
    ├── migrations/
    ├── templates/plantas/
    │   ├── base.html
    │   ├── home.html
    │   ├── detalhe.html
    │   ├── cadastrar.html
    │   ├── _card.html       # componente: cartão da planta
    │   └── _menu.html       # componente: menu
    └── static/plantas/
        ├── style.css
        └── app.js
```

---

## ✅ Regras de validação do formulário

| O que digitar | O que acontece |
|---|---|
| Tudo vazio | Erros de campo obrigatório |
| Nome com 1 letra | "O nome precisa ter pelo menos 2 letras." |
| Nome já cadastrado (ignora maiúsculas) | "Já existe uma planta com esse nome!" |
| Rega a cada `0` dias | "A rega precisa acontecer a cada 1 dia ou mais." |
| Rega a cada `40` dias | "O máximo é regar a cada 30 dias." |
| Dados corretos | Planta salva e redirecionamento para a página dela |

---

## 🚀 Ideias para continuar

- [ ] **Ranking:** mostrar as plantas mais regadas (`order_by('-regas')`)
- [ ] **Apagar planta:** rota com POST usando `planta.delete()`
- [ ] **Busca:** filtrar plantas por nome com `nome__icontains`
- [ ] **Filtro por categoria:** links no menu para cada categoria
- [ ] **Novo componente:** um `_botao.html` reutilizável
- [ ] **Minijogo melhorado:** cronômetro de 10 segundos com `setTimeout`

---

## 🤝 Como contribuir

1. Faça um *fork* do projeto
2. Crie uma branch: `git checkout -b minha-melhoria`
3. Faça o commit: `git commit -m "Adiciona minha melhoria"`
4. Envie para o GitHub: `git push origin minha-melhoria`
5. Abra um *Pull Request*

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

Feito com 💚 e Django para quem gosta de plantas e está aprendendo a programar.
