Com certeza\! Abaixo, apresento uma proposta de arquivo README.md para o seu projeto, elaborado com base nos arquivos que você forneceu.

-----

# Projeto ColabSomGeo - Mapa de Poluição Sonora em Manaus

Este projeto tem como objetivo a criação de um mapa de calor interativo que visualiza a poluição sonora na cidade de Manaus, com base em dados coletados e classificados por tipo de som. A aplicação é composta por um backend em FastAPI que serve os dados a partir de um banco de dados MongoDB e um frontend em HTML, CSS e JavaScript que utiliza a biblioteca Leaflet para a exibição do mapa.

## Funcionalidades

  * **Visualização Geográfica:** Apresenta um mapa de Manaus com a intensidade da poluição sonora representada por um mapa de calor (heatmap).
  * **Filtragem por Categoria:** Permite ao usuário filtrar os dados de áudio exibidos no mapa por diferentes categorias de som, como "Latido de cachorro", "Sirene", "Música de rua", entre outros.
  * **API de Dados:** Um backend robusto fornece os dados geoespaciais e de áudio para o frontend.
  * **Interatividade:** O mapa é dinâmico e atualiza a visualização conforme a categoria de som selecionada.

## Tecnologias Utilizadas

### Backend

  * **Python 3:** Linguagem de programação principal.
  * **FastAPI:** Framework web para a construção da API.
  * **MongoDB:** Banco de dados NoSQL para o armazenamento dos dados de áudio.
  * **Pymongo:** Driver oficial do MongoDB para Python.
  * **Uvicorn:** Servidor ASGI para rodar a aplicação FastAPI.

### Frontend

  * **HTML5:** Estrutura da página web.
  * **CSS3:** Estilização da interface.
  * **JavaScript:** Interatividade e comunicação com a API.
  * **Leaflet:** Biblioteca de mapas interativos de código aberto.
  * **Leaflet.heat:** Plugin para a criação de mapas de calor.

## Estrutura do Projeto

O projeto é dividido em duas partes principais:

1.  **Backend (`main.py`):** Uma aplicação FastAPI que se conecta a uma instância do MongoDB. Ela expõe um endpoint `/api/audios` que retorna uma lista de registros de áudio em formato JSON. O endpoint aceita um parâmetro de consulta opcional `categoria` para filtrar os resultados.

2.  **Frontend (`index.html`):** Uma página web que contém o mapa. Ela realiza requisições à API do backend para buscar os dados e os utiliza para renderizar o mapa de calor com o Leaflet. A interface permite que o usuário selecione uma categoria de som e atualize o mapa dinamicamente.

## Pré-requisitos

Antes de iniciar, certifique-se de que você tem os seguintes softwares instalados em sua máquina:

  * Python 3.8 ou superior
  * Pip (gerenciador de pacotes do Python)
  * MongoDB

## Instalação e Execução

1.  **Clone o repositório:**

    ```bash
    git clone <URL_DO_SEU_REPOSITORIO>
    cd <NOME_DO_DIRETORIO>
    ```

2.  **Crie e ative um ambiente virtual (recomendado):**

    ```bash
    python -m venv venv
    source venv/bin/activate  # No Windows, use `venv\Scripts\activate`
    ```

3.  **Instale as dependências do Python:**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure a conexão com o MongoDB:**
    No arquivo `main.py`, altere a string de conexão do MongoDB para apontar para a sua instância do banco de dados:

    ```python
    # Altere de
    client = MongoClient("mongodb://localhost:27017/")
    # Para a URI do seu banco, se necessário, como o exemplo comentado:
    # client = MongoClient("mongodb+srv://<user>:<password>@<cluster-info>")
    ```

5.  **Inicie o servidor do backend:**

    ```bash
    uvicorn main:app --reload
    ```

    O servidor estará em execução em `http://127.0.0.1:8000`.

6.  **Abra o frontend:**
    Abra o arquivo `index.html` diretamente em seu navegador de preferência. A página irá carregar o mapa e buscar os dados do backend.

    **Observação:** O frontend espera que o backend esteja rodando em `http://localhost:8000`. Caso você altere a porta ou o endereço do backend, será necessário atualizar a URL no arquivo `index.html` na função `carregarDados`.

## API Endpoint

### `GET /api/audios`

Retorna uma lista de dados de áudio.

  * **Parâmetros de Query:**

      * `categoria` (opcional): Filtra os resultados pela categoria de som especificada. As categorias disponíveis podem ser vistas no seletor do arquivo `index.html`.

  * **Resposta (Sucesso - 200 OK):**
    Um array de objetos JSON, onde cada objeto representa um registro de áudio:

    ```json
    [
      {
        "latitude": -3.119,
        "longitude": -60.021,
        "categoria": "street_music",
        "max_dBA": 75.5,
        "data": "2025-08-10T23:33:06.000Z"
      }
    ]
    ```

## Autores

   * [Sergio Augusto Coelho Bezerra](sergio.bezerra@ifam.edu.br) - Professor Orientador
   * [Fani Tamires de Souza Batista](https://github.com/fanitsouza) - Aluno Desenvolvedor 
   * [Sannyer Cadoso Carvalho Nery](https://github.com/Sannyer3232) - Aluno Desenvolvedor
    

-----