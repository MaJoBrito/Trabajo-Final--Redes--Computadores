class ModeloCRC:

    def xor(self, a, b):
        a_int = int(a, 2)
        b_int = int(b, 2)
        resultado_int = a_int ^ b_int
        resultado_bin = bin(resultado_int)[2:].zfill(len(a))
        return resultado_bin

    def division_binaria(self, dividendo, divisor):
        pasos = []
        tam_divisor = len(divisor)
        tmp = dividendo[:tam_divisor]
        i = tam_divisor

        while i <= len(dividendo):
            if tmp[0] == '1':
                resultado = self.xor(divisor, tmp)
            else:
                resultado = self.xor('0' * tam_divisor, tmp)

            pasos.append((tmp, resultado))

            if i < len(dividendo):
                tmp = resultado[1:] + dividendo[i]
            else:
                tmp = resultado[1:]
            i += 1

        residuo = tmp
        return pasos, residuo
