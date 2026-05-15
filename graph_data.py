import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("heart_data.csv")

plt.plot(df['Heart Signal'])

plt.xlabel("Time")
plt.ylabel("Signal")
plt.title("Heart Rate Signal")

plt.show()