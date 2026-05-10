import flet
from calculadorasmedicamentos.meds import *

calculadorasmed = [
        {
            "titulo": "Indice de masa corporal",
            "tags": ["imc", "peso", "altura", "nutrición", "bmi"],
            "componente": imc()
        }
    ]