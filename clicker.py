import pyautogui as pa
import time

#time.sleep(4)
#print(pa.position())
#pa.click(531, 575)
#print(pa.pixel(531, 575))
##print(pa.pixel(1291, 392))
##x=1464, y=20 minimizar
##x=276, y=390 cookie
##1299,164 vovó
##1291,392 fábrica
##1292,474 banco
##1299,554 templo
##1293,627 torre
##1289,709 foguete
##1290,792 alquimia

pa.click(x=1464, y=20)
time.sleep(1.5)
while pa.pixel(531, 575)==(19,19,19):
    pa.click(x=276, y=390)
    #if pa.pixel(1290,792) == (255, 255, 255):
    #  pa.click(1290,792)
   # if pa.pixel(1289,709) == (255, 255, 255):
     # pa.click(1291,709)
    #if pa.pixel(1293,627) == (255, 255, 255):
     # pa.click(1293,627)
    #if pa.pixel(1299,554) == (255, 255, 255):
     # pa.click(1299,554)
    #if pa.pixel(1292,474) == (255, 255, 255):
     # pa.click(1292,474)
    #if pa.pixel(1291,392) == (255, 255, 255):
      #pa.click(1291,392)
    #if pa.pixel(1300,314) == (255, 255, 255):
      #pa.click(1300,314)
    #if pa.pixel(1293,227) == (255, 255, 255):
      #pa.click(1293,227)
    #if pa.pixel(1299,164) == (255, 255, 255):
      #pa.click(1299,164)



