from pathlib import Path
from datetime import datetime
import tkinter as tk
from tkinter import messagebox

BASE = Path(__file__).resolve().parent
LOG_FILE = BASE / "registros_teclas.txt"


def registrar(event):
    # Este callback só recebe eventos do campo de texto desta janela.
    if event.keysym in ("Shift_L", "Shift_R", "Control_L", "Control_R",
                        "Alt_L", "Alt_R", "Caps_Lock"):
        tecla = f"[{event.keysym}]"
    elif event.keysym == "space":
        tecla = "[ESPAÇO]"
    elif event.keysym == "Return":
        tecla = "[ENTER]"
    elif event.keysym == "BackSpace":
        tecla = "[BACKSPACE]"
    else:
        tecla = event.char or f"[{event.keysym}]"

    with LOG_FILE.open("a", encoding="utf-8") as arquivo:
        arquivo.write(f"{tecla} ")


def encerrar():
    messagebox.showinfo(
        "Sessão encerrada",
        f"Registro salvo em:\n{LOG_FILE}\n\nSomente entradas nesta janela foram registradas."
    )
    janela.destroy()


janela = tk.Tk()
janela.title("Simulador didático de registro de teclas")
janela.geometry("620x320")

tk.Label(
    janela,
    text=("Digite apenas texto fictício no campo abaixo.\n"
          "O programa registra somente as teclas digitadas nesta janela."),
    justify="left",
    wraplength=580
).pack(padx=16, pady=16, anchor="w")

campo = tk.Text(janela, height=7, width=70)
campo.pack(padx=16, pady=8)
campo.bind("<KeyRelease>", registrar)

tk.Button(
    janela, text="Encerrar e salvar", command=encerrar
).pack(pady=12)

campo.focus_set()
janela.mainloop()
