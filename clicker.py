import pyautogui as pa
import time

#time.sleep(4)
#print(pa.position()) #pega a posição do mouse
#print(pa.pixel(531, 575)) #pega a cor do pixel

## coordenadas:
##x=1464, y=20 minimizar
##x=276, y=390 cookie
##x=1299, y=164 vovó
##x=1291, y=392 fábrica
##x=1292, y=474 banco
##x=1299, y=554 templo
##x=1293, y=627 torre
##x=1289, y=709 foguete
##x=1290, y=792 alquimia

pa.click(x=1464, y=20) #minimiza a janela
time.sleep(1.5)
while pa.pixel(531, 575)==(19,19,19):
    pa.click(x=276, y=390) #clica no cookie
    #if pa.pixel(1290,792) == (255, 255, 255):
    #  pa.click(1290,792) # sempre que possivel, compra alquimia
   # if pa.pixel(1289,709) == (255, 255, 255):
     # pa.click(1291,709) # sempre que possivel, compra foguete
    #if pa.pixel(1293,627) == (255, 255, 255):
     # pa.click(1293,627) # sempre que possivel, compra torre
    #if pa.pixel(1299,554) == (255, 255, 255):
     # pa.click(1299,554) # sempre que possivel, compra templo
    #if pa.pixel(1292,474) == (255, 255, 255):
     # pa.click(1292,474) # sempre que possivel, compra banco
    #if pa.pixel(1291,392) == (255, 255, 255):
      #pa.click(1291,392) # sempre que possivel, compra fábrica
    #if pa.pixel(1300,314) == (255, 255, 255):
      #pa.click(1300,314) # sempre que possivel, compra mina
    #if pa.pixel(1293,227) == (255, 255, 255):
      #pa.click(1293,227) # sempre que possivel, compra escavadeira
    #if pa.pixel(1299,164) == (255, 255, 255):
      #pa.click(1299,164) # sempre que possivel, compra vovó



