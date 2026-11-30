from tkinter import *
import sqlite3


class App:
    def __init__(self):
        #Criação da Janela Principal
        self.janela = Tk()
        self.janela.title('Inclusão de Alunos')
        self.janela.geometry("540x230")
        self.janela.resizable(width=False, height=False)

        # Input Matrícula
        self.Label1 = Label(self.janela, font='Arial 16 bold', text='Matrícula:')
        self.Label1.place(x=13, y=22, height=30, width=130)
        self.Entry1 = Entry(self.janela, font='Arial 16 bold', foreground='Red')
        self.Entry1.place(x=137, y=21, height=32, width=198)

        # Input Nome do Aluno
        self.Label2 = Label(self.janela, font='Arial 16 bold', text='Nome do Aluno:')
        self.Label2.place(x=13, y=68, height=30, width=194)
        self.Entry2 = Entry(self.janela, font='Arial 16 bold', foreground='Blue')
        self.Entry2.place(x=199, y=69, height=30, width=311)

        # Botão de Inclusão
        self.Button1 = Button(self.janela, font='Arial 12 bold',
                              text='Incluir Aluno no Banco de Dados',
                              command=self.incluir_aluno)
        self.Button1.place(x=22, y=116, height=36, width=488)
        self.Label3 = Label(self.janela, background='Gray', text='')
        self.Label3.place(x=22, y=168, height=35, width=488)

        self.janela.mainloop()

    # Função de Inclusão de Alunos no Banco de Dados
    def incluir_aluno(self):
        matricula = self.Entry1.get().strip()
        aluno = self.Entry2.get().strip()

        # Validação de Campos Obrigatórios
        if not matricula or not aluno:
            self.Label3.config(text='Matrícula e Nome são obrigatórios!')
            return

        # Conexão com o Banco de Dados SQLite
        con = sqlite3.connect('alunos.db')
        sql = con.cursor() # Uso do cursor para executar comandos SQL

        # Criação da Tabela de Registros
        sql.execute("CREATE TABLE IF NOT EXISTS registros "
                    "(matricula TEXT PRIMARY KEY, nome TEXT)")
        
        # Verificação se a matrícula já está cadastrada
        sql.execute("SELECT matricula FROM registros WHERE matricula = ?", (matricula,))

        # Se a matrícula já existir, exibe uma mensagem e retorna
        if sql.fetchone():
            self.Label3.config(text='Matrícula já Cadastrada')
            con.close()
            return

        # Inserção do Aluno no Banco de Dados
        sql.execute("INSERT INTO registros (matricula, nome) VALUES (?, ?)",
                    (matricula, aluno))
        con.commit()

        # Exibição dos Alunos Cadastrados
        sql.execute("SELECT matricula, nome FROM registros")
        print('Alunos cadastrados:')
        for m, n in sql.fetchall():
            print(f'  Matrícula: {m} - Nome: {n}')

        con.close()

        # Atualização da Interface Gráfica
        self.Label3.config(text='Aluno Cadastrado com Sucesso!!!')
        self.Entry1.delete(0, END)
        self.Entry2.delete(0, END)
        self.Entry1.focus_set()


aplicacao = App()