from pynput.keyboard import Key, Controller, Listener
from pynput.mouse import Button, Controller as MouseController
import time

# Inicializa el controlador de teclado y ratón
keyboard = Controller()
mouse = MouseController()  
 



# Función para presionar la barra espaciadora  
def presionar_espacio():
    keyboard.press(Key.space) # Presiona la tecla  
    keyboard.release(Key.space) # Suelta la tecla 
    
def shift():
    keyboard.press(Key.shift) # Presiona la tecla
    keyboard.release(Key.shift) # Suelta la tecla
# Función para hacer clic izquierdo
def click_izquierdo():
    mouse.click(Button.left, 1)  # Clic izquierdo una vez 

 
while True:
    #presionar_espacio()
    click_izquierdo()
    #time.sleep(2)  
    #shift()  
    time.sleep(.4)    
       
     
    
         