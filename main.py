def add_setting(setting, tupla_par):
    clave, valor = tupla_par
    clave = clave.lower()
    valor = valor.lower()
    if clave in setting:
        return f"Setting '{clave}' already exists! Cannot add a new setting with this name."
    setting[clave] = valor
    return f"Setting '{clave}' added with value '{valor}' successfully!"

def update_setting(setting, tupla_par):
    clave, valor = tupla_par
    clave = clave.lower()
    valor = valor.lower()
    if clave in setting:
        setting[clave] = valor
        return f"Setting '{clave}' updated to '{valor}' successfully!"
    else:
        return f"Setting '{clave}' does not exist! Cannot update a non-existing setting."

def delete_setting(setting, clave):
    clave = clave.lower()
    if clave in setting:
        del setting[clave]
        return f"Setting '{clave}' deleted successfully!"
    else:
        return "Setting not found!"

def view_settings(setting):
    if not setting:
        return "No settings available."
    result = "Current User Settings:\n"
    for clave, valor in setting.items():
        result += f"{clave.capitalize()}: {valor}\n"
    return result

test_settings = {"theme": "dark", "volume": "high"}
