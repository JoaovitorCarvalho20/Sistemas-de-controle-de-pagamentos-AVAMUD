# Sistema de Gestão AVAMUD

## Objetivo do Sistema

Automatizar a gestão da AVAMUD (Associação dos Vendedores e Ambulantes), substituindo o controle manual (caderno/carnê) por uma solução web segura e centralizada.

## Tecnologias Utilizadas

- **Backend:** Python 3 + Django Framework (Segurança e Rapidez).
- **Frontend:** HTML5 + Bootstrap 5 (Responsividade).
- **Banco de Dados:** SQLite (Prototipação rápida, ideal para desenvolvimento).
- **Estilização Admin:** Django Jazzmin (Interface administrativa moderna).

## Atores do Sistema

- **Administrador (Presidente):** Possui acesso total ao sistema, com permissões para gerenciamento de usuários, configurações gerais e todas as funcionalidades disponíveis.
- **Tesoureiro:** Responsável pela gestão dos associados, lançamento de mensalidades, baixa de pagamentos e emissão de declarações de regularidade.

## Requisitos Funcionais Atendidos

- [X] Autenticação segura (Login/Logout).
- [X] CRUD de Associados (Cadastro, Edição, Visualização).
- [X] Controle Financeiro (Lançamento de mensalidades e baixa de pagamentos).
- [X] Dashboard de Gestão (Visão geral de caixa e inadimplência).
- [X] Emissão de Declaração de Regularidade (Com validação de débitos).
- [X] Upload de Comprovantes.

## Como Rodar o Sistema

Para configurar e executar o projeto em seu ambiente local, siga os passos abaixo:

### 1. Pré-requisitos

Certifique-se de ter o Python 3 instalado em sua máquina.

### 2. Clone o Repositório

```bash
git clone <https://github.com/JoaovitorCarvalho20/Sistemas-de-controle-de-pagamentos-AVAMUD.git>
cd sistema_avamud
```

### 3. Crie e Ative o Ambiente Virtual

É altamente recomendável usar um ambiente virtual para isolar as dependências do projeto.

```bash
python -m venv venv
```

- **Windows:**
  ```bash
  .\venv\Scripts\activate
  ```
- **macOS/Linux:**
  ```bash
  source venv/bin/activate
  ```

### 4. Instale as Dependências

Com o ambiente virtual ativado, instale as bibliotecas Python necessárias. Você precisará de um arquivo `requirements.txt` com as dependências do projeto (Django, Pillow, Jazzmin, etc.).

```bash
pip install Django Pillow django-jazzmin asgiref sqlparse
# Ou se você tiver um requirements.txt
# pip install -r requirements.txt
```

### 5. Configurações Iniciais do Django

Certifique-se de que a aplicação `core` esteja listada em `INSTALLED_APPS` no arquivo `sistema_avamud/settings.py`:

```python
# sistema_avamud/settings.py
INSTALLED_APPS = [
    # ...
    'core',
    'jazzmin',
]
```

### 6. Execute as Migrações

Crie e aplique as migrações do banco de dados para criar as tabelas necessárias.

```bash
python manage.py makemigrations core
python manage.py migrate
```

### 7. Crie um Superusuário (Administrador)

Para acessar o painel administrativo do Django e gerenciar o sistema, crie um superusuário:

```bash
python manage.py createsuperuser
```

Siga as instruções para definir o nome de usuário, e-mail e senha.

### 8. Inicie o Servidor de Desenvolvimento

Finalmente, inicie o servidor local do Django:

```bash
python manage.py runserver
```

O sistema estará disponível em `http://127.0.0.1:8000/`.

### 9. Acesso ao Painel Administrativo

Para acessar o painel de administração (Jazzmin), vá para `http://127.0.0.1:8000/admin/` e faça login com as credenciais do superusuário que você criou.
