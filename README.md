# Sistema de Estacionamento Nell's

O Sistema de Estacionamento Nell's foi desenvolvido para gerenciar a entrada e saída de veículos em um estacionamento. A aplicação permite o registro das placas, tipos de veículos e valores cobrados, além de fornecer uma interface simples e intuitiva para o usuário. Os registros são salvos em um arquivo CSV para facilitar consultas e análises.

![INTERFACE](image.png)

## Funcionalidades

- **Registro de placas**: Permite que o usuário insira a placa do veículo.
- **Escolha de tipo de veículo**: O sistema permite escolher entre "Carro" e "Moto", com valores diferentes de cobrança para cada tipo de veículo.
- **Exibição de informações**: Após a inserção da placa e seleção do tipo de veículo, o sistema exibe uma mensagem com os dados registrados, incluindo o valor cobrado, a data e hora de registro.
- **Armazenamento de dados em CSV**: Todos os registros de veículos são salvos em um arquivo CSV, facilitando a consulta e análise posterior.

## Como funciona

### Tela Principal

- **Entrada de placa**: O usuário digita a placa do veículo (deve ter 7 caracteres).
- **Seleção de tipo de veículo**: O usuário escolhe entre "MOTO" e "CARRO".
- **Botão "Imprimir"**: Após preencher as informações, o usuário clica no botão "Imprimir" para gerar a mensagem com os dados do veículo.
- **Exibição da mensagem**: O sistema exibe os dados do veículo, incluindo a placa, tipo, data, hora e valor cobrado.

### Dados salvos

Os dados de cada veículo registrado são salvos no arquivo `data/placas.csv`. O arquivo contém as seguintes colunas:
- **Placa**: A placa do veículo.
- **Veículo**: O tipo do veículo (Carro ou Moto).
- **Data**: A data de entrada do veículo.
- **Hora**: A hora de entrada do veículo.
- **Valor**: O valor cobrado pelo estacionamento.

## Requisitos

- **Python 3.x**
- **Bibliotecas**:
  - `ttkbootstrap` - Usada para estilização da interface gráfica.
  - `datetime` - Para capturar data e hora.
  - `csv` - Para salvar e carregar os registros no formato CSV.

### Instalação

1. Clone o repositório:
```bash
   git clone https://github.com/Zeuzinn/Sistema-estacionamento.git
```
2. Instale as dependências:
```bash
pip install ttkbootstrap
```
3. Execute o arquivo main.py:
```bash
python main.py
```

## Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para mais detalhes.
