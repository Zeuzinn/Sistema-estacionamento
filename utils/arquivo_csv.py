import os
import csv


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
ARQUIVO_CSV = os.path.join(DATA_DIR, 'placas.csv')


def salvar_csv(linhas, arquivo_csv=ARQUIVO_CSV):
    """Salva as informações no arquivo CSV"""
    os.makedirs(DATA_DIR, exist_ok=True)  # Garante que a pasta 'data' exista

    # Verificar se o arquivo existe e escrever o cabeçalho apenas na primeira vez
    escrever_cabecalho = not os.path.isfile(arquivo_csv)

    with open(arquivo_csv, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["placa", "veiculo", "data", "hora", "valor"])

        if escrever_cabecalho:
            writer.writeheader()

        writer.writerows(linhas)


def carregar_csv(arquivo_csv=ARQUIVO_CSV):
    """Carrega os registros do arquivo CSV"""
    if not os.path.exists(arquivo_csv):
        return []
    with open(arquivo_csv, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)
