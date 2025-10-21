def verificador_acoes(valor_acao: float) -> str:
    if valor_acao > 150.99:
        print("Ação está cara! Compre com cuidado.")
    else:
        print("Ação está barata!")