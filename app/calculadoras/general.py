import flet as ft
from  modules.colors import *

def imc():
    peso_field = ft.TextField(
        label="Peso (kg)",
        keyboard_type=ft.KeyboardType.NUMBER,
        width=200
    )

    talla_field = ft.TextField(
        label="Talla (m)",
        keyboard_type=ft.KeyboardType.NUMBER,
        width=200
    )

    resultado_imc = ft.Text("IMC: -")
    categoria_imc = ft.Text("Categoría: -")

    def calcular_imc(e):
        try:
            peso = float(peso_field.value)
            talla = float(talla_field.value)
            imc_valor = peso / (talla ** 2)
            resultado_imc.value = f"IMC: {imc_valor:.2f}"

            # Clasificación según valor
            if imc_valor < 18.5:
                categoria = "Bajo peso"
            elif 18.6 <= imc_valor <= 24.9:
                categoria = "Normal"
            elif 25.0 <= imc_valor <= 29.9:
                categoria = "Sobrepeso"
            else:
                categoria = "Obesidad"

            categoria_imc.value = f"Categoría: {categoria}"
        except (ValueError, ZeroDivisionError):
            resultado_imc.value = "IMC: Valor inválido"
            categoria_imc.value = "Categoría: -"
        resultado_imc.update()
        categoria_imc.update()

    peso_field.on_change = calcular_imc
    talla_field.on_change = calcular_imc

    panel_ref = ft.Ref[ft.ExpansionPanel]()
    panel_list_ref = ft.Ref[ft.ExpansionPanelList]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()
        if not is_expanded:
            peso_field.value = ""
            talla_field.value = ""
            resultado_imc.value = "IMC: -"
            categoria_imc.value = "Categoría: -"
            peso_field.update()
            talla_field.update()
            resultado_imc.update()
            categoria_imc.update()


    return ft.ExpansionPanelList(
        ref=panel_list_ref,
        on_change=on_expand_change,
        expand_icon_color=TEXT_COLOR,
        controls=[
            ft.ExpansionPanel(
                ref=panel_ref,
                header=ft.ListTile(title=ft.Text("IMC"),text_color=TEXT_COLOR),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            peso_field,
                            talla_field,
                            resultado_imc,
                            categoria_imc
                        ],
                        spacing=10,
                    ),
                    padding=ft.padding.symmetric(vertical=25),
                ),
                bgcolor=ft.Colors.BLUE_GREY_900,
                expanded=False,
            )
        ],
    )

def talla_medioparental():
    tallapadre_field = ft.TextField(
        label="Talla del padre (cm)",
        hint_text="Ej: 170",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    tallamadre_field = ft.TextField(
        label="Talla de la madre (cm)",
        hint_text="Ej: 160",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    k_selector = ft.Dropdown(
        label="Sexo del paciente",
        options=[
            ft.dropdown.Option("Niño k = +6.5cm"),
            ft.dropdown.Option("Niña k = -6.5cm")
        ],
        value="Niño k = +6.5cm",
        width=250
    )

    resultado_texto = ft.Text(
        "Talla medioparental estimada",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    formula_text = ft.Text(
        "Fórmula usada: ((Talla madre + Talla padre) / 2) ± 6.5 cm",
        color=TEXT_COLOR,
        size=14,
        text_align=ft.TextAlign.CENTER
    )

    def calcular_talla(e):
        try:
            talla_padre = float(tallapadre_field.value)
            talla_madre = float(tallamadre_field.value)
            k = 6.5 if "Niño" in k_selector.value else -6.5

            talla_mp = ((talla_padre + talla_madre) / 2) + k
            resultado_texto.value = f"Talla estimada: {talla_mp:.1f} cm"
            formula_text.value = (
                f"Fórmula usada: (({talla_padre} + {talla_madre}) / 2) {'+' if k > 0 else '-'} 6.5 = {talla_mp:.1f} cm"
            )
        except ValueError:
            resultado_texto.value = "Talla estimada: Valor inválido"
            formula_text.value = "Fórmula usada: ((Talla madre + Talla padre) / 2) ± 6.5 cm"

        resultado_texto.update()
        formula_text.update()

    tallapadre_field.on_change = calcular_talla
    tallamadre_field.on_change = calcular_talla
    k_selector.on_change = calcular_talla

    panel_ref = ft.Ref[ft.ExpansionPanel]()
    panel_list_ref = ft.Ref[ft.ExpansionPanelList]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()
        if not is_expanded:
            tallapadre_field.value = ""
            tallamadre_field.value = ""
            k_selector.value = "Niño k = +6.5cm"
            resultado_texto.value = "Talla medioparental estimada"
            formula_text.value = "Fórmula usada: ((Talla madre + Talla padre) / 2) ± 6.5 cm"
            tallapadre_field.update()
            tallamadre_field.update()
            k_selector.update()
            resultado_texto.update()
            formula_text.update()

    return ft.ExpansionPanelList(
        ref=panel_list_ref,
        on_change=on_expand_change,
        expand_icon_color=TEXT_COLOR,
        elevation=8,
        divider_color=TEXT_COLOR,
        controls=[
            ft.ExpansionPanel(
                ref=panel_ref,
                header=ft.ListTile(
                    title=ft.Text("Talla medioparental", text_align=ft.TextAlign.LEFT, color=TEXT_COLOR)
                ),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Row([formula_text], alignment=ft.MainAxisAlignment.CENTER),
                            ft.Column(
                                controls=[
                                    tallapadre_field,
                                    tallamadre_field,
                                    k_selector,
                                ],
                                spacing=8,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER
                            ),
                            ft.Row([resultado_texto], alignment=ft.MainAxisAlignment.CENTER)
                        ],
                        spacing=15,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    padding=ft.padding.all(10)
                ),
                bgcolor=PRIMARY_COLOR,
                expanded=False,
            )
        ],
    )

def calculadora_paquete_año():
    # Campos de entrada
    cigarrillos_field = ft.TextField(
        label="Cigarrillos por día",
        hint_text="Ej: 10",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    años_field = ft.TextField(
        label="Años fumando",
        hint_text="Ej: 5",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    resultado_texto = ft.Text(
        "Índice Paquete-Año: -",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    riesgo_texto = ft.Text(
        "Riesgo: -",
        style=ft.TextThemeStyle.BODY_LARGE,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    formula_text = ft.Text(
        "Fórmula: (Cigarrillos/día x Años fumando) ÷ 20",
        color=TEXT_COLOR,
        size=14,
        text_align=ft.TextAlign.CENTER
    )

    def calcular_paquete_anio(e):
        try:
            cigarrillos = float(cigarrillos_field.value.replace(',', '.'))
            años = float(años_field.value.replace(',', '.'))

            paquete_año = (cigarrillos * años) / 20

            # Estratificación del riesgo
            if paquete_año < 5:
                riesgo = "Leve"
            elif 5 <= paquete_año < 15:
                riesgo = "Moderado"
            elif 16 <= paquete_año <= 25:
                riesgo = "Alto"
            else:
                riesgo = "Muy grave"

            resultado_texto.value = f"Índice Paquete-Año: {paquete_año:.2f}"
            riesgo_texto.value = f"Riesgo: {riesgo}"
            formula_text.value = (
                f"Fórmula: ({cigarrillos} x {años}) ÷ 20 = {paquete_año:.2f}"
            )

        except ValueError:
            resultado_texto.value = "Índice Paquete-Año: Valor inválido"
            riesgo_texto.value = "Riesgo: -"
            formula_text.value = "Fórmula: (Cigarrillos/día x Años fumando) ÷ 20"

        resultado_texto.update()
        riesgo_texto.update()
        formula_text.update()

    cigarrillos_field.on_change = calcular_paquete_anio
    años_field.on_change = calcular_paquete_anio

    panel_ref = ft.Ref[ft.ExpansionPanel]()
    panel_list_ref = ft.Ref[ft.ExpansionPanelList]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()

        if not is_expanded:
            cigarrillos_field.value = ""
            años_field.value = ""
            resultado_texto.value = "Índice Paquete-Año: -"
            riesgo_texto.value = "Riesgo: -"
            formula_text.value = "Fórmula: (Cigarrillos/día x Años fumando) ÷ 20"

            cigarrillos_field.update()
            años_field.update()
            resultado_texto.update()
            riesgo_texto.update()
            formula_text.update()

    return ft.ExpansionPanelList(
        ref=panel_list_ref,
        on_change=on_expand_change,
        expand_icon_color=TEXT_COLOR,
        elevation=8,
        divider_color=TEXT_COLOR,
        controls=[
            ft.ExpansionPanel(
                ref=panel_ref,
                header=ft.ListTile(
                    title=ft.Text(
                        "Índice Paquete-Año",
                        text_align=ft.TextAlign.LEFT,
                        color=TEXT_COLOR
                    ),
                    subtitle=ft.Text("Indice de riesgo para pacientes fumadores", size=SUBTITLE_SIZE, color=TEXT_COLOR)
                ),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Column(
                                controls=[
                                    cigarrillos_field,
                                    años_field,
                                ],
                                spacing=8,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER
                            ),
                            ft.Row([formula_text], alignment=ft.MainAxisAlignment.CENTER),
                            ft.Row([resultado_texto], alignment=ft.MainAxisAlignment.CENTER),
                            ft.Row([riesgo_texto], alignment=ft.MainAxisAlignment.CENTER),
                        ],
                        spacing=15,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    padding=ft.padding.all(10)
                ),
                bgcolor=PRIMARY_COLOR,
                expanded=False,
            )
        ],
    )

def indice_choque():
    sistolica_field = ft.TextField(
        label="Presión Sistólica (mmHg)",
        hint_text="Ej: 120",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    lpm_field = ft.TextField(
        label="Latidos por minuto",
        hint_text="Ej: 100",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    resultado_texto = ft.Text(
        "Indice: -",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    formula_text = ft.Text(
        "Indice de choque = lpm / Presion sistolica",
        color=TEXT_COLOR,
        size=14,
        text_align=ft.TextAlign.CENTER
    )

    def calcular_pam(e):
        try:
            pas = float(sistolica_field.value)
            lpm = float(lpm_field.value)

            indice = lpm / pas
            resultado_texto.value = f"Indice: {indice:.2f}"
            formula_text.value = f"Fórmula usada: Indice = {pas} / {lpm} = {indice:.2f}"

        except ValueError:
            resultado_texto.value = "Indice: Valor inválido"
            formula_text.value = "Fórmula usada: Indice de choque = lpm / Presion sistolica"

        resultado_texto.update()
        formula_text.update()

    sistolica_field.on_change = calcular_pam
    lpm_field.on_change = calcular_pam

    panel_ref = ft.Ref[ft.ExpansionPanel]()
    panel_list_ref = ft.Ref[ft.ExpansionPanelList]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()
        if not is_expanded:
            sistolica_field.value = ""
            lpm_field.value = ""
            resultado_texto.value = "Indice de choque: -"
            formula_text.value = "Fórmula usada: Indice de choque = lpm / Presion sistolica"
            sistolica_field.update()
            lpm_field.update()
            resultado_texto.update()
            formula_text.update()

    return ft.ExpansionPanelList(
        ref=panel_list_ref,
        on_change=on_expand_change,
        expand_icon_color=TEXT_COLOR,
        elevation=8,
        divider_color=TEXT_COLOR,
        controls=[
            ft.ExpansionPanel(
                ref=panel_ref,
                header=ft.ListTile(
                    title=ft.Text("Indice de choque", text_align=ft.TextAlign.LEFT, color=TEXT_COLOR)
                ),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Column(
                                controls=[
                                    lpm_field,
                                    sistolica_field,
                                ],
                                spacing=8,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER
                            ),
                            ft.Row([formula_text], alignment=ft.MainAxisAlignment.CENTER),
                            ft.Row([resultado_texto], alignment=ft.MainAxisAlignment.CENTER)
                        ],
                        spacing=15,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    padding=ft.padding.all(10)
                ),
                bgcolor=PRIMARY_COLOR,
                expanded=False,
            )
        ],
    )



def pafi2():
    # Campos de entrada
    na_field = ft.TextField(
        label="Sodio (Na⁺) mEq/L",
        hint_text="Ej: 140",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    k_field = ft.TextField(
        label="Potasio (K⁺) mEq/L",
        hint_text="Ej: 4.0",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    cl_field = ft.TextField(
        label="Cloro (Cl⁻) mEq/L",
        hint_text="Ej: 100",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    hco3_field = ft.TextField(
        label="Bicarbonato (HCO₃⁻) mEq/L",
        hint_text="Ej: 24",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    resultado_texto = ft.Text(
        "Anion Gap: -",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    formula_text = ft.Text(
        "Fórmula usada: (Na⁺ + K⁺) - (Cl⁻ + HCO₃⁻)",
        color=TEXT_COLOR,
        size=14,
        text_align=ft.TextAlign.CENTER
    )

    def calcular_anion_gap(e):
        try:
            na = float(na_field.value.replace(',', '.'))
            k = float(k_field.value.replace(',', '.'))
            cl = float(cl_field.value.replace(',', '.'))
            hco3 = float(hco3_field.value.replace(',', '.'))

            anion_gap = (na + k) - (cl + hco3)
            resultado_texto.value = f"Anion Gap: {anion_gap:.2f} mEq/L"
            formula_text.value = (f"Fórmula usada: ({na} + {k}) - ({cl} + {hco3}) = {anion_gap:.2f}")
        except ValueError:
            resultado_texto.value = "Anion Gap: Valor inválido"
            formula_text.value = "Fórmula usada: (Na⁺ + K⁺) - (Cl⁻ + HCO₃⁻)"

        resultado_texto.update()
        formula_text.update()

    na_field.on_change = calcular_anion_gap
    k_field.on_change = calcular_anion_gap
    cl_field.on_change = calcular_anion_gap
    hco3_field.on_change = calcular_anion_gap

    panel_ref = ft.Ref[ft.ExpansionPanel]()
    panel_list_ref = ft.Ref[ft.ExpansionPanelList]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()
        if not is_expanded:
            na_field.value = ""
            k_field.value = ""
            cl_field.value = ""
            hco3_field.value = ""
            resultado_texto.value = "Anion Gap: -"
            formula_text.value = "Fórmula usada: (Na⁺ + K⁺) - (Cl⁻ + HCO₃⁻)"
            na_field.update()
            k_field.update()
            cl_field.update()
            hco3_field.update()
            resultado_texto.update()
            formula_text.update()

    return ft.ExpansionPanelList(
        ref=panel_list_ref,
        on_change=on_expand_change,
        expand_icon_color=TEXT_COLOR,
        elevation=8,
        divider_color=TEXT_COLOR,
        controls=[
            ft.ExpansionPanel(
                ref=panel_ref,
                header=ft.ListTile(
                    title=ft.Text("Anion Gap", text_align=ft.TextAlign.LEFT, color=TEXT_COLOR)
                ),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            ft.Column(
                                controls=[
                                    na_field,
                                    k_field,
                                    cl_field,
                                    hco3_field,
                                ],
                                spacing=8,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER
                            ),
                            ft.Row([formula_text], alignment=ft.MainAxisAlignment.CENTER),
                            ft.Row([resultado_texto], alignment=ft.MainAxisAlignment.CENTER)
                        ],
                        spacing=15,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    padding=ft.padding.all(10)
                ),
                bgcolor=PRIMARY_COLOR,
                expanded=False,
            )
        ],
    )

def sodio_corregido():
    sodio = ft.TextField(label="Sodio sérico (mEq/L)", keyboard_type=ft.KeyboardType.NUMBER, width=200)
    glucosa = ft.TextField(label="Glucosa (mg/dL)", keyboard_type=ft.KeyboardType.NUMBER, width=200)

    resultado_sodio = ft.Text("Sodio corregido: -", text_align=ft.TextAlign.CENTER, color=TEXT_COLOR)
    ecuacion_sodio = ft.Text("Ecuación: Na + 0.024 x (Glucosa - 100)", text_align=ft.TextAlign.CENTER, color=TEXT_COLOR, size=SUBTITLE_SIZE)

    def calcular_sodio(e):
        try:
            na = float(sodio.value.replace(',', '.'))
            glu = float(glucosa.value.replace(',', '.'))

            sodio_corr = na + 0.016 * (glu - 100)
            sodio_corr = round(sodio_corr, 1)

            resultado_sodio.value = f"Sodio corregido: {sodio_corr} mEq/L"
            ecuacion_sodio.value = f"Ecuación: {na} + 0.024 x ({glu} - 100)"

        except Exception:
            resultado_sodio.value = "Sodio corregido: Datos inválidos"
            ecuacion_sodio.value = "Ecuación: Na + 0.016 x (Glucosa - 100)"

        resultado_sodio.update()
        ecuacion_sodio.update()

    for field in [sodio, glucosa]:
        field.on_change = calcular_sodio

    panel_ref = ft.Ref[ft.ExpansionPanel]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()
        if not is_expanded:
            sodio.value = ""
            glucosa.value = ""
            for field in [sodio, glucosa]:
                field.update()
            resultado_sodio.value = "Sodio corregido: -"
            ecuacion_sodio.value = "Ecuación: Na + 0.024 x (Glucosa - 100)"
            resultado_sodio.update()
            ecuacion_sodio.update()

    return ft.ExpansionPanelList(
        on_change=on_expand_change,
        expand_icon_color=TEXT_COLOR,
        elevation=8,
        divider_color=TEXT_COLOR,
        controls=[
            ft.ExpansionPanel(
                ref=panel_ref,
                header=ft.ListTile(
                    title=ft.Text("Sodio corregido", color=TEXT_COLOR),
                    subtitle=ft.Text("Ajuste del sodio sérico por hiperglucemia", size=SUBTITLE_SIZE, color=TEXT_COLOR)
                ),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            sodio,
                            glucosa,
                            resultado_sodio,
                            ecuacion_sodio,
                        ],
                        spacing=12,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    padding=ft.padding.symmetric(vertical=25, horizontal=50),
                    alignment=ft.alignment.center
                ),
                bgcolor=PRIMARY_COLOR,
                expanded=False
            )
        ]
    )