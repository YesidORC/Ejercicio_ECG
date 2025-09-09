import os
import datetime

class Indices:
 #constructor
    def __init__(self,a=0,b=0,c=0,d=0,e=0,f=0):
        #Atributos de la clase
        self.__pot_d = a
        self.__pot_t = b
        self.__pot_a1 = c
        self.__pot_a2 = d
        self.__pot_b = e
        self.__pot_g = f

 #Metodos
    def verPot_D(self):
        return self.__pot_d
    def asignarPot_D(self,p):
        self.__pot_d = p

    def verPot_T(self):
        return self.__pot_t
    def asignarPot_T(self,p):
        self.__pot_t = p

    def verPot_A1(self):
        return self.__pot_a1
    def asignarPot_A1(self,p):
        self.__pot_a1 = p

    def verPot_A2(self):
        return self.__pot_a2
    def asignarPot_A2(self,p):
        self.__pot_a2 = p

    def verPot_B(self):
        return self.__pot_b
    def asignarPot_B(self,p):
        self.__pot_b = p

    def verPot_G(self):
        return self.__pot_g
    def asignarPot_G(self,p):
        self.__pot_g = p

class Visita:
    def __init__(self):
        #Atributos de la clase
        self.__fecha = datetime.datetime.now().strftime("%x")
        self.__registro = ''
        self.__notas = ''
        #La visita tiene una clase indice que se inicializa vacia
        self.__indice = Indices() # SOlo se guarda un objeto tipo Indices

 # Métodos
    def verFecha(self):
        return self.__fecha
    def asignarFecha(self,f):
        self.__fecha = f

    def verRegistro(self):
        return self.__registro
    def asignarRegistro(self,r):
        self.__registro = r

    def verNotas(self):
        return self.__notas
    def asignarNotas(self,n):
        self.__notas = n

    def verIndice(self):
        return self.__indice
    def asignarIndice(self,i):
        self.__indice = i