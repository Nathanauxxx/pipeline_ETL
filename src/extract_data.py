import requests
import json
from pathlib import Path
import logging

# Configura o formato e o nível das mensagens exibidas no terminal.
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)




def extract_weather_data(url: str) -> list:
    # Envia uma requisição GET para a URL informada.
    response = requests.get(url)

    # Converte a resposta da API para o formato JSON.
    data = response.json()

    if response.status_code != 200:
        # Registra erro caso a API retorne um status diferente de sucesso.
        logging.error("erro na requisição")
        return []

    if not data:
        # Registra aviso se a resposta vier vazia.
        logging.warning("nenhum dado retornado")
        return []

    # Define o caminho do arquivo onde os dados serão salvos.
    output_path = 'data/api_data.json'

    # Obtém a pasta do arquivo para garantir que ela exista.
    output_dir = Path(output_path).parent

    # Cria a pasta automaticamente se ela ainda não existir.
    output_dir.mkdir(parents=True, exist_ok=True)

    # Abre o arquivo em modo de escrita e salva o JSON formatado.
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=4)

    # Informa no terminal que o arquivo foi salvo com sucesso.
    logging.info(f"arquivo salvo em {output_path}")

    # Retorna os dados obtidos da API.
    return data


