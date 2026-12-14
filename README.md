# Controle de Gastos

Sistema web desenvolvido em Django para registrar receitas, despesas e
categorias financeiras de cada usuário.

## Funcionalidades

- Cadastro e autenticação de usuários.
- Perfil automático para cada usuário.
- CRUD de categorias.
- CRUD de transações.
- Pesquisa por descrição ou categoria.
- Resumo de saldo, receitas e despesas.
- Mensagens de sucesso e erro.
- Proteção de dados por usuário.

## Models

- `Perfil`: relacionamento OneToOne com `User`, com saldo inicial zero.
- `Categoria`: pertence a um usuário e possui nome legível.
- `Transacao`: pertence a um usuário e a uma categoria; usa `PROTECT` para
  impedir exclusão de categoria com transações vinculadas.

## Execução local

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install Django
python manage.py migrate
python manage.py runserver
```

Acesse `http://127.0.0.1:8000`.

## Testes

```powershell
python manage.py test
```

Os testes cobrem os models, relacionamentos, propriedade dos dados,
validação de entradas, exclusão por POST e proteção de categorias.

## Estrutura

- `ControleGastos/models.py`: models e relacionamentos.
- `ControleGastos/forms.py`: validação dos formulários.
- `ControleGastos/views.py`: regras de negócio e respostas HTTP.
- `core/urls.py`: rotas nomeadas.
- `templates/`: layout base e páginas herdadas.
- `static/css/`: estilos responsivos com Bootstrap 5.

## Segurança

Os formulários POST possuem token CSRF. Consultas usam `get_object_or_404`
com filtro pelo usuário autenticado. O arquivo `.gitignore` protege ambiente
virtual, banco SQLite e arquivos `.env`.
