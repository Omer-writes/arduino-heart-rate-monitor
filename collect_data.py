import serial
import pandas as pd

arduino = serial.Serial('COM3', 9600)

data = []

for i in range(500):
    line = arduino.readline().decode().strip()

    try:
        value = int(line)
        data.append(value)
    except:
        pass

df = pd.DataFrame(data, columns=['Heart Signal'])

df.to_csv("heart_data.csv", index=False)

print("Data collection complete.")