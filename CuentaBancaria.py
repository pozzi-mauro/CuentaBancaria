#!/usr/bin/env python
# coding: utf-8

# In[1]:


class Tarjeta:
    def __init__(self, num_tarjeta, credito_inicial=200):
        self.num_tarjeta = num_tarjeta
        self.credito_inicial = credito_inicial
        self.credito_restante = credito_inicial
        
    def pagar(self, coste, credito=True):
        """
        Este método se usa para pagar con tarjeta.
        
        Args:
            coste: Coste del producto que se quiere pagar con la tarjeta
            credito: Si vale True intentamos usar el crédito de la tarjeta, si vale False, no usamos el credito
            
        Return:
            Cantidad sobrante de la que deberemos hacernos cargo desde la cuenta bancaria.
        """
        if credito:
            if self.credito_restante >= coste:
                self.credito_restante = self.credito_restante - coste
                return 0
            else:
                extra_a_pagar = coste - self.credito_restante 
                self.credito_restante = 0
                return extra_a_pagar
        else:
            return coste
        
    def amortizar_tarjeta(self, cantidad=None):
        if cantidad is None:
            self.credito_restante = self.credito_inicial
        else:
            self.credito_restante = self.credito_restante + cantidad
            if self.credito_restante > self.credito_inicial:
                self.credito_restante = self.credito_inicial
    def obtener_cantidad_deuda(self):
        return self.credito_inicial - self.credito_restante

    def __str__(self):
        return f"NUM TARJETA: {self.num_tarjeta}\nCRED_INICIAL: {self.credito_inicial}\nCRED_RESTANTE: {self.credito_restante}"


# In[2]:


import random

class CuentaBancaria:
    def __init__(self, iban, saldo=0):
        self.iban = iban
        self.saldo = saldo
        self.tarjetas = {}
        
    def ingresar_dinero(self, cantidad):
        self.saldo = self.saldo + cantidad
        
    def sacar_dinero(self, cantidad):
        if cantidad > self.saldo:
            cantidad = self.saldo
        self.saldo = self.saldo - cantidad
        return cantidad
    
    def realizar_transferencia(self, cantidad, cuenta_a_transferir):
        cantidad = self.sacar_dinero(cantidad)
        cuenta_a_transferir.ingresar_dinero(cantidad)
    
    def agregar_tarjeta(self, nombre_tarjeta, credito_inicial=200):
        num_tarjeta = random.randint(0, 9999999999999999)
        num_tarjeta = str(num_tarjeta).zfill(16)
        nueva_tajeta = Tarjeta(num_tarjeta=num_tarjeta, credito_inicial=credito_inicial)
        self.tarjetas[nombre_tarjeta] = nueva_tajeta
        
    def pagar_con_tarjeta(self, id_tarjeta, importe_a_pagar, credito=True):
        extra_a_pagar = self.tarjetas[id_tarjeta].pagar(coste=importe_a_pagar, credito=credito)
        if extra_a_pagar > self.saldo:
            self.tarjetas[id_tarjeta].amortizar_tarjeta(cantidad=importe_a_pagar)
            return "NO HAY SALDO SUFICIENTE"
        else:
            self.sacar_dinero(extra_a_pagar)
            
    def pagar_deudas_tarjeta(self, id_tarjeta):
        cantidad_deuda = self.tarjetas[id_tarjeta].obtener_cantidad_deuda()
        if cantidad_deuda <= self.saldo:
            self.tarjetas[id_tarjeta].amortizar_tarjeta()
            self.saldo = self.saldo - cantidad_deuda
        else:
            return "NO HAY SALDO SUFICIENTE"
        
    def __str__(self):
        if len(self.tarjetas) == 0:
            return f"IBAN: {self.iban}\nSALDO: {self.saldo}"
        else:
            return f"IBAN: {self.iban}\nSALDO: {self.saldo}\nTARJETAS: {self.tarjetas}"


# In[3]:


cuenta_1 = CuentaBancaria(iban = "ES65564654665654644564", saldo= 20)


# In[4]:


print(cuenta_1)


# In[5]:


cuenta_1.ingresar_dinero(cantidad=300)


# In[6]:


print(cuenta_1)


# In[7]:


cuenta_1.sacar_dinero(cantidad=50)


# In[8]:


print(cuenta_1)


# In[9]:


cuenta_1.sacar_dinero(cantidad=400)


# In[10]:


print(cuenta_1)


# In[11]:


cuenta_1.ingresar_dinero(cantidad=1000)


# In[12]:


cuenta_2 = CuentaBancaria(iban = "ES4665496498465468465", saldo = 900)


# In[13]:


cuenta_1.realizar_transferencia(cantidad=500, cuenta_a_transferir=cuenta_2)


# In[14]:


print(cuenta_2)


# In[15]:


print(cuenta_1)


# In[16]:


cuenta_1.agregar_tarjeta(nombre_tarjeta="visa_oro")
cuenta_1.agregar_tarjeta(nombre_tarjeta="visa_platino")


# In[17]:


print(cuenta_1.tarjetas)


# In[18]:


print(cuenta_1.tarjetas['visa_oro'])


# In[19]:


print(cuenta_1.tarjetas['visa_platino'])


# In[20]:


cuenta_1.pagar_con_tarjeta(id_tarjeta='visa_platino', importe_a_pagar=70)


# In[21]:


print(cuenta_1.tarjetas['visa_platino'])


# In[22]:


cuenta_1.pagar_con_tarjeta(id_tarjeta='visa_platino', importe_a_pagar=300)


# In[23]:


print(cuenta_1.tarjetas['visa_platino'])


# In[24]:


print(cuenta_1)


# In[25]:


cuenta_1.pagar_deudas_tarjeta(id_tarjeta='visa_platino')


# In[26]:


print(cuenta_1)


# In[27]:


print(cuenta_1.tarjetas['visa_platino'])


# In[ ]:




