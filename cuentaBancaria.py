# Definición de la clase CuentaBancaria
class CuentaBancaria():

    # Constructor de la clase
    def __init__(self, titular, saldo):
        self.titular = titular     # Atributo público
        self.__saldo = saldo       # Atributo privado (encapsulación)

    # Método para depositar dinero
    def depositar(self, monto):
        if monto > 0:
            self.__saldo += monto
            return "Depósito exitoso"
        else:
            return "Monto no válido"

    # Método para retirar dinero
    def retirar(self, monto):
        if monto <= self.__saldo and monto > 0:
            self.__saldo -= monto
            return "Retiro exitoso"
        else:
            return "Fondos insuficientes o monto inválido"

    # Método para mostrar el saldo
    def mostrar_saldo(self):
        return f"Titular: {self.titular}\nSaldo actual: {self.__saldo}"


# Creación del objeto
cuenta1 = CuentaBancaria("Wesly", 500)

# Uso de los métodos
print(cuenta1.depositar(1000))
print(cuenta1.retirar(400))
print(cuenta1.mostrar_saldo())
