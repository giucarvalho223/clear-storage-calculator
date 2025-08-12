import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import sys, os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

TABELA_BITRATE = {
    ("CIF", 1): 1536, ("HD1", 1): 1536, ("D1", 1): 2048, ("960H", 1): 2048, ("720P", 1): 4096, ("1080P", 1): 6144,
    ("CIF", 2): 1280, ("HD1", 2): 1280, ("D1", 2): 1792, ("960H", 2): 1792, ("720P", 2): 3072, ("1080P", 2): 4096,
    ("CIF", 3): 1024, ("HD1", 3): 1024, ("D1", 3): 1536, ("960H", 3): 1536, ("720P", 3): 2048, ("1080P", 3): 2048,
    ("CIF", 4): 768,  ("HD1", 4): 768,  ("D1", 4): 1280, ("960H", 4): 1280, ("720P", 4): 1536, ("1080P", 4): 1536,
    ("CIF", 5): 512,  ("HD1", 5): 512,  ("D1", 5): 1024, ("960H", 5): 1024, ("720P", 5): 1024, ("1080P", 5): 1024,
    ("CIF", 6): 380,  ("HD1", 6): 380,  ("D1", 6): 768,  ("960H", 6): 768,  ("720P", 6): 768,  ("1080P", 6): 768,
    ("CIF", 7): 256,  ("HD1", 7): 256,  ("D1", 7): 512,  ("960H", 7): 512,  ("720P", 7): 512,  ("1080P", 7): 512,
    ("CIF", 8): 128,  ("HD1", 8): 128,  ("D1", 8): 384,  ("960H", 8): 384,  ("720P", 8): 384,  ("1080P", 8): 384,
}
RESOLUCOES = ["CIF", "HD1", "D1", "960H", "720P", "1080P"]

def calcular_espaco_gb(duracao_horas, bitrate_kbps):
    return duracao_horas * bitrate_kbps * 3600 / 8 / 1000 / 1024

def on_calcular():
    try:
        resol = resol_combo.get()
        qual = int(qual_spin.get())
        canais = int(canais_spin.get())
        horas = float(horas_spin.get())
        dias = int(dias_spin.get())

        if resol not in RESOLUCOES:
            messagebox.showerror("Erro", "Resolução inválida.")
            return
        if not (1 <= qual <= 8):
            messagebox.showerror("Erro", "Qualidade deve ser entre 1 e 8.")
            return
        if not (1 <= canais <= 12):
            messagebox.showerror("Erro", "Quantidade de canais deve ser entre 1 e 12.")
            return
        if not (0 < horas <= 24):
            messagebox.showerror("Erro", "Horas por dia devem ser entre 0 e 24.")
            return
        if dias < 1:
            messagebox.showerror("Erro", "Dias de retenção deve ser >= 1.")
            return

        bitrate = TABELA_BITRATE.get((resol, qual))
        if bitrate is None:
            messagebox.showerror("Erro", "Combinação resolução/qualidade inválida.")
            return

        espaco_por_camera_gb = calcular_espaco_gb(horas, bitrate)
        espaco_total_gb = espaco_por_camera_gb * canais * dias
        espaco_total_mb = espaco_total_gb * 1024
        espaco_total_tb = espaco_total_gb / 1024

        texto = (
            f"Bitrate selecionado: {bitrate} Kbps\n"
            f"ARMAZENAMENTO TOTAL (MB): {espaco_total_mb:,.2f} MB\n"
            f"ARMAZENAMENTO TOTAL (GB): {espaco_total_gb:,.2f} GB\n"
            f"ARMAZENAMENTO TOTAL (TB): {espaco_total_tb:,.4f} TB"
        )
        resultado_var.set(texto)
    except Exception as e:
        messagebox.showerror("Erro", str(e))

root = tk.Tk()
root.title("Calculadora de Armazenamento CFTV")
root.geometry("520x560")  # altura maior
root.resizable(False, False)

# Imagem de fundo
try:
    fundo_path = resource_path("fundo.png")
    img_fundo = Image.open(fundo_path).resize((520, 560))
    bg_img = ImageTk.PhotoImage(img_fundo)
    background_label = tk.Label(root, image=bg_img)
    background_label.place(x=0, y=0, relwidth=1, relheight=1)
except Exception:
    bg_img = None  # caso dê erro

# Frame principal centralizado
frame = tk.Frame(root, bg="#ffffff")
frame.place(relx=0.5, rely=0.5, anchor="center")

# Logo no topo
try:
    logo_path = resource_path("logo.png")
    img_logo = Image.open(logo_path)
    img_logo.thumbnail((380, 120))
    logo_img = ImageTk.PhotoImage(img_logo)
    logo_label = tk.Label(frame, image=logo_img, bg="#ffffff")
    logo_label.pack(pady=(10, 20))
except Exception:
    logo_label = tk.Label(frame, text="Sua Empresa", font=("Helvetica", 18, "bold"), bg="#ffffff")
    logo_label.pack(pady=(10, 20))

# Centraliza widgets
def centralize_widget(widget):
    widget.pack(anchor="center", pady=5)

ttk.Label(frame, text="Resolução:", background="#ffffff").pack()
resol_combo = ttk.Combobox(frame, values=RESOLUCOES, state="readonly", width=15)
resol_combo.set("1080P")
centralize_widget(resol_combo)

ttk.Label(frame, text="Qualidade (1 = melhor):", background="#ffffff").pack()
qual_spin = tk.Spinbox(frame, from_=1, to=8, width=5)
qual_spin.delete(0, "end")
qual_spin.insert(0, "4")
centralize_widget(qual_spin)

ttk.Label(frame, text="Quantidade de canais (1-12):", background="#ffffff").pack()
canais_spin = tk.Spinbox(frame, from_=1, to=12, width=5)
canais_spin.delete(0, "end")
canais_spin.insert(0, "1")
centralize_widget(canais_spin)

ttk.Label(frame, text="Horas gravadas por dia (0-24):", background="#ffffff").pack()
horas_spin = tk.Spinbox(frame, from_=0, to=24, increment=0.5, width=6)
horas_spin.delete(0, "end")
horas_spin.insert(0, "24")
centralize_widget(horas_spin)

ttk.Label(frame, text="Dias de retenção:", background="#ffffff").pack()
dias_spin = tk.Spinbox(frame, from_=1, to=365, width=6)
dias_spin.delete(0, "end")
dias_spin.insert(0, "30")
centralize_widget(dias_spin)

resultado_var = tk.StringVar()
resultado_label = ttk.Label(frame, textvariable=resultado_var, relief="sunken", anchor="center", justify="center", background="#ffffff", width=50)
resultado_label.pack(pady=15, ipady=10)

btn_calcular = ttk.Button(frame, text="Calcular", command=on_calcular)
btn_calcular.pack(pady=(0, 15))

root.mainloop()
