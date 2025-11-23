import serial 
import time

def getTelem(port, n=0):
    SerialObj = serial.Serial(port)
    SerialObj.baudrate = 115200
    SerialObj.bytesize = 8
    SerialObj.parity  ='N'
    SerialObj.stopbits = 1

    row = [0.0] * n

    for i in range(n):
        entry = SerialObj.readline()
        value = float(entry)
        row[i] = value
   
    SerialObj.close()      # Close the port
    
    return row 


