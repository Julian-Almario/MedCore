import flet
from calculadorasmedicamentos.meds import *

calculadorasmed = [
        {
            "titulo": "Liquidos pediatria",
            "tags": ["liquidos", "pediatria", "electrolitos"],
            "componente": liquidos_pediatria()
        },
        {
            "titulo": "Liquidos en adultos",
            "tags": ["liquidos", "adutlos", "electrolitos"],
            "componente": liquidos_adultos()
        }
    ]