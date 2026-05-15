# Arduino Heart Rate Monitor

This project uses an Arduino Uno and Python to collect and graph heart rate data in real time. I wanted to learn more about sensors, serial communication, and how raw data can be processed and visualized using Python.

## What It Does
- Reads heart signal data from a pulse sensor
- Sends the data from Arduino to Python through serial communication
- Stores the readings in a CSV file
- Graphs the signal using Matplotlib
- Estimates BPM by detecting peaks in the data

## Tools Used
- Arduino Uno R3
- Python
- Pandas
- NumPy
- Matplotlib
- PySerial

## Files
- `collect_data.py` → collects and saves sensor data
- `graph_data.py` → graphs the heart signal
- `bpm_calculator.py` → estimates BPM from the data
- `heart_rate.ino` → Arduino code for reading the sensor

## What I Learned
Working on this project helped me understand how hardware and software can work together in real-time systems. I also got more experience with Python data analysis and debugging communication between devices.