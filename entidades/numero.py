import random

class Numero:
    
    def __init__(self, premio: int, intento1: int, intento2: int, intento3: int):
        self.premio = premio
        self.intento1 = intento1
        self.intento2 = intento2
        self.intento3 = intento3
        self.ganador = 0
        
    def numero_ganador(self) -> bool:
            numeros = [
                1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25,
                26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
                51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75,
                76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100]
            
            numero_aleatorio = random.choice(numeros)
            
            self.ganador = numero_aleatorio
            
            return self.intento1, self.intento2, self.intento3 == numero_aleatorio
        
    def porcentaje_premio(self) -> int:
        if self.ganador == self.intento1:
            return self.premio 
        elif self.ganador == self.intento2:
            return self.premio * 0.5
        elif self.ganador == self.intento3:
            return self.premio * 0.1
        else:
            return self.premio * 0