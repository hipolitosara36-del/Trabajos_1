class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular     # Público
        self._saldo = saldo        # Protegido (convención, accesible pero no recomendado)
        self.__pin = '1234'        # Privado
        
    def depositar(self, monto):
        self._saldo += monto
        
    def retirar(self, monto, pin):
        if pin == self.__pin:
            if monto <= self._saldo:
                self._saldo -= monto
                print('Retiro exitoso')
            else:
                print('Fondos insuficientes') 
        return f'Saldo actual: {self._saldo}'
    
    def mostrar_saldo(self):
        return f"Saldo actual: {self._saldo}"

cuenta = CuentaBancaria("Ana", 1000)
print(cuenta.titular)    # Público
print(cuenta._saldo)     # Protegido, accesible pero no recomendado
#print(cuenta.__pin)     # Privado → Error
print(cuenta.mostrar_saldo())
cuenta.retirar(200, "1234")

class CuentaBancaria:
    def __init__(self, titular, saldo):
        self.__titular = titular   # Privado
        self.__saldo = saldo       # Privado

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"Depósito exitoso. Saldo actual: {self.__saldo}")
        else:
            print("Error: No se pueden hacer depósitos negativos.")

    def retirar(self, cantidad):
        if cantidad <= 0:
            print("Error: No se pueden hacer retiros negativos.")
        elif cantidad > self.__saldo:
            print("Error: Fondos insuficientes.")
        else:
            self.__saldo -= cantidad
            print(f"Retiro exitoso. Saldo actual: {self.__saldo}")

    def consultar_saldo(self):
        return self.__saldo

    def consultar_titular(self):
        return self.__titular
    
# Ejemplos .....
cuenta = CuentaBancaria("Ana", 1000)

print("Titular:", cuenta.consultar_titular())
print("Saldo inicial:", cuenta.consultar_saldo())

cuenta.depositar(500)
cuenta.depositar(-100)

cuenta.retirar(200)
cuenta.retirar(2000)
cuenta.retirar(-50)

print("Saldo final:", cuenta.consultar_saldo())


