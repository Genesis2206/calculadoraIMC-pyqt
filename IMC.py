
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout

class IMCCalculadora(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
    
    def initUI(self):
        # Etiquetas para indicar qué ingresar a los espacios
        self.label_peso = QLabel("Ingrese su peso (kg):", self)
        self.label_altura = QLabel("Ingrese su altura (m):", self)
        
        # Campos de entrada de texto para peso y altura
        self.input_peso = QLineEdit(self)
        self.input_altura = QLineEdit(self)
        
        # Botón para ejecutar 
        self.btn_calcular = QPushButton("Calcular IMC", self)
        self.btn_calcular.clicked.connect(self.calcular_imc)
        
        # Labels para mostrar resultado y categoría
        self.label_resultado = QLabel("Resultado: ", self)
        self.label_categoria = QLabel("", self)
        
        # Usamos un layout vertical para ordenar los widgets
        layout = QVBoxLayout()
        layout.addWidget(self.label_peso)
        layout.addWidget(self.input_peso)
        layout.addWidget(self.label_altura)
        layout.addWidget(self.input_altura)
        layout.addWidget(self.btn_calcular)
        layout.addWidget(self.label_resultado)
        layout.addWidget(self.label_categoria)
        
        self.setLayout(layout)
        self.setWindowTitle("Calculadora IMC")
        self.resize(320, 220)
    
    def calcular_imc(self):
        """Lee peso y altura, calcula IMC y muestra la categoría."""
        try:
            peso = float(self.input_peso.text())
            altura = float(self.input_altura.text())
            if altura <= 0:
                raise ValueError("Altura inválida")
            imc = peso / (altura ** 2)
            self.label_resultado.setText(f"IMC: {imc:.2f}")
            
            # Determinar categoría según IMC
            if imc < 18.5:
                categoria = "Bajo peso"
            elif 18.5 <= imc < 25:
                categoria = "Normal"
            elif 25 <= imc < 30:
                categoria = "Sobrepeso"
            else:
                categoria = "Obesidad"
            
            self.label_categoria.setText(f"Categoría: {categoria}")
        except ValueError:
            self.label_resultado.setText("Por favor ingrese números válidos.")
            self.label_categoria.setText("")
        except Exception:
            self.label_resultado.setText("Error, revise los datos ingresados.")
            self.label_categoria.setText("")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = IMCCalculadora()
    ventana.show()
    sys.exit(app.exec_())