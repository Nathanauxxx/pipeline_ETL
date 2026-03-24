import pandas as pd
from pathlib import Path
import json

import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

path_name = Path(__file__).parent.parent / 'data/' / 'api_data.json'
columns_names_to_drop = ['weather','weather_icon','sys.type']
columns_names_to_rename = {
    "base": "base",
    "visibility": "visibility",
    "dt": "datetime",
    "timezone": "timezone",
    "id": "city_id",
    "name": "city_name",
    "cod": "code",
    "coord.lon": "longitude",
    "coord.lat": "latitude",
    "main.temp": "temperature",
    "main.feels_like": "feels_like",
    "main.temp_min": "temp_min",
    "main.temp_max": "temp_max",
    "main.pressure": "pressure",
    "main.humidity": "humidity",
    "main.sea_level": "sea_level",
    "main.grnd_level": "grnd_level",
    "wind.speed": "wind_speed",
    "wind.deg": "wind_deg",
    "wind.gust": "wind_gust",
    "clouds.all": "clouds",
    "sys.type": "sys_type",
    "sys.id": "sys_id",
    "sys.country": "country",
    "sys.sunrise": "sunrise",
    "sys.sunset": "sunset",

}
columns_to_normalize_datetime=['datetime','sunrise','sunset']

def create_dataframe(path_name:str)->pd.DataFrame:
    # Carrega o JSON do caminho informado e converte para DataFrame.


    logging.info("->criando dataframe a partir do arquivo json")

    path = path_name

    if not path.exists():
        raise FileNotFoundError(f"arquivo nao encontrado:{path}")
    
    with open(path) as f:
        data= json.load(f)

    df = pd.json_normalize(data)
    logging.info(f"\n Dataframe criado {len(df)} linhas (s)")
    return df

def normalize_weather_columns(df:pd.DataFrame)->pd.DataFrame:
    # Expande os dados de clima da coluna weather em colunas separadas.
    df_weather= pd.json_normalize(df['weather'].apply(lambda x: x[0]))

    df_weather = df_weather.rename(columns ={
        'id': 'weather_id',
        'main': 'weather_main',
        'description': 'weather_description',
        'icon': 'weather_icon'
    })

    df = pd.concat([df,df_weather], axis=1)
    logging.info(f"\n coluna 'weather' normalizada -{len(df.columns)} colunas")
    return df

def drop_columns(df: pd.DataFrame, columns_names:list[str]) -> pd.DataFrame:
    # Remove do DataFrame as colunas que nao serao utilizadas.
    logging.info(f"\n removendo colunas: {columns_names}")
    df = df.drop(columns = columns_names)
    return df

def rename_columns(df: pd.DataFrame, columns_names:dict[str,str]) -> pd.DataFrame:
    # Renomeia as colunas para nomes padronizados e mais claros.
    logging.info(f"\n renomeado{len(columns_names)}colunas...")
    df = df.rename(columns = columns_names)
    logging.info(f"colunas renomeadas)")
    return df

def normalize_datetime_columns(df: pd.DataFrame, columns_names:list[str])->pd.DataFrame:
    # Converte timestamps Unix para datetime com timezone de Sao Paulo.
    logging.info(f"\n convertendo colunas para datetime:{columns_names}")
    for name in columns_names:
        df[name] = pd.to_datetime(df[name], unit='s',utc=True).dt.tz_convert('America/Sao_Paulo')

    logging.info("colunas convertidas para datetime\n")

    return df

def data_transformations():
    # Executa o pipeline completo de transformacao dos dados.
    print("\n iniciando trnsformação")

    df = create_dataframe(path_name)
    df = normalize_weather_columns(df)
    df = drop_columns(df,columns_names_to_drop)
    df = rename_columns(df,columns_names_to_rename)
    df = normalize_datetime_columns(df,columns_to_normalize_datetime)
    logging.info("transformação concluida\n")
    return df

