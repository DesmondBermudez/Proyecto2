def param_view(param:dict)-> None:
    for clave, valor in param.items():
        if clave.startswith('Porcentaje'):
            print(f"{clave} -> {valor}%")
        else:
            print(f"{clave} -> {valor}")
