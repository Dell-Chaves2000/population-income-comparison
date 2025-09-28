from pymongo import MongoClient
import pandas as pd

def process_data(population_df, gdp_df):
    """
    Combina dados populacionais e de PIB para calcular a renda média por país
    """
    # Mescla os DataFrames
    merged_df = pd.merge(
        population_df, 
        gdp_df, 
        on=['country', 'country_code', 'year'], 
        how='inner'
    )
    
    # Calcula o PIB total (população * PIB per capita)
    merged_df['total_gdp'] = merged_df['population'] * merged_df['gdp_per_capita']
    
    # Agrupa por país para obter médias
    country_stats = merged_df.groupby(['country', 'country_code']).agg({
        'population': 'mean',
        'gdp_per_capita': 'mean',
        'total_gdp': 'mean'
    }).reset_index()
    
    # Converte para dicionário para o MongoDB
    return country_stats.to_dict('records')

def save_to_mongodb(data, mongo_uri, db_name, collection_name):
    """Salva os dados processados no MongoDB"""
    client = MongoClient(mongo_uri)
    db = client[db_name]
    collection = db[collection_name]
    
    # Limpa a coleção existente e insere novos dados
    collection.delete_many({})
    collection.insert_many(data)
    
    client.close()