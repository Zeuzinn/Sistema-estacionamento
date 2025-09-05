from datetime import datetime


def data_hora():
    """Retorna a data e hora atual"""
    agora = datetime.now()
    return agora.strftime('%d/%m/%Y'), agora.strftime('%H:%M:%S')


