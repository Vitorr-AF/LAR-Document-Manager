import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QMessageBox, QLineEdit
from PySide6.QtCore import QDate, QTimer
from PySide6.QtGui import QPixmap
from ui.aluguel1 import Ui_MainWindow
from ui.aluguel2 import Ui_Form as Ui_Aluguel2
from ui.aluguel3 import Ui_Form as Ui_Aluguel3
from ui.confirmar import Ui_Form as Ui_Confirmar
import json
from datetime import datetime, timedelta
from num2words import num2words
from docxtpl import DocxTemplate
from docx2pdf import convert
import os


if not os.path.exists("dados.json"):
    template = {
        "locador": {
            "nome_completo_locador": "",
            "estado_civil_locador": "",
            "profissao_locador": "",
            "rg_locador": "",
            "cpf_locador": "",
            "endereco_completo_locador": "",
            "nome_representado": "",
            "chave_pix": "",
            "senha": ""
        }
        }
    
    with open("dados.json", "w") as f:
        json.dump(template, f, indent=4)

def adicionar_info(info):
    with open("dados.json", "r", encoding='utf-8') as f:
        dados = json.load(f)
    dados["geral"] = info
    with open("dados.json", "w") as f:
        json.dump(dados, f, indent=4)


def formatar_cpf(cpf: str) -> str:
    cpf = ''.join(filter(str.isdigit, cpf))
    if len(cpf) == 11:
        return f"{cpf[:3]}.{cpf[3:6]}.{cpf[6:9]}-{cpf[9:]}"
    return cpf  


def formatar_rg(rg: str) -> str:
    rg = ''.join(filter(str.isdigit, rg))
    if len(rg) == 9:
        return f"{rg[:2]}.{rg[2:5]}.{rg[5:8]}-{rg[8]}"
    return rg 


class Aluguel2(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Aluguel2()
        self.ui.setupUi(self)

        # Define a data atual como padrão
        hoje = QDate.currentDate()
        self.ui.dateInicio.setDate(hoje)
        self.ui.dateTermino.setDate(hoje)

        self.ui.btnVoltar.clicked.connect(self.voltar)
        self.ui.btnGerarDocumento.clicked.connect(self.gerar_documento)

    def voltar(self):
        self.main = MainWindow()
        self.main.show()
        self.close()
    

    def campos_preenchidos(self):
        campos = [
            self.ui.txtNome.text(),
            self.ui.txtCPF.text(),
            self.ui.txtRG.text(),
            self.ui.txtEnd.text(),
            self.ui.txtTel.text(),
            self.ui.txtContatoTel.text(),
            self.ui.txtContato.text(),
            self.ui.txtModelo.text(),
            self.ui.txtCor.text(),
            self.ui.txtPlaca.text(),
            self.ui.txtChassi.text(),
            self.ui.txtRenavam.text(),
            # se quiser incluir datas ou valores, pode converter para string
            self.ui.dateInicio.date().toString(),
            self.ui.dateTermino.date().toString(),
            str(self.ui.spnAluguel.value())
        ]

        # Retorna True se nenhum campo estiver vazio ou apenas com espaços
        return all(c.strip() != "" for c in campos)


    def gerar_documento(self):

        if not self.campos_preenchidos():
            QMessageBox.warning(self, "Campos incompletos", "Por favor, preencha todos os campos antes de gerar o documento.")
            return

        # Calculo de valores não preenchiveis: próxima segunda e numero por extenso
        data_inicio = self.ui.dateInicio.date().toPython()
        dias_ate_segunda = (7 - data_inicio.weekday() + 0) % 7
        dias_ate_segunda = dias_ate_segunda if dias_ate_segunda != 0 else 7
        proxima_segunda = data_inicio + timedelta(days=dias_ate_segunda)

        numero = self.ui.spnAluguel.value()
        valor_extenso = num2words(numero, lang='pt_BR')
        valor_extenso = f'{valor_extenso.upper()} REAIS'

        hoje = datetime.now()
        meses = {
            1: "JANEIRO", 2: "FEVEREIRO", 3: "MARÇO", 4: "ABRIL",
            5: "MAIO", 6: "JUNHO", 7: "JULHO", 8: "AGOSTO",
            9: "SETEMBRO", 10: "OUTUBRO", 11: "NOVEMBRO", 12: "DEZEMBRO"
        }
        data_extenso = f"{data_inicio.day} de {meses[data_inicio.month]} de {data_inicio.year}"

        # Dados do locador:
        with open("dados.json", "r", encoding='utf-8') as f:
            dados_locador = json.load(f)["locador"]


        # Inserção das variáveis na biblioteca
        contrato_dados = {
            # Locatário
            "nome_completo_locatario": self.ui.txtNome.text(),
            "cpf_locatario": formatar_cpf(self.ui.txtCPF.text()),
            "rg_locatario": formatar_rg(self.ui.txtRG.text()),
            "endereco_completo_locatario": self.ui.txtEnd.text(),
            "telefone_locatario": self.ui.txtTel.text(),
            "contato_locatario": self.ui.txtContatoTel.text(),
            "grau_parentesco_contato": self.ui.txtContato.text(),

            # Locador e chave PIX
            "nome_completo_locador": dados_locador["nome_completo_locador"],
            "estado_civil_locador": dados_locador["estado_civil_locador"],
            "rg_locador": dados_locador["rg_locador"],
            "cpf_locador": dados_locador["cpf_locador"],
            "endereco_completo_locador": dados_locador["endereco_completo_locador"],
            "nome_representado": dados_locador["nome_representado"],
            "chave_pix": dados_locador["chave_pix"],

            # Dados do carro
            "marca_modelo": self.ui.txtModelo.text(),
            "cor": self.ui.txtCor.text(),
            "placa": self.ui.txtPlaca.text(),
            "chassi": self.ui.txtChassi.text(),
            "renavam": self.ui.txtRenavam.text(),

            # Datas
            "data_inicio": self.ui.dateInicio.date().toString("dd/MM/yyyy"),
            "data_termino": self.ui.dateTermino.date().toString("dd/MM/yyyy"),
            "proxima_segunda": proxima_segunda.strftime("%d/%m/%Y"),

            # Aluguel
            "valor_aluguel": f"{self.ui.spnAluguel.value():,.2f}".replace(".", ","),
            "valor_extenso": valor_extenso,
            "data_extenso": data_extenso
        }
        print("Documento sendo gerado")
        arquivo = "MODELO CONTRATO LOCAÇÃO.docx"
        doc = DocxTemplate(arquivo)

        doc.render(contrato_dados)
        doc.save("saida.docx")

        convert("saida.docx", "contrato.pdf")
        os.remove("saida.docx")


class Aluguel3(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Aluguel3()
        self.ui.setupUi(self)
        self.ui.btnVoltarLocador.clicked.connect(self.voltar)
        self.ui.pushButton.clicked.connect(self.salvar)

        self.ui.txtSenhaNova.setEchoMode(QLineEdit.EchoMode.Password)
        self.carregar_dados_locador()


    def carregar_dados_locador(self):
        with open("dados.json", "r", encoding="utf-8") as f:
            dados = json.load(f)["locador"]

        self.ui.txtNomeLocador.setText(dados.get("nome_completo_locador", ""))
        self.ui.txtEstadoLocador.setText(dados.get("estado_civil_locador", ""))
        self.ui.txtRGLocador.setText(dados.get("rg_locador", ""))
        self.ui.txtCPFLocador.setText(dados.get("cpf_locador", ""))
        self.ui.txtEndLocador.setText(dados.get("endereco_completo_locador", ""))
        self.ui.txtRepresentadoLocador.setText(dados.get("nome_representado", ""))
        self.ui.txtPixLocador.setText(dados.get("chave_pix", ""))

    def voltar(self):
        self.main = MainWindow()
        self.main.show()
        self.close()
    
    def salvar(self):
        senhaNova = self.ui.txtSenhaNova.text()
        dados_locador = {
            "nome_completo_locador": self.ui.txtNomeLocador.text(),
            "estado_civil_locador": self.ui.txtEstadoLocador.text(),
            "rg_locador": formatar_rg(self.ui.txtRGLocador.text()),
            "cpf_locador": formatar_cpf(self.ui.txtCPFLocador.text()),
            "endereco_completo_locador": self.ui.txtEndLocador.text(),
            "nome_representado": self.ui.txtRepresentadoLocador.text(),
            "chave_pix": self.ui.txtPixLocador.text(),
        }
        if senhaNova.strip() != "":
            senha = self.ui.txtSenhaNova.text()
        else:
            with open("dados.json", 'r', encoding='utf-8') as f:
                senha = json.load(f)["locador"]["senha"]

        self.senha_widget = Confirmar(callback=lambda: self.mudarSenha(dados_locador, senha))
        self.senha_widget.show()

    def mudarSenha(self, dic, nova_senha):
        with open("dados.json", 'r', encoding='utf-8') as f:
            dados = json.load(f)

        dados["locador"].update(dic)  # atualiza os campos do locador
        dados["locador"]["senha"] = nova_senha

        with open("dados.json", 'w', encoding='utf-8') as f:
            json.dump(dados, f, indent=4)








class Confirmar(QWidget):
    def __init__(self, callback):
        super().__init__()
        self.ui = Ui_Confirmar()
        self.ui.setupUi(self)
        self.callback = callback

        self.ui.txtSenhaConfirma.setEchoMode(self.ui.txtSenhaConfirma.EchoMode.Password)
        self.ui.btnConfirma.clicked.connect(self.verificar_senha)
        QTimer.singleShot(0, self.check_senha)

    def check_senha(self):
        with open("dados.json", "r", encoding='utf-8') as f:
            senha_atual = json.load(f)["locador"]["senha"]

        if not senha_atual.strip():
            self.callback()
            self.close()

    def verificar_senha(self):
        with open("dados.json", "r", encoding='utf-8') as f:
            senha_atual = json.load(f)["locador"]["senha"]
        


        if self.ui.txtSenhaConfirma.text() == senha_atual:
            self.callback()
            self.close()



class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)


        self.ui.btnCadastrarCliente.clicked.connect(self.abrir_aluguel2)
        self.ui.btnCadastrarUsuario.clicked.connect(self.abrir_aluguel3)
        caminho_imagem = r"images/logo.png"
        self.ui.label.setPixmap(QPixmap(caminho_imagem))

    def abrir_aluguel2(self):
        self.w2 = Aluguel2()
        self.w2.show()
        self.close()

    def abrir_aluguel3(self):
        self.w3 = Aluguel3()
        self.senha_widget = Confirmar(
        callback=lambda: (self.w3.show(), self.close())
        )
        self.senha_widget.show()



if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = MainWindow()
    janela.show()
    sys.exit(app.exec())
