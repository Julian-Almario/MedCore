import flet as ft
from modules.colors import *



def tg18_colecistitis():

    criterios_A = [
        ("Signo de Murphy", 1),
        ("Masa/dolor/resistencia en hipocondrio derecho", 1)
    ]

    criterios_B = [
        ("Fiebre", 1),
        ("PCR elevada", 1),
        ("Leucocitosis (GB elevado)", 1)
    ]

    criterios_C = [
        ("Hallazgos imagenológicos (US/TAC)", 1)
    ]

    criterios_moderado = [
        ("Leucocitos >18,000 /mm3", 1),
        ("Masa palpable hipocondrio derecho", 1),
        ("Duración de síntomas >72 horas", 1),
        ("Inflamación local marcada (gangrena/absceso)", 1)
    ]

    A_checks, B_checks, C_checks = [], [], []
    moderate_checks = []

    severe_selector = ft.Checkbox(value=False, on_change=lambda e: calcular())

    severe_list = ft.Text(
        "1. Cardiovascular (Hipotensión/Vasopresores)\n"
        "2. Neurológico (Alteración de conciencia)\n"
        "3. Respiratorio (PaO2/FiO2 < 300)\n"
        "4. Renal (Creatinina > 2.0 mg/dl)\n"
        "5. Hepático (PT-INR > 1.5)\n"
        "6. Hematológico (Plaquetas < 100,000)",
        size=15,
        color=TEXT_COLOR,
    )

    dx_text = ft.Text(
        "Diagnóstico TG18: -",
        style=ft.TextThemeStyle.TITLE_MEDIUM,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    sev_text = ft.Text(
        "Severidad: -",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    plan_text = ft.Text(
        "Conducta: -",
        style=ft.TextThemeStyle.TITLE_MEDIUM,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )


# Riesgo de coledocolitiasis
    criterios_coledoco_alto = [
        ("Colangitis", 1),
        ("Cálculo en colédoco en imagen", 1),
        ("Bilirrubina >4 mg/dl + dilatación de vía biliar", 1)
    ]

    criterios_coledoco_intermedio = [
        ("Alteración de enzimas hepáticas", 1),
        ("Dilatación de la vía biliar", 1),
        ("Edad >55 años", 1)
    ]

    coledoco_text = ft.Text(
        "Riesgo de coledocolitiasis: -",
        style=ft.TextThemeStyle.TITLE_MEDIUM,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    coledoco_plan_text = ft.Text(
        "Conducta: -",
        style=ft.TextThemeStyle.TITLE_MEDIUM,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    alto_checks = []
    intermedio_checks = []

    def calcular(e=None):
        A = any(cb.value for cb, _ in A_checks)
        B = any(cb.value for cb, _ in B_checks)
        C = any(cb.value for cb, _ in C_checks)

        severe = severe_selector.value

        moderate = any(cb.value for cb, _ in moderate_checks)

        if A and B and C:
            dx = "Diagnóstico definitivo"
        elif A and B:
            dx = "Sospecha diagnóstica"
        else:
            dx = "No cumple criterios"

        if severe:
            grade = "Grado III (Severa)"
            color = "red"
            plan = "Soporte orgánico + ATB + Drenaje/Colecistectomía urgente"
        elif moderate:
            grade = "Grado II (Moderada)"
            color = "orange"
            plan = "Colecistectomía temprana (Laparoscópica)"
        else:
            grade = "Grado I (Leve)"
            color = "green"
            plan = "Colecistectomía temprana"


        alto = any(cb.value for cb,_ in alto_checks)
        intermedio = any(cb.value for cb,_ in intermedio_checks)

        if alto:
            riesgo_coledoco = "Riesgo alto"
            conducta_coledoco = "CPRE"
            color_coledoco = "red"

        elif intermedio:
            riesgo_coledoco = "Riesgo intermedio"
            conducta_coledoco = "ColangioRM o USE"
            color_coledoco = "orange"

        else:
            riesgo_coledoco = "Riesgo bajo"
            conducta_coledoco = "Colecistectomía sin estudios adicionales"
            color_coledoco = "green"

        dx_text.value = f"Diagnóstico TG18: {dx}"
        sev_text.value = f"Severidad: {grade}"
        sev_text.color = color
        plan_text.value = f"Conducta: {plan}"

        coledoco_text.value = f"Riesgo de coledocolitiasis: {riesgo_coledoco}"
        coledoco_text.color = color_coledoco

        coledoco_plan_text.value = f"Conducta: {conducta_coledoco}"

        coledoco_text.update()
        coledoco_plan_text.update()

        dx_text.update()
        sev_text.update()
        plan_text.update()


    def construir(criterios, lista):
        filas = []
        for texto, _ in criterios:
            chk = ft.Checkbox(value=False, on_change=calcular)
            lista.append((chk, 1))
            filas.append(
                ft.Row(
                    [
                        ft.Container(ft.Text(texto, color=TEXT_COLOR), expand=True),
                        ft.Container(chk)
                    ],
                    height=35,
                    alignment=ft.MainAxisAlignment.CENTER
                )
            )
        return filas

    panel_ref = ft.Ref[ft.ExpansionPanel]()


    def on_expand(e):
        p = panel_ref.current
        p.bgcolor = SECONDARY_COLOR if p.expanded else PRIMARY_COLOR
        p.update()

        if not p.expanded:

            for group in [A_checks, B_checks, C_checks, moderate_checks]:
                for cb, _ in group: cb.value = False
            severe_selector.value = False
            dx_text.value = "Diagnóstico TG18: -"
            sev_text.value = "Severidad: -"
            plan_text.value = "Conducta: -"

            p.update()

    severe_row = ft.Row(
        [
            ft.Container(
                ft.Text("¿El paciente tiene alguna de estas condiciones", color=TEXT_COLOR),
                expand=True
            ),
            ft.Container(severe_selector)
        ],
        alignment=ft.MainAxisAlignment.CENTER
    )

    return ft.ExpansionPanelList(
        on_change=on_expand,
        expand_icon_color=TEXT_COLOR,
        elevation=8,
        controls=[
            ft.ExpansionPanel(
                ref=panel_ref,
                header=ft.ListTile(
                    title=ft.Text("Colecistitis Aguda TG18", color=TEXT_COLOR),
                    subtitle=ft.Text("Diagnóstico + Severidad", size=12, color=TEXT_COLOR)
                ),
                bgcolor=PRIMARY_COLOR,
                content=ft.Container(
                    padding=ft.padding.symmetric(25, 45),
                    content=ft.Column(
                        [
                            ft.Text("CRITERIOS DIAGNÓSTICOS", weight="bold", color=TEXT_COLOR),
                            
                            ft.Text("Signos Locales (A)", weight="bold", color=TEXT_COLOR),
                            *construir(criterios_A, A_checks),

                            ft.Text("Signos Sistémicos (B)", weight="bold", color=TEXT_COLOR),
                            *construir(criterios_B, B_checks),

                            ft.Text("Imagenología (C)", weight="bold", color=TEXT_COLOR),
                            *construir(criterios_C, C_checks),

                            ft.Divider(),

                            ft.Text("CLASIFICACIÓN DE SEVERIDAD", weight="bold", color=TEXT_COLOR),
                            severe_row,
                            severe_list,
                            
                            ft.Divider(),
                            *construir(criterios_moderado, moderate_checks),

                            ft.Divider(),

                            ft.Text(
                                "RIESGO DE COLEDOCOLITIASIS",
                                weight="bold",
                                color=TEXT_COLOR
                            ),

                            ft.Text("Riesgo alto", weight="bold", color=TEXT_COLOR),
                            *construir(criterios_coledoco_alto, alto_checks),

                            ft.Text("Riesgo intermedio", weight="bold", color=TEXT_COLOR),
                            *construir(criterios_coledoco_intermedio, intermedio_checks),

                            ft.Divider(),
                            dx_text,
                            sev_text,
                            coledoco_text,
                            plan_text,
                            coledoco_plan_text
                        ],
                        spacing=12,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    )
                )
            )
        ]
    )

def criterios_air():
    criterios_simple = [
        ("Dolor en fosa iliaca derecha", 1),
        ("Temperatura > 38.5°C", 1),
    ]

    checkboxes = []

    resistencia_radio = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="0", label="Sin resistencia"),
            ft.Radio(value="1", label="Resistencia leve (+1)"),
            ft.Radio(value="2", label="Resistencia moderada (+2)"),
            ft.Radio(value="3", label="Resistencia grave (+3)"),
        ])
    )

    leucocitos_radio = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="0", label="Normal"),
            ft.Radio(value="1", label="10.000 - 14.000 (+1)"),
            ft.Radio(value="2", label=">15.000 (+2)"),
        ])
    )

    neutrofilos_radio = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="0", label="Normal"),
            ft.Radio(value="1", label="70-84% (+1)"),
            ft.Radio(value="2", label=">85% (+2)"),
        ])
    )

    pcr_radio = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="0", label="Normal"),
            ft.Radio(value="1", label="10-49 (+1)"),
            ft.Radio(value="2", label=">50 (+2)"),
        ])
    )

    resultado_texto = ft.Text(
        "Puntaje AIR: -",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    interpretacion_texto = ft.Text(
        "",
        style=ft.TextThemeStyle.TITLE_MEDIUM,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    def calcular_air(e=None):
        puntaje = 0

        for cb, valor in checkboxes:
            if cb.value:
                puntaje += valor

        puntaje += int(resistencia_radio.value or 0)
        puntaje += int(leucocitos_radio.value or 0)
        puntaje += int(neutrofilos_radio.value or 0)
        puntaje += int(pcr_radio.value or 0)

        resultado_texto.value = f"Puntaje AIR: {puntaje}"

        if puntaje <= 4:
            interpretacion = "Apendicitis poco probable"
            interpretacion_texto.color = "green"
        elif 5 <= puntaje <= 8:
            interpretacion = "Probabilidad intermedia"
            interpretacion_texto.color = "orange"
        else:
            interpretacion = "Alta probabilidad de apendicitis"
            interpretacion_texto.color = "red"

        interpretacion_texto.value = interpretacion
        resultado_texto.update()
        interpretacion_texto.update()

    resistencia_radio.on_change = calcular_air
    leucocitos_radio.on_change = calcular_air
    neutrofilos_radio.on_change = calcular_air
    pcr_radio.on_change = calcular_air

    def construir_tabla_simple():
        filas = []
        for texto, valor in criterios_simple:
            chk = ft.Checkbox(value=False, on_change=calcular_air)
            checkboxes.append((chk, valor))

            filas.append(
                ft.Row(
                    controls=[
                        ft.Text(texto, color=TEXT_COLOR, expand=True),
                        ft.Text(f"+{valor}", color=TEXT_COLOR),
                        chk
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                )
            )
        return filas

    panel_ref = ft.Ref[ft.ExpansionPanel]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()
        if not panel.expanded:
            for cb, _ in checkboxes:
                cb.value = False
                cb.update()

            resistencia_radio.value = None
            leucocitos_radio.value = None
            neutrofilos_radio.value = None
            pcr_radio.value = None

            resultado_texto.value = "Puntaje AIR: -"
            interpretacion_texto.value = ""

            resultado_texto.update()
            interpretacion_texto.update()

    return ft.ExpansionPanelList(
        on_change=on_expand_change,
        controls=[
            ft.ExpansionPanel(
                ref=panel_ref,
                header=ft.ListTile(
                    title=ft.Text("Criterios AIR", color=TEXT_COLOR),
                    subtitle=ft.Text("Appendicitis Inflammatory Response", color=TEXT_COLOR)
                ),
                content=ft.Container(
                    padding=ft.padding.symmetric(25, 45),
                    content=ft.Column(
                        spacing=12,
                        controls=[
                            *construir_tabla_simple(),

                            ft.Divider(),

                            ft.Text("Resistencia muscular", weight="bold"),
                            resistencia_radio,

                            ft.Text("Leucocitos", weight="bold"),
                            leucocitos_radio,

                            ft.Text("Neutrófilos", weight="bold"),
                            neutrofilos_radio,

                            ft.Text("Proteína C Reactiva (PCR)", weight="bold"),
                            pcr_radio,

                            ft.Divider(),

                            ft.Container(
                                alignment=ft.alignment.center,
                                content=resultado_texto
                            ),
                            ft.Container(
                                alignment=ft.alignment.center,
                                content=interpretacion_texto
                            ),
                        ]
                    )
                ),
                bgcolor=PRIMARY_COLOR,
                expanded=False,
            )
        ]
    )

def criterios_alvarado():
    criterios = [
        ("Dolor migratorio a fosa iliaca derecha", 1),
        ("Anorexia", 1),
        ("Náuseas o vómito", 1),
        ("Dolor en FID a la palpación", 2),
        ("Rebote positivo (Blumberg)", 1),
        ("Fiebre > 37.3 °C", 1),
        ("Leucocitosis > 10,000", 2),
        ("Desviación a la izquierda (neutrofilia)", 1)
    ]

    checkboxes = []

    resultado_texto = ft.Text(
        "Puntaje de Alvarado: -",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    interpretacion_texto = ft.Text(
        "",
        style=ft.TextThemeStyle.TITLE_MEDIUM,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    def calcular_alvarado(e=None):
        puntaje = sum(valor for cb, valor in checkboxes if cb.value)
        resultado_texto.value = f"Puntaje de Alvarado: {puntaje}"

        if puntaje <= 4:
            interpretacion = "Apendicitis poco probable"
            interpretacion_texto.color = "green"
        elif 5 <= puntaje <= 6:
            interpretacion = "Probabilidad compatible, observar"
            interpretacion_texto.color = "orange"
        elif 7 <= puntaje <= 8:
            interpretacion = "Probabilidad alta de apendicitis"
            interpretacion_texto.color = "red"
        else:  # 9 o 10
            interpretacion = "Apendicitis muy probable"
            interpretacion_texto.color = "red"

        interpretacion_texto.value = interpretacion
        resultado_texto.update()
        interpretacion_texto.update()

    def construir_tabla(criterios, checkboxes):
        filas = []
        for texto, valor in criterios:
            chk = ft.Checkbox(value=False, on_change=calcular_alvarado)
            checkboxes.append((chk, valor))
            fila = ft.Row(
                controls=[
                    ft.Container(ft.Text(texto, color=TEXT_COLOR), expand=True),
                    ft.Container(ft.Text(f"{valor:+}", color=TEXT_COLOR), width=30, alignment=ft.alignment.center_right),
                    ft.Container(chk, alignment=ft.alignment.center_right)
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                height=32,
            )
            filas.append(fila)
        return filas

    panel_ref = ft.Ref[ft.ExpansionPanel]()
    panel_list_ref = ft.Ref[ft.ExpansionPanelList]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()
        if not is_expanded:
            for cb, _ in checkboxes:
                cb.value = False
                cb.update()
            resultado_texto.value = "Puntaje de Alvarado: -"
            interpretacion_texto.value = ""
            resultado_texto.update()
            interpretacion_texto.update()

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
                    title=ft.Text("Criterios de Alvarado para Apendicitis Aguda", color=TEXT_COLOR),
                    subtitle=ft.Text("Sospecha de apendicitis escala de alvarado", size=SUBTITLE_SIZE, color=TEXT_COLOR)
                ),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            *construir_tabla(criterios, checkboxes),
                            ft.Divider(),
                            resultado_texto,
                            interpretacion_texto,
                        ],
                        spacing=10,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    padding=ft.padding.symmetric(vertical=25, horizontal=45),
                ),
                bgcolor=PRIMARY_COLOR,
                expanded=False,
            )
        ]
    )


def criterios_pas():
    criterios = [
        ("Anorexia", 1),
        ("Nauseas/Vomito", 1),
        ("Migracion de dolor a fosa iliaca derecha", 1),
        ("Hipersensibilidad, Tos, percucion en fosa iliaca derecha", 2),
        ("Dolor a la palpacion en fosa iliaca derecha", 2),
        ("Temperatura > 38 °C", 1),
        ("Leucocitosis > 10,000", 1),
        ("Neutrofilia > 7,500", 1)
    ]

    checkboxes = []

    resultado_texto = ft.Text(
        "Puntaje de PAS: -",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    interpretacion_texto = ft.Text(
        "",
        style=ft.TextThemeStyle.TITLE_MEDIUM,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    def calcular_alvarado(e=None):
        puntaje = sum(valor for cb, valor in checkboxes if cb.value)
        resultado_texto.value = f"Puntaje de PAS: {puntaje}"

        if puntaje <= 3:
            interpretacion = "Apendicitis poco probable"
            interpretacion_texto.color = "green"
        elif 4 <= puntaje <= 6:
            interpretacion = "Probable apendicitis: observacion intrahospitalaria e imagenes"
            interpretacion_texto.color = "orange"
        elif 7 <= puntaje <= 10:
            interpretacion = "Probabilidad alta de apendicitis: Apendicectomia"
            interpretacion_texto.color = "red"
        else:  # 9 o 10
            interpretacion = "Apendicitis muy probable"
            interpretacion_texto.color = "red"

        interpretacion_texto.value = interpretacion
        resultado_texto.update()
        interpretacion_texto.update()

    def construir_tabla(criterios, checkboxes):
        filas = []
        for texto, valor in criterios:
            chk = ft.Checkbox(value=False, on_change=calcular_alvarado)
            checkboxes.append((chk, valor))
            fila = ft.Row(
                controls=[
                    ft.Container(ft.Text(texto, color=TEXT_COLOR), expand=True),
                    ft.Container(ft.Text(f"{valor:+}", color=TEXT_COLOR), width=30, alignment=ft.alignment.center_right),
                    ft.Container(chk, alignment=ft.alignment.center_right)
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                height=32,
            )
            filas.append(fila)
        return filas

    panel_ref = ft.Ref[ft.ExpansionPanel]()
    panel_list_ref = ft.Ref[ft.ExpansionPanelList]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()
        if not is_expanded:
            for cb, _ in checkboxes:
                cb.value = False
                cb.update()
            resultado_texto.value = "Puntaje de PAS: -"
            interpretacion_texto.value = ""
            resultado_texto.update()
            interpretacion_texto.update()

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
                    title=ft.Text("Criterios de PAS para Apendicitis Aguda", color=TEXT_COLOR),
                    subtitle=ft.Text("Sospecha de apendicitis en pediatria", size=SUBTITLE_SIZE, color=TEXT_COLOR)
                ),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            *construir_tabla(criterios, checkboxes),
                            ft.Divider(),
                            resultado_texto,
                            interpretacion_texto,
                        ],
                        spacing=10,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    padding=ft.padding.symmetric(vertical=25, horizontal=45),
                ),
                bgcolor=PRIMARY_COLOR,
                expanded=False,
            )
        ]
    )