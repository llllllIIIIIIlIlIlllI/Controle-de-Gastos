# Diário de Uso Racional da IA

## 1. Auditoria do projeto

- **Prompt enviado à IA:** "Compare o projeto Django com os requisitos do
  desafio e indique lacunas antes de alterar o código."
- **Sugestão da IA:** Auditar models, templates, segurança, testes e
  documentação.
- **Decisão:** Mantive a arquitetura existente e corrigi os pontos concretos
  encontrados, sem alterar o tema do sistema.

## 2. Correção de segurança e CRUD

- **Prompt enviado à IA:** "Corrija o fluxo de edição, exclusão e acesso aos
  dados de cada usuário."
- **Sugestão da IA:** Usar `get_object_or_404` filtrado por usuário, excluir
  apenas por POST com CSRF e usar o formulário correto em cada operação.
- **Decisão:** Adotei essas mudanças e tratei `ProtectedError` ao excluir
  categorias com transações.

## 3. Testes e documentação

- **Prompt enviado à IA:** "Crie testes focados e documentação compatível com
  os requisitos do desafio."
- **Sugestão da IA:** Cobrir models, isolamento por usuário, validação,
  exclusão segura e README.
- **Decisão:** Mantive testes de comportamento, adicionei `.gitignore` e
  README, e revisei os resultados com `python manage.py test`.
