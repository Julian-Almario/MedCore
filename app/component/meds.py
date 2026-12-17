import flet as ft
from modules.colors import *

# Constantes de líquidos en adultos (ml/kg/día)
BASAL_RESTRICTIVO = 25
BASAL_NORMAL = 42
BASAL_TERCER_ESPACIO = 60

# Bolo de líquidos (ml/kg)
BOLO_RESTRICTIVO = 25
BOLO_NORMAL = 40


def liquidos_adultos():
    peso_field = ft.TextField(
        label="Peso del paciente (kg)",
        hint_text="Ej: 70",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    tipo_paciente = ft.Dropdown(
        label="Tipo de paciente",
        width=250,
        options=[
            ft.dropdown.Option("Restrictivo"),
            ft.dropdown.Option("Normal"),
            ft.dropdown.Option("Tercer espacio"),
        ],
        value="Normal"
    )

    resultado_cc_hora = ft.Text(
        "Líquidos hora: -",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    resultado_basal = ft.Text(
        "Líquidos basales: -",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    resultado_bolo = ft.Text(
        "Bolo sugerido: -",
        style=ft.TextThemeStyle.TITLE_MEDIUM,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    formula_text = ft.Text(
        "",
        color=TEXT_COLOR,
        size=14,
        text_align=ft.TextAlign.CENTER
    )

    def calcular_liquidos(e=None):
        try:
            peso = float(peso_field.value)

            if tipo_paciente.value == "Restrictivo":
                basal_ml = peso * BASAL_RESTRICTIVO
                cc_hora = basal_ml / 24
                bolo_ml = peso * BOLO_RESTRICTIVO
                factor = BASAL_RESTRICTIVO

            elif tipo_paciente.value == "Tercer espacio":
                basal_ml = peso * BASAL_TERCER_ESPACIO
                cc_hora = basal_ml / 24
                bolo_ml = peso * BOLO_NORMAL
                factor = BASAL_TERCER_ESPACIO

            else:  # Normal
                basal_ml = peso * BASAL_NORMAL
                cc_hora = basal_ml  / 24
                bolo_ml = peso * BOLO_NORMAL
                factor = BASAL_NORMAL

            resultado_cc_hora.value = f"Liquidos hora: {cc_hora:.0f}cc/hora"
            resultado_basal.value = f"Líquidos basales: {basal_ml:.0f} ml/día"
            resultado_bolo.value = f"Bolo sugerido: {bolo_ml:.0f} ml"
            formula_text.value = f"Fórmula: {peso} kg x {factor} ml/kg"

        except ValueError:
            resultado_cc_hora.value = "Líquidos hora: -"
            resultado_basal.value = "Líquidos basales: -"
            resultado_bolo.value = "Bolo sugerido: -"
            formula_text.value = ""

        resultado_cc_hora.update()
        resultado_basal.update()
        resultado_bolo.update()
        formula_text.update()

    peso_field.on_change = calcular_liquidos
    tipo_paciente.on_change = calcular_liquidos

    panel_ref = ft.Ref[ft.ExpansionPanel]()
    panel_list_ref = ft.Ref[ft.ExpansionPanelList]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()
        if not is_expanded:
            peso_field.value = ""
            tipo_paciente.value = "Normal"
            resultado_cc_hora.value = "Líquidos hora: -"
            resultado_basal.value = "Líquidos basales: -"
            resultado_bolo.value = "Bolo sugerido: -"
            formula_text.value = ""
            peso_field.update()
            tipo_paciente.update()
            resultado_basal.update()
            resultado_bolo.update()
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
                    title=ft.Text("líquidos en adultos", color=TEXT_COLOR)
                ),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            peso_field,
                            tipo_paciente,
                            ft.Divider(),
                            resultado_cc_hora,
                            resultado_basal,
                            resultado_bolo,
                            formula_text,
                        ],
                        spacing=12,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    padding=ft.padding.all(15)
                ),
                bgcolor=PRIMARY_COLOR,
                expanded=False,
            )
        ],
    )


def liquidos_pediatria():
    peso_field = ft.TextField(
        label="Peso del paciente (kg)",
        hint_text="Ej: 15",
        keyboard_type=ft.KeyboardType.NUMBER,
        text_align=ft.TextAlign.CENTER,
        width=250
    )

    resultado_basal = ft.Text(
        "Líquidos basales: -",
        style=ft.TextThemeStyle.HEADLINE_SMALL,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    resultado_cc = ft.Text(
        "Liquidos por hora: -",
        style=ft.TextThemeStyle.TITLE_MEDIUM,
        color=TEXT_COLOR,
        text_align=ft.TextAlign.CENTER
    )

    formula_text = ft.Text(
        "",
        color=TEXT_COLOR,
        size=14,
        text_align=ft.TextAlign.CENTER
    )

    def calcular_liquidos(e=None):
        try:
            peso = float(peso_field.value)

            if peso <0:
                pass

            elif peso <= 10:
                factor = 100
                liquidos_dia = peso * 100
                liquidos_cc = liquidos_dia / 24

            elif peso <= 20:
                factor = 50
                liquidos_dia = peso * 50
                liquidos_cc = liquidos_dia / 24

            else: 
                factor = 20
                liquidos_dia = peso * 20
                liquidos_cc = liquidos_dia / 24

            resultado_basal.value = f"Líquidos basales: {liquidos_dia:.0f} cc/dia"
            resultado_cc.value = f"Liquidos hora: {liquidos_cc:.0f} cc/hora"
            formula_text.value = f"Fórmula: {peso} kg x {factor} ml/kg"

        except ValueError:
            resultado_basal.value = "Líquidos basales: -"
            resultado_cc.value = "liquidos hora: -"
            formula_text.value = ""

        resultado_basal.update()
        resultado_cc.update()
        formula_text.update()

    peso_field.on_change = calcular_liquidos

    panel_ref = ft.Ref[ft.ExpansionPanel]()
    panel_list_ref = ft.Ref[ft.ExpansionPanelList]()

    def on_expand_change(e):
        panel = panel_ref.current
        is_expanded = panel.expanded
        panel.bgcolor = SECONDARY_COLOR if is_expanded else PRIMARY_COLOR
        panel.update()
        if not is_expanded:
            peso_field.value = ""
            resultado_basal.value = "Líquidos basales: -"
            resultado_cc.value = "liquidos hora: -"
            formula_text.value = ""
            peso_field.update()
            resultado_basal.update()
            resultado_cc.update()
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
                    title=ft.Text("líquidos pediatria", color=TEXT_COLOR)
                ),
                content=ft.Container(
                    content=ft.Column(
                        controls=[
                            peso_field,
                            ft.Divider(),
                            resultado_basal,
                            resultado_cc,
                            formula_text,
                        ],
                        spacing=12,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    padding=ft.padding.all(15)
                ),
                bgcolor=PRIMARY_COLOR,
                expanded=False,
            )
        ],
    )