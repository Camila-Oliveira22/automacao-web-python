import tkinter as tk
from main import automatizar
import threading
from pathlib import Path

pasta = Path(__file__).resolve().parent
arquivo = pasta / "demo.html"
endereco = arquivo.as_uri()

print(arquivo)


janela = tk.Tk()
evento_login = threading.Event()
evento_parar = threading.Event()

janela.title("Automação Web com Python")
janela.geometry("500x350")

texto = tk.Label(janela, text="Automação Web com Python ", font= ("Arial", 22, "bold" ), fg="blue")
texto.pack(pady=20)

texto_link = tk.Label(janela, text="Insira o endereço da página", font=("Arial" , 12, "normal" ),fg="black" )
texto_link.pack(pady=10)

campo_link = tk.Entry(janela, width=50 )
campo_link.pack(pady=10)
campo_link.insert(0, endereco)

def iniciar():
    
    link = campo_link.get()
    print(link)
    if link == "":
        status.config(text="Insira o endereço da página ", fg= "red")

    elif link.startswith("file:///"):
        evento_login.clear()
        evento_parar.clear()
        status.config(text="Iniciando a Automação...", fg="green")
        tarefa = threading.Thread(target=automatizar, args=(link, evento_login, evento_parar))
        botao_iniciar.config(state="disabled")
        tarefa.start()
        verificar(tarefa)

    else:
        status.config(text="Endereço inválido", fg="red")

def confirmar_login():
    evento_login.set()
    status.config(text="Reprodução autorizada", fg="green")

def parar():
    evento_parar.set()
    status.config(text="Encerrando automação...", fg="red")

def verificar(tarefa):
    if tarefa.is_alive() == True:
        janela.after(1000, verificar, tarefa)

    else:
        botao_iniciar.config(state="normal")




botao_iniciar = tk.Button(janela, text="Iniciar", font=("Arial", 12, "normal"), fg="white", bg="green", width=20, command=iniciar )
botao_iniciar.pack(pady=5)

botao_login = tk.Button(janela, text="Iniciar Reprodução", font=("Arial", 12, "normal"), fg="white", bg="blue", width=20, command=confirmar_login )
botao_login.pack(pady=5)

botao_parar = tk.Button(janela, text="Parar", font=("Arial", 12, "normal"), fg="white", bg="red", width=20, command=parar )
botao_parar.pack(pady=5)

status = tk.Label(janela, text="Aguardando inicio...", font=("Arial", 12,), fg="gray")
status.pack(pady=10)



janela.mainloop()



