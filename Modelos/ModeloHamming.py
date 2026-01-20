class HammingModelo:
    def __init__(self, datos_binarios: str):
        self.datos = datos_binarios
        self.hamming = []  # Se usará para almacenar los bits del código de Hamming

    def calcular_hamming(self):
        datos = list(self.datos)
        n = len(datos)

        # Calcular número de bits de paridad necesarios
        r = 0
        while (2 ** r) < (n + r + 1):
            r += 1

        longitud_total = n + r
        hamming = ['0'] * longitud_total

        # Insertar bits de datos
        j = 0
        for i in range(1, longitud_total + 1):
            if not self._es_potencia_de_dos(i):
                hamming[i - 1] = datos[j]
                j += 1

        # Calcular los bits de paridad
        for i in range(r):
            posicion = 2 ** i
            paridad = 0
            for j in range(1, longitud_total + 1):
                if j & posicion and j != posicion:
                    paridad ^= int(hamming[j - 1])
            hamming[posicion - 1] = str(paridad)

        return ''.join(hamming)

    def _es_potencia_de_dos(self, x):
        return x and (not (x & (x - 1)))
