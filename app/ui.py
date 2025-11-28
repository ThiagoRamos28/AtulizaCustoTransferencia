# app/ui.py
import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys
from PIL import Image, ImageTk
from app.config import REGRAS_CUSTO, APP_TITLE, APP_FOOTER, APP_SLOGAN
from app.database import OracleManager

# --- FUNÇÃO MÁGICA PARA RECURSOS ---
def resource_path(relative_path):
    """ Obtém o caminho absoluto para o recurso, funciona para dev e para PyInstaller """
    try:
        # PyInstaller cria uma pasta temporária em _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

class MainApp:
    def __init__(self, root):
        self.root = root
        self.db_manager = OracleManager()
        self.setup_ui()

    def setup_ui(self):
        self.root.title(APP_TITLE)
        self.root.geometry("500x550")
        self.root.configure(bg="#f0f2f5")
        self.root.resizable(False, False)

        # --- CABEÇALHO ---
        frame_top = tk.Frame(self.root, bg="#f0f2f5")
        frame_top.pack(pady=20)

        # Usa a função resource_path para encontrar a imagem dentro do EXE ou na pasta
        # Nota: O caminho deve coincidir com o destino definido no --add-data
        caminho_imagem = resource_path(os.path.join("assets", "logo.png"))

        if os.path.exists(caminho_imagem):
            try:
                # Carrega imagem original com Pillow
                pil_img = Image.open(caminho_imagem)
                
                # 1. Define como ÍCONE da Janela (Barra de tarefas)
                icon_photo = ImageTk.PhotoImage(pil_img)
                self.root.iconphoto(False, icon_photo)
                
                # 2. Redimensiona para mostrar no Topo do App
                pil_img.thumbnail((250, 100)) 
                self.logo_img = ImageTk.PhotoImage(pil_img)
                
                tk.Label(frame_top, image=self.logo_img, bg="#f0f2f5").pack(pady=5)
            except Exception as e:
                print(f"Erro imagem: {e}")
        else:
            print(f"Imagem não encontrada em: {caminho_imagem}")

        tk.Label(frame_top, text="Atualização de Custo de Transferência", font=("Segoe UI", 16, "bold"), 
                 bg="#f0f2f5", fg="#333").pack(pady=5)

        # --- CORPO ---
        frame_meio = tk.Frame(self.root, bg="white", padx=20, pady=20, relief="raised")
        frame_meio.pack(pady=10, padx=20, fill="x")

        tk.Label(frame_meio, text="Selecione a Filial de Origem:", bg="white").pack(anchor="w")
        self.combo = ttk.Combobox(frame_meio, values=list(REGRAS_CUSTO.keys()), state="readonly")
        self.combo.pack(fill="x", pady=10)
        self.combo.current(0)

        tk.Button(frame_meio, text="CONFIRMAR ALTERAÇÃO", command=self.acao_atualizar,
                  bg="#007bff", fg="white", font=("Segoe UI", 10, "bold"), relief="flat", cursor="hand2").pack(fill="x", pady=15, ipady=5)

        # --- RODAPÉ ---
        frame_bottom = tk.Frame(self.root, bg="#f0f2f5")
        frame_bottom.pack(side="bottom", fill="x", pady=15)
        tk.Label(frame_bottom, text=APP_FOOTER, font=("Consolas", 9, "bold"), bg="#f0f2f5", fg="#555").pack()
        tk.Label(frame_bottom, text=APP_SLOGAN, font=("Segoe UI", 8, "italic"), bg="#f0f2f5", fg="#888").pack()

    def acao_atualizar(self):
        filial = self.combo.get()
        novo_custo = REGRAS_CUSTO.get(filial)
        if messagebox.askyesno("Confirmação", f"Aplicar regra da {filial}?\nTipo: {novo_custo}"):
            ok, msg = self.db_manager.atualizar_custo(novo_custo)
            if ok: messagebox.showinfo("Sucesso", msg)
            else: messagebox.showerror("Erro", msg)