def imprimir_msg(placa, veiculo_, data, hora, valor):
    """Formata a mensagem que será exibida na interface"""
    return (
        f"Placa: {placa} - Veículo: {veiculo_}\n"
        f"Data: {data} - Hora: {hora}\n"
        f"Valor: R${valor:.2f}"
    )