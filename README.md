# Nossa Rota

> Conexões que ajudam a produção a acontecer.

Projeto Integrador de **Análise e Desenvolvimento de Sistemas** — Faculdade Senac Pernambuco · 2026.2
Tema: **"Digitalizando o Agreste Têxtil"**

## Sobre o projeto

O **Nossa Rota** é uma plataforma web/mobile de descoberta e conexão para os pequenos negócios do Polo Têxtil do Agreste (Caruaru, Toritama e Santa Cruz do Capibaribe).

Hoje, quem produz precisa buscar materiais, serviços e parceiros em canais separados, e comparar preço, quantidade mínima, localização e entrega nem sempre é simples. Sobras de material também acabam subaproveitadas. O Nossa Rota reúne essas informações em um só lugar, com anúncios padronizados, e acompanha a produção a partir da conexão entre as partes.

**Persona de referência:** Cristina Tereza, costureira e produtora de pequeno porte.

## Funcionalidades

- Cadastro de participantes (comércio, facção ou empresa), com CNPJ opcional.
- Anúncios de materiais, equipamentos e sobras, com preço, unidade, quantidade, cidade e modalidades de entrega.
- Cadastro de serviços (corte, costura, bordado, estamparia e outros).
- Busca e filtros por termo, categoria, cidade e condições da oferta.
- Conexão entre interessado e anunciante, com mensagem opcional.
- Acompanhamento da produção em quadro por etapas, no estilo Trello: cada cartão é um pedido que reúne várias peças e passa por etapas fixas, com histórico de cada mudança.

**Fora desta versão:** pagamentos integrados, avaliações e reputação, compras coletivas e verificação empresarial complexa.

## Tecnologias

- Python e Django
- Django REST Framework (API)
- SQLite no desenvolvimento
- Front End separado, que consome a API

## Estrutura do repositório

```
.
├── backend/      # API em Django (config, apps, fixtures, common)
├── docs/         # Documentação do projeto
└── README.md
```

Apps do back end: `contas`, `catalogo`, `ofertas`, `conexoes` e `pedidos`.

## Como executar o back end

Pré-requisito: Python 3.13 ou superior.

1. Clone o repositório e entre na pasta `backend/`.
2. Crie e ative um ambiente virtual.
3. Instale as dependências do arquivo de requisitos de desenvolvimento.
4. Copie o `.env.example` para `.env` e preencha `SECRET_KEY`, `ALLOWED_HOSTS` e `DEBUG`.
5. Aplique as migrações (`python manage.py migrate`).
6. Carregue os dados iniciais da pasta `fixtures/` com `loaddata`.
7. Inicie o servidor (`python manage.py runserver`).

## Documentação

Os documentos do projeto ficam na pasta [`docs/`](./docs):

- Ideação
- Dossiê de Ideação e Moodboard
- Apresentação
- Regras de Negócio e Requisitos
- Relatório do Banco de Dados

## Equipe

| Integrante                         | Atuação                                 |
| ---------------------------------- | --------------------------------------- |
| Barbara Ingrid Santos da Silva     | Documentação, Pesquisa e Banco de Dados |
| Carlos Eduardo da Silva Santos     | Banco de Dados                          |
| Eduardo Santos Alves Castro        | Front End                               |
| Cauany Maria da Silva              | Front End                               |
| Lucas Matos de Arruda Silva        | Front End                               |
| Arthur Miguel G. do Espirito Santo | Back End e Banco de Dados               |
| Selton João Duarte Fonseca         | Back End                                |
| Abraão Gomes Lucena Cavalcanti     | Back End e Análise de Requisitos        |
| Pedro Victor Andrade Palmeira      | Análise de Requisitos                   |

## Status

Projeto acadêmico em desenvolvimento. Os models do back end estão prontos; seguem serializers, views, autenticação, permissões, busca e integração com o Front End.


## Como rodar (Windows)

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements/dev.txt
copy .env.example .env
cd backend
python manage.py migrate
python manage.py loaddata cidades categorias unidades modalidades_entrega etapas
python manage.py runserver
```

Abra http://127.0.0.1:8000/ (telas) e http://127.0.0.1:8000/api/cidades/ (API). Antes, troque a SECRET_KEY no .env.
O Front-end fica em `frontend/` e, com DEBUG=True, é entregue pelo próprio Django.

Link do figma para protótipo rápido: https://www.figma.com/design/FChzlXdKRctZglyd0cR6Qi/Prot%C3%B3tipo-PI?node-id=0-1&t=ZVDWMSYfvKNzEwVL-1
