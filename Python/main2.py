from pynput.keyboard import Key, Controller
import time

keyboard = Controller()

print("Presionando la barra espaciadora en 3 segundos...")
time.sleep(3)
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         
while True:# Presionar y soltar la barra espaciadora
    keyboard.press(' ')
    keyboard.release(' ')
    print("¡Espacio presionado!")