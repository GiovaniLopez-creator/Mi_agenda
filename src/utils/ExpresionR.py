import re

def validar_email(email):
    patron=r'^[a-zA-Z0-9._]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(patron, email):
        return True
    else:
        return False

def validar_password(password):
    patron = r"^(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"
    return bool(re.fullmatch(patron, password))
    
def encontrar_fecha(texto):
    patron=r'\b\d{2}/\d{2}/\d{4}\b'
    fechas=re.findall(patron, texto)
    print(fechas)
    return fechas

def reemplazar(texto, patron, reemplazo):
    nuevo_texto=re.sub(patron, reemplazo, texto)
    print(nuevo_texto)
    return nuevo_texto

def extraer_datos(texto):
    patron = r"Nombre:\s*(?P<nombre>\w+),\s*Apellido:\s*(?P<apellido>\w+),\s*Edad:\s*(?P<edad>\d+),\s*Email:\s*(?P<email>[\w@.-]+)"
    match=re.search(patron, texto)
    if match:
        datos=match.groupdict()
        return datos
    else:
        print("No se encontraron datos.")
        return None
