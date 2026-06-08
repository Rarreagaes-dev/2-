# Programa: Cuenta Bancaria

class CuentaBancaria:
    def __init__(self, titular, numero_cuenta, saldo):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo

    def consultar_saldo(self):
        print(f"Titular: {self.titular}")
        print(f"Saldo disponible: ${self.saldo}")

    def depositar(self, monto):
        self.saldo += monto
        print(f"Se depositaron ${monto}.")
        print(f"Nuevo saldo: ${self.saldo}")


# Creación de objetos
cuenta1 = CuentaBancaria("Ruth Arreaga", "001245", 500)
cuenta2 = CuentaBancaria("Carlos Pérez", "001246", 800)

# Uso de los objetos
print("=== Cuenta 1 ===")
cuenta1.consultar_saldo()
cuenta1.depositar(100)

print("\n=== Cuenta 2 ===")
cuenta2.consultar_saldo()
cuenta2.depositar(200)