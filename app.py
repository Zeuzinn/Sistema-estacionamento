import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from utils.arquivo_csv import carregar_csv, salvar_csv
from utils.data_hora import data_hora
from utils.mensagens import imprimir_msg


ARQUIVO_PLACAS = 'data/placas.csv'

class Aplicativo:
    def __init__(self, master=None):
        self.master = master        # Janela principal
        self.master.title('Estacionamento')
        self.master.geometry('370x300')

        # Fonte
        self.fonte_padrao = ('Arial', 10)

        # Variáveis de entrada
        self.veiculo = ttk.StringVar(value="MOTO")

        self.criar_widgets()
    
    def criar_widgets(self):
        # Entrada de placa
        ttk.Label(self.master, text="Digite a placa:", bootstyle="info", font=self.fonte_padrao).grid(row=0, column=0, padx=10, pady=10, sticky="e")
        self.obter_placa = ttk.Entry(self.master, width=25, bootstyle="info")
        self.obter_placa.grid(row=0, column=1, padx=10, pady=10)

        # Opções de veículo
        ttk.Label(self.master, text="Veículo:", bootstyle="info", font=self.fonte_padrao).grid(row=1, column=0, padx=10, pady=5, sticky="e")
        ttk.Radiobutton(self.master, text="MOTO", variable=self.veiculo, value="MOTO", bootstyle="success").grid(row=1, column=1, sticky="w")
        ttk.Radiobutton(self.master, text="CARRO", variable=self.veiculo, value="CARRO", bootstyle="primary").grid(row=2, column=1, sticky="w")

        # Botão de imprimir
        ttk.Button(self.master, text="Imprimir", command=self.coletar_placa, bootstyle="success").grid(row=4, column=0, columnspan=2, pady=20)

        # Label para mostrar os dados
        self.imprimir = ttk.Label(self.master, text="", justify="left", font=("Helvetica", 10), bootstyle="success")
        self.imprimir.grid(row=5, column=0, columnspan=2, pady=10)

    def coletar_placa(self):
        placa = self.obter_placa.get().upper()

        if not placa or len(placa) != 7:
            self.imprimir.config(text="Placa inválida. Digite no formato: ABC1234.", bootstyle="warning")
            return

        veiculo_ = self.veiculo.get()
        valor = 8 if veiculo_ == "CARRO" else 4 if veiculo_ == "MOTO" else None

        if valor is None:
            self.imprimir.config(text="Tipo de veículo inválido.", bootstyle="warning")
            return

        data, hora = data_hora()

        # Gera a mensagem de exibição
        msg = imprimir_msg(placa, veiculo_, data, hora, valor)
        self.imprimir.config(text=msg, bootstyle="success")
        
        # Converte para CSV e salva
        registro = self.converter_csv(placa, veiculo_, data, hora, valor)
        registros = carregar_csv(ARQUIVO_PLACAS)
        
        registros.append(registro) 
        salvar_csv(registros, ARQUIVO_PLACAS)

        self.obter_placa.delete(0, 'end')
        self.veiculo.set("MOTO")

    def converter_csv(self, placa, veiculo_, data, hora, valor):
        # Converte os dados para formato de dicionário
        return {
            "placa": placa,
            "veiculo": veiculo_,
            "data": data,
            "hora": hora,
            "valor": valor
        }


# Criando a janela principal com o tema 'superhero'
root = ttk.Window(themename="darkly")
app = Aplicativo(root)
root.mainloop()
