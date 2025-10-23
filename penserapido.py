import customtkinter as ctk
from PIL import Image
import mysql.connector
import random
from tkinter import messagebox  # Adicione esta linha para caixas de mensagem

def conectar():
    try:
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",  
            database="Pense_rapido_quiz"
        )
    except mysql.connector.Error as err:
        print(f"Erro de conexão: {err}")
        raise  

def clear_screen(janela):
    for widget in janela.winfo_children():
        widget.destroy()

def criar_menu(janela):
    menu_frame = ctk.CTkFrame(janela)
    menu_frame.pack(fill="both", expand=True)
    img = ctk.CTkImage(light_image=Image.open("penserapidomelho.png"), size=(400,200))
    ctk.CTkLabel(menu_frame, text="", image=img).pack(pady=0)
    btn_cadastro = ctk.CTkButton(menu_frame, text="Cadastrar Perguntas", command=lambda: tela_categorias(janela), width=200, height=40)
    btn_cadastro.pack(pady=20)
    btn_play = ctk.CTkButton(menu_frame, text="Iniciar Quiz", command=lambda: tela_categorias_quiz(janela), width=200, height=40)
    btn_play.pack(pady=10)

def tela_categorias_quiz(janela):
    clear_screen(janela)
    frame = ctk.CTkFrame(janela)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text="Escolha a Categoria para o Quiz", font=("Arial", 20, "bold"))
    titulo.pack(pady=30)
    categorias = ["Banco de Dados", "Portugues", "Historia", "Geografia"]

    for cat in categorias:
        btn_cat = ctk.CTkButton(frame, text=cat, command=lambda c=cat: iniciar_quiz(janela, c), width=250)
        btn_cat.pack(pady=10)
    btn_voltar = ctk.CTkButton(frame, text="Voltar", command=lambda: voltar_menu(janela))
    btn_voltar.pack(pady=20)

def iniciar_quiz(janela, categoria):
    categoria_lower = categoria.lower()
    try:
        conn = conectar()
        cursor = conn.cursor()
        query = "SELECT perguntas, resposta FROM perguntas WHERE categorias = %s ORDER BY RAND() LIMIT 10"
        cursor.execute(query, (categoria_lower,))
        perguntas = cursor.fetchall()
        cursor.close()
        conn.close()
        
        if not perguntas:
            messagebox.showwarning("Aviso", f"Nenhuma pergunta encontrada para a categoria '{categoria}'. Cadastre perguntas primeiro!")
            tela_categorias_quiz(janela)
            return
        
        random.shuffle(perguntas)
        mostrar_pergunta(janela, perguntas, 0, categoria)
    except mysql.connector.Error as err:
        messagebox.showerror("Erro", f"Erro ao carregar perguntas: {err}")

def mostrar_pergunta(janela, perguntas, indice, categoria):
    clear_screen(janela)
    frame = ctk.CTkFrame(janela)
    frame.pack(fill="both", expand=True)

    if indice >= len(perguntas):
        titulo = ctk.CTkLabel(frame, text="Quiz Finalizado!", font=("Arial", 20, "bold"))
        titulo.pack(pady=30)
        btn_voltar = ctk.CTkButton(frame, text="Voltar ao Menu", command=lambda: voltar_menu(janela), width=200, height=40)
        btn_voltar.pack(pady=20)
        return

    pergunta, resposta = perguntas[indice]
    
    titulo = ctk.CTkLabel(frame, text=f"Pergunta {indice + 1} de {len(perguntas)} - Categoria {categoria}", font=("Arial", 16, "bold"))
    titulo.pack(pady=10)
    
    lbl_pergunta = ctk.CTkLabel(frame, text=pergunta, font=("Arial", 14))
    lbl_pergunta.pack(pady=20)
    
    lbl_resposta = ctk.CTkLabel(frame, text="", font=("Arial", 14, "bold"))
    lbl_resposta.pack(pady=10)
    
    btn_mostrar = ctk.CTkButton(frame, text="Mostrar Resposta", command=lambda: lbl_resposta.configure(text=f"Resposta: {resposta}"), width=200, height=40)
    btn_mostrar.pack(pady=10)
    
    btn_proxima = ctk.CTkButton(frame, text="Próxima Pergunta", command=lambda: mostrar_pergunta(janela, perguntas, indice + 1, categoria), width=200, height=40)
    btn_proxima.pack(pady=10)
    
    btn_voltar = ctk.CTkButton(frame, text="Voltar ao Menu", command=lambda: voltar_menu(janela), width=200, height=40)
    btn_voltar.pack(pady=20)

def tela_categorias(janela):
    clear_screen(janela)
    frame = ctk.CTkFrame(janela)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text="Escolha a Categoria para Cadastro", font=("Arial", 20, "bold"))
    titulo.pack(pady=30)
    categorias = ["Banco de Dados", "Portugues", "Historia", "Geografia"]

    for cat in categorias:
        btn_cat = ctk.CTkButton(frame, text=cat, command=lambda c=cat: tela_cadastro_perguntas(janela, c), width=250)
        btn_cat.pack(pady=10)
    btn_voltar = ctk.CTkButton(frame, text="Voltar", command=lambda: voltar_menu(janela))
    btn_voltar.pack(pady=20)

def tela_cadastro_perguntas(janela, categorias):
    clear_screen(janela)
    frame = ctk.CTkFrame(janela)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text=f"Cadastrar Pergunta - Categoria {categorias}", font=("Arial", 20, "bold"))
    titulo.pack(pady=10)

    lbl_pergunta = ctk.CTkLabel(frame, text="Pergunta:", font=("Arial", 14, "bold"))
    lbl_pergunta.pack(pady=5)
    pergunta_entry = ctk.CTkEntry(frame, placeholder_text="Digite a pergunta", height=40, width=550)
    pergunta_entry.pack(pady=5)

    lbl_resposta = ctk.CTkLabel(frame, text="Resposta Correta:", font=("Arial", 14, "bold"))
    lbl_resposta.pack(pady=(20, 3))
    resposta_entry = ctk.CTkEntry(frame, placeholder_text="Digite a resposta correta (texto livre)", height=40, width=550)
    resposta_entry.pack(pady=5)

    btn_confirmar = ctk.CTkButton(frame, text="Confirmar e Salvar", command=lambda: salvar_pergunta(categorias, pergunta_entry.get(), resposta_entry.get(), pergunta_entry, resposta_entry, janela), width=200, height=40)
    btn_confirmar.pack(pady=20)

    btn_voltar = ctk.CTkButton(frame, text="Voltar", command=lambda: tela_categorias(janela), width=200, height=40)
    btn_voltar.pack(pady=10)

def salvar_pergunta(categoria, pergunta, resposta, pergunta_entry, resposta_entry, janela):
    if not pergunta.strip() or not resposta.strip():
        messagebox.showwarning("Erro", "Preencha todos os campos!")
        return
    
    categoria = categoria.lower()
    
    print(f"Tentando salvar: Pergunta='{pergunta}', Categoria='{categoria}', Resposta='{resposta}'")
    
    try:
        conn = conectar()
        cursor = conn.cursor()
        query = "INSERT INTO perguntas (perguntas, categorias, resposta) VALUES (%s, %s, %s)"
        cursor.execute(query, (pergunta, categoria, resposta))
        conn.commit()
        cursor.close()
        conn.close()
        messagebox.showinfo("Sucesso", "Pergunta cadastrada com sucesso!")
        pergunta_entry.delete(0, 'end')
        resposta_entry.delete(0, 'end')
        print("Salvamento bem-sucedido!")
        voltar_menu(janela)
    except mysql.connector.Error as err:
        messagebox.showerror("Erro", f"Erro ao salvar no banco: {err}")
        print(f"Erro detalhado: {err}")
    except Exception as e:
        messagebox.showerror("Erro", f"Erro inesperado: {e}")
        print(f"Erro inesperado: {e}")

def voltar_menu(janela):
    clear_screen(janela)
    criar_menu(janela)

if __name__ == "__main__":
    ctk.set_appearance_mode("system")
    ctk.set_default_color_theme("green")
    janela = ctk.CTk()
    janela.title("PenseRapido - Quiz")
    janela.geometry("800x450")
    criar_menu(janela)
    janela.mainloop()

