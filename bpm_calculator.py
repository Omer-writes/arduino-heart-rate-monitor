import pandas as pd
import numpy as np

df = pd.read_csv("heart_data.csv")

data = df['Heart Signal']

threshold = np.mean(data) + 20

peaks = 0

for i in range(1, len(data)-1):
    if data[i] > threshold and data[i] > data[i-1] and data[i] > data[i+1]:
        peaks += 1

seconds = 5

bpm = (peaks / seconds) * 60

print("Estimated BPM:", bpm)