
def rle_comprimir(texto):
    if not texto:
        return ""

    comprimido = []
    contador = 1

    for i in range(1, len(texto)):
        if texto[i] == texto[i - 1]:
            contador += 1
        else:
            comprimido.append(texto[i - 1] + str(contador))
            contador = 1

    comprimido.append(texto[-1] + str(contador))
    return ''.join(comprimido)


def rle_descomprimir(comp):
    original = ""
    i = 0

    while i < len(comp):
        char = comp[i]
        i += 1
        num = ""

        while i < len(comp) and comp[i].isdigit():
            num += comp[i]
            i += 1

        original += char * int(num)

    return original

def fnv1(texto):
    hash_value = 2166136261
    fnv_prime = 16777619

    for byte in texto.encode("utf-8"):
        hash_value = (hash_value * fnv_prime) ^ byte
        hash_value &= 0xFFFFFFFF

    return hash_value

def mcd(a, b):
    while b:
        a, b = b, a % b
    return a


def modinv(a, m):
    m0, x0, x1 = m, 0, 1
    while a > 1:
        q = a // m
        a, m = m, a % m
        x0, x1 = x1 - q * x0, x0
    return x1 % m0


def generar_claves():
    p = 61
    q = 53

    n = p * q
    phi = (p - 1) * (q - 1)

    e = 17    
    d = modinv(e, phi)

    clave_publica = (e, n)
    clave_privada = (d, n)

    return clave_publica, clave_privada


def firmar(hash_valor, clave_privada):
    d, n = clave_privada
    return pow(hash_valor, d, n)


def verificar(hash_valor, firma, clave_publica):
    e, n = clave_publica
    verificacion = pow(firma, e, n)
    return verificacion == hash_valor


Mensaje = ""
HashMensaje = None
MensajeComprimido = None
FirmaDigital = None
ClavePublica = None
ClavePrivada = None

while True:
    print("\n==== MENÚ ====")
    print("1. Ingresar mensaje")
    print("2. Calcular hash FNV-1")
    print("3. Comprimir mensaje (RLE)")
    print("4. Firmar hash con clave privada RSA")
    print("5. Simular envío (mensaje + firma + clave pública)")
    print("6. Descomprimir mensaje recibido")
    print("7. Verificar autenticidad")
    eleccion = input("¿Qué desea hacer?: ")

    
    if eleccion == "1":
        Mensaje = input("Ingrese su mensaje: ")
        print("Mensaje guardado.")

    elif eleccion == "2":
        HashMensaje = fnv1(Mensaje)
        print("Hash generado:", HashMensaje)

    elif eleccion == "3":
        antes = len(Mensaje)
        MensajeComprimido = rle_comprimir(Mensaje)
        despues = len(MensajeComprimido)
        print("Mensaje comprimido:", MensajeComprimido)
        print("Tamaño antes:", antes)
        print("Tamaño después:", despues)

    elif eleccion == "4":
        ClavePublica, ClavePrivada = generar_claves()
        FirmaDigital = firmar(HashMensaje, ClavePrivada)

        print("Clave pública:", ClavePublica)
        print("Clave privada:", ClavePrivada)
        print("Firma generada:", FirmaDigital)

    elif eleccion == "5":
        envio = {
            "mensaje_comprimido": MensajeComprimido,
            "firma": FirmaDigital,
            "clave_publica": ClavePublica
        }
        print("\n-- ENVÍO SIMULADO --")
        print(envio)

    elif eleccion == "6":
        descomp = rle_descomprimir(MensajeComprimido)
        print("Mensaje descomprimido:", descomp)

    elif eleccion == "7":
        valido = verificar(HashMensaje, FirmaDigital, ClavePublica)
        if valido:
            print("Mensaje auténtico y no alterado.")
        else:
            print("Mensaje alterado o firma inválida.")
