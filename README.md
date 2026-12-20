
# Radar de Concursos — API

API REST para gerenciamento e acompanhamento de concursos públicos.

O projeto permite centralizar informações sobre oportunidades,
remunerações, lotações, vagas, datas de inscrição e provas,
facilitando a organização dos candidatos.

Desenvolvido como MVP da sprint de Desenvolvimento Full Stack
Básico da pós-graduação em Engenharia de Software da PUC-Rio.

## Tecnologias utilizadas

- Python 3.12
- Flask
- Flask-OpenAPI3
- Flask-CORS
- Pydantic
- SQLAlchemy
- SQLite
- Swagger UI

## Funcionalidades

- Cadastro de concursos públicos.
- Listagem e consulta individual.
- Atualização e exclusão de registros.
- Pesquisa por órgão ou cargo.
- Filtros por status, remuneração mínima e lotação.
- Indicadores quantitativos por status.
- Validação dos dados e das datas de inscrição.
- Documentação interativa da API.

## Estrutura do projeto

    radar-concursos-api/
    ├── app.py
    ├── database.py
    ├── models.py
    ├── schemas.py
    ├── routes.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

- app.py: inicialização e configuração da aplicação.
- database.py: configuração do banco de dados e das sessões.
- models.py: definição da entidade persistente.
- schemas.py: contratos e validação dos dados.
- routes.py: implementação das operações da API.

## Instalação e execução

É necessário possuir Python 3.12 e pip instalados.

Acesse o diretório do projeto pelo terminal.

Crie um ambiente virtual:

    python -m venv .venv

Ative o ambiente virtual no Windows (CMD):

    .venv\Scripts\activate.bat

No Linux ou macOS:

    source .venv/bin/activate

Instale as dependências:

    pip install -r requirements.txt

Execute a aplicação:

    python app.py

A API estará disponível em:

http://127.0.0.1:5000

O banco de dados SQLite será criado automaticamente na
primeira execução, sem necessidade de configuração adicional.

## Documentação Swagger

A documentação interativa da API está disponível em:

http://127.0.0.1:5000/openapi/swagger

Por meio do Swagger é possível consultar os contratos,
os códigos de resposta HTTP e executar as operações da API.

## Endpoints

| Método | Rota | Descrição |
| --- | --- | --- |
| POST | /concurso | Cadastrar concurso |
| GET | /concursos | Listar e filtrar concursos |
| GET | /concurso/{id} | Consultar concurso |
| PUT | /concurso/{id} | Atualizar concurso |
| DELETE | /concurso/{id} | Excluir concurso |
| GET | /resumo | Consultar indicadores |

## Banco de dados

O projeto utiliza SQLite para persistência dos dados.

A entidade Concurso armazena informações sobre órgão, cargo,
remuneração, lotação, vagas, status, datas de inscrição,
data da prova e link do edital.


## Front-end

A interface da aplicação está disponível no repositório:

[Radar de Concursos — Front-end](https://github.com/guidutras/radar-concursos-front)


## Observações

O cadastro das oportunidades é realizado manualmente.
A aplicação não realiza consultas automáticas a sites
de concursos públicos.

Os registros utilizados na demonstração são fictícios.

## Autor

Guilherme Dutra Silva

PUC-Rio — Pós-graduação em Engenharia de Software