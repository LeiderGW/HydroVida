import serial
import serial.tools.list_ports
import threading
import tkinter as tk
from tkinter import ttk, scrolledtext

ser = None
reading = False

# 🔍 Buscar puertos disponibles
def get_ports():
    ports = serial.tools.list_ports.comports()
    return [port.device for port in ports]

# 🔌 Conectar al puerto
def connect():
    global ser, reading

    port = port_combo.get()
    baud = int(baud_combo.get())

    try:
        ser = serial.Serial(port, baud, timeout=1)
        reading = True
        log("Conectado a " + port)

        thread = threading.Thread(target=read_serial)
        thread.daemon = True
        thread.start()

    except Exception as e:
        log("Error al conectar: " + str(e))

# 📥 Leer datos
def read_serial():
    global ser, reading

    while reading:
        try:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8').strip()
                if line:
                    log("RX: " + line)
        except:
            log("Error leyendo serial")
            break

# 📝 Mostrar en pantalla
def log(message):
    output.insert(tk.END, message + "\n")
    output.see(tk.END)

# 🔄 Refrescar puertos
def refresh_ports():
    port_combo['values'] = get_ports()

# 🖥️ UI
root = tk.Tk()
root.title("Monitor Serial - micro:bit")
root.geometry("500x400")

frame = ttk.Frame(root, padding=10)
frame.pack(fill="both", expand=True)

# Puerto
ttk.Label(frame, text="Puerto COM:").grid(row=0, column=0, sticky="w")
port_combo = ttk.Combobox(frame, values=get_ports())
port_combo.grid(row=0, column=1)

# Baudrate
ttk.Label(frame, text="Baudrate:").grid(row=1, column=0, sticky="w")
baud_combo = ttk.Combobox(frame, values=[9600, 115200])
baud_combo.set(115200)
baud_combo.grid(row=1, column=1)

# Botones
ttk.Button(frame, text="Conectar", command=connect).grid(row=2, column=0, pady=10)
ttk.Button(frame, text="Refrescar", command=refresh_ports).grid(row=2, column=1)

# Consola
output = scrolledtext.ScrolledText(frame, height=15)
output.grid(row=3, column=0, columnspan=2, pady=10, sticky="nsew")

frame.rowconfigure(3, weight=1)
frame.columnconfigure(1, weight=1)

root.mainloop()