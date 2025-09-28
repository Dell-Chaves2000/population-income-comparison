import requests
import pandas as pd

def fetch_population_data():
    """Busca dados populacionais da API do Banco Mundial"""
    url = "https://api.worldbank.org/v2/country/all/indicator/SP.POP.TOTL?format=json&per_page=20000"
    response = requests.get(url)
    data = response.json()
    
    # Processa os dados para um formato mais limpo
    records = []
    for item in data[1]:
        if item['value']:
            records.append({
                'country': item['country']['value'],
                'country_code': item['countryiso3code'],
                'year': int(item['date']),
                'population': int(item['value'])
            })
    
    return pd.DataFrame(records)

def fetch_gdp_data():
    """Busca dados de PIB per capita (PPP) da API do Banco Mundial"""
    url = "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.PP.CD?format=json&per_page=20000"
    response = requests.get(url)
    data = response.json()
    
    # Processa os dados para um formato mais limpo
    records = []
    for item in data[1]:
        if item['value']:
            records.append({
                'country': item['country']['value'],
                'country_code': item['countryiso3code'],
                'year': int(item['date']),
                'gdp_per_capita': float(item['value'])
            })
    
    return pd.DataFrame(records)