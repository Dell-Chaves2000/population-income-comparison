# 🌍 Projeto ETL - World Economy Data

Este projeto realiza um processo **ETL (Extract, Transform, Load)** para coletar dados do **Banco Mundial** sobre **população** e **PIB per capita (PPP)** de todos os países, processá-los e armazená-los em um banco de dados **MongoDB**.

---

## 📌 Funcionalidades

- **Extração (E):** Coleta dados de duas APIs do Banco Mundial:
  - População total por país e ano.
  - PIB per capita (PPP) por país e ano.
- **Transformação (T):** Combina e processa os dados para calcular estatísticas médias por país.
- **Carregamento (L):** Armazena os dados processados em uma coleção no MongoDB.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- **Pandas** → Manipulação e limpeza de dados.
- **Requests** → Conexão com as APIs.
- **Pymongo** → Conexão com o MongoDB.
- **Dotenv** → Gerenciamento de variáveis de ambiente.
- **MongoDB** → Banco de dados NoSQL para armazenar os resultados.

---

## 📂 Estrutura do Projeto

````bash
etl/
│── utils/
│   ├── api_connectors.py   # Scripts de conexão com as APIs do Banco Mundial
│   ├── data_processor.py   # Processamento e gravação dos dados no MongoDB
│── main.py                 # Script principal que executa o ETL
│── .env                    # Variáveis de ambiente (MONGO_URI)

---

## ⚙️ Instalação e Uso

### 1. 📥 Clonar o repositório

```bash
git clone https://github.com/seuusuario/seu-repositorio.git
cd seu-repositorio/etl

### 2. 📦 Criar e ativar um ambiente virtual

python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

###3. 📚 Instalar as dependências

pip install -r requirements.txt

#Se ainda não tiver o requirements.txt, crie com:

requests
pandas
pymongo
python-dotenv

###4. 🗄️ Configurar variáveis de ambiente

#Crie um arquivo .env na raiz do projeto e adicione:

MONGO_URI=mongodb://localhost:27017/

#Se estiver usando o MongoDB Atlas, cole sua URI completa no lugar.

###5. ▶️ Executar o ETL

# No terminal navegar até a pasta etl e executar o comando:

python main.py

#Se tudo ocorrer bem, você verá:

Iniciando processo ETL...
Extraindo dados de população...
Extraindo dados de PIB per capita...
Processando dados...
Salvando dados no MongoDB...
Processo ETL concluído com sucesso!

###🗃️ Estrutura dos Dados no Banco

###Os dados são armazenados na base world_economy, coleção country_stats, com os seguintes campos:

|----------------------------------------------------------------------------------|
| Campo            | Tipo   | Descrição                                            |
|------------------|--------|------------------------------------------------------|
| `country`        | string | Nome do país (ex: "Brazil")                          |
| `country_code`   | string | Código ISO3 do país (ex: "BRA")                      |
| `population`     | float  | Média da população ao longo dos anos disponíveis     |
| `gdp_per_capita` | float  | Média do PIB per capita (em dólares PPP)             |
| `total_gdp`      | float  | PIB total médio do país (população × PIB per capita) |
|----------------------------------------------------------------------------------|

###📊 Exemplo de Documento no MongoDB

{
  "country": "Brazil",
  "country_code": "BRA",
  "population": 190732694.4,
  "gdp_per_capita": 15233.52,
  "total_gdp": 2.908358e+12
}

###🚀 Próximos Passos

#Criar API Flask para consulta dos dados no MongoDB.

#Adicionar gráficos interativos para comparação entre países.

#Implementar agendamento automático do ETL.

###👨‍💻 Autor

#Projeto desenvolvido como prática de ETL com Python + MongoDB.
````

"# population-income-comparison"
"# population-income-comparison"
