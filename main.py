import tkinter as tk
from vista.interfaz import InterfazTkinter


def iniciar_aplicacion():
    """Punto de entrada estructurado del sistema."""
    root = tk.Tk()
    InterfazTkinter(root)
    root.mainloop()


if __name__ == "__main__":
    iniciar_aplicacion()
