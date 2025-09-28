import os
from dotenv import load_dotenv
from utils.api_connectors import fetch_population_data, fetch_gdp_data
from utils.data_processor import process_data, save_to_mongodb

def main():
    # Carrega variáveis de ambiente
    load_dotenv()
    
    # Configurações do MongoDB
    mongo_uri = os.getenv("MONGO_URI")
    db_name = "world_economy"
    collection_name = "country_stats"
    
    try:
        print("Iniciando processo ETL...")
        
        # Extração: Obter dados das APIs
        print("Extraindo dados de população...")
        population_data = fetch_population_data()
        
        print("Extraindo dados de PIB per capita...")
        gdp_data = fetch_gdp_data()
        
        # Transformação: Processar e combinar os dados
        print("Processando dados...")
        processed_data = process_data(population_data, gdp_data)
        
        # Carregamento: Salvar no MongoDB
        print("Salvando dados no MongoDB...")
        save_to_mongodb(processed_data, mongo_uri, db_name, collection_name)
        
        print("Processo ETL concluído com sucesso!")
    except Exception as e:
        print(f"Erro durante o processo ETL: {str(e)}")

if __name__ == "__main__":
    main()