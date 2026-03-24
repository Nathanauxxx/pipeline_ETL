from sqlalchemy import create_engine
from urllib.parse import quote_plus 
import os 
from pathlib import Path
from dotenv import load_dotenv

import logging 
logging.basicConfig(level=logging.INFO,format='%(asctime)s - %(levelname)s - %(message)s')

env_path = Path(__file__).resolve().parent.parent / 'config' / '.env'
load_dotenv(env_path)

user = os.getenv('user')

password= os.getenv('password')
database = os.getenv('database')
host = os.getenv('host', 'localhost')
port = os.getenv('port', '5432')

def get_engine():
    # Cria e retorna uma conexão SQLAlchemy com o banco PostgreSQL.
    return create_engine(
        f"postgresql+psycopg2://{user}:{quote_plus(password)}@{host}:{port}/{database}"
    )

def load_weather_data(table_name:str,df):
    # Salva os dados do DataFrame na tabela informada, adicionando novos registros.
    engine = get_engine()
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists='append',
        index=False
    )
    logging.info("dados carregados com sucesso")























