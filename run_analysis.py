#!/usr/bin/env python
import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

# Load environment variables
from dotenv import load_dotenv
load_dotenv('config/.env')

import pandas as pd
import json
from src.extract_data import extract_weather_data

# Set pandas display options
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', None)
pd.set_option('display.max_colwidth', None)
pd.set_option('display.width', None)

print("=" * 80)
print("ANÁLISE DE DADOS CLIMÁTICOS")
print("=" * 80)

# Extract data from API
api_url = "https://api.openweathermap.org/data/2.5/weather?q=Sao+Paulo&units=metric&appid={}"
api_key = os.getenv('API_KEY')

if not api_key:
    print("[ERROR] API_KEY não encontrada em config/.env")
    sys.exit(1)

print("[INFO] Buscando dados da API...")
url = api_url.format(api_key)
data = extract_weather_data(url)

if not data:
    print("[ERROR] Nenhum dado foi retornado pela API")
    sys.exit(1)

# Load and display data
print("[INFO] Carregando dados em DataFrame...")
df = pd.json_normalize(data)

print("[SUCCESS] Dados carregados com sucesso!")
print(f"[INFO] Dimensões do DataFrame: {df.shape}")
print("\n[INFO] Colunas do DataFrame:")
print(df.columns.tolist())

print("\n[INFO] Primeiras linhas dos dados:")
print(df.head())

print("\n[INFO] Informações sobre o clima:")
print(f"  - Temperatura: {df['main.temp'].values[0]:.1f}°C")
print(f"  - Sensação térmica: {df['main.feels_like'].values[0]:.1f}°C")
print(f"  - Umidade: {df['main.humidity'].values[0]:.0f}%")
print(f"  - Pressão: {df['main.pressure'].values[0]:.0f} hPa")
print(f"  - Velocidade do vento: {df['wind.speed'].values[0]:.2f} m/s")
print(f"  - Descrição: {df['weather'].values[0][0]['description']}")

print("\n" + "=" * 80)
print("[SUCCESS] Análise concluída com sucesso!")
print("=" * 80)
