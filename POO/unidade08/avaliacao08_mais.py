from tkinter import *
import sqlite3


class InclusaoAlunos(Tk):

    def __init__(self):
        super().__init__()
        self.title("Inclusão de Alunos")
        self.geometry("620x330")
        self.resizable(False, False)
        self.configure(bg="#eeeeee")

        # Rodapé
        self.rodape = Frame(self, bg="lightgray", bd=1, relief="solid")
        self.rodape.pack(fill="x", side="bottom")

        self.var_situacao = StringVar(value="Situação: Aguardando consulta...")
        Label(self.rodape, textvariable=self.var_situacao, bg="blue", fg="white",
              font=("Tahoma", 9, "bold"), anchor="w", padx=10, pady=5).pack(fill="x")

        # Entrada Matrícula
        frame_matricula = Frame(self, bg="#d9d9d9")
        frame_matricula.pack(fill="x", padx=10, pady=4)
        Label(frame_matricula, text="Matrícula:", bg="#d9d9d9",
              font=("Tahoma", 9)).pack(side="left")

        self.entry_matricula = Entry(frame_matricula, font=("Tahoma", 10), width=24)
        self.entry_matricula.pack(side="left", padx=6)
        self.entry_matricula.bind("<Return>", lambda e: self.entry_aluno.focus_set())

        # Entrada Aluno
        frame_aluno = Frame(self, bg="#d9d9d9")
        frame_aluno.pack(fill="x", padx=10, pady=4)
        Label(frame_aluno, text="Nome do Aluno:", bg="#d9d9d9",
              font=("Tahoma", 9)).pack(side="left")

        self.entry_aluno = Entry(frame_aluno, font=("Tahoma", 10), width=24)
        self.entry_aluno.pack(side="left", padx=6)
        self.entry_aluno.bind("<Return>", lambda e: self.incluir_aluno())

        # Botão
        self.btn_incluir = Button(self, text="Incluir Aluno no Banco de Dados",
                                  command=self.incluir_aluno,
                                  font=("Tahoma", 10, "bold"), bg="#1a73e8", fg="white",
                                  activebackground="#1666cc", activeforeground="white",
                                  relief="raised", cursor="hand2", bd=2, padx=12, pady=3)
        self.btn_incluir.pack(pady=8)

    def incluir_aluno(self):
        matricula = self.entry_matricula.get().strip()
        aluno = self.entry_aluno.get().strip()

        if not matricula or not aluno:
            self.var_situacao.set("Situação: Matrícula e Nome do Aluno são obrigatórios!")
            return

        self.var_situacao.set("Situação: Incluindo aluno...")
        self.update_idletasks()

        con = sqlite3.connect("alunos.db")
        sql = con.cursor()

        sql.execute("""
            CREATE TABLE IF NOT EXISTS registros (
                matricula TEXT PRIMARY KEY,
                nome TEXT NOT NULL
            )
        """)

        sql.execute("SELECT matricula FROM registros WHERE matricula = ?", (matricula,))
        existe = sql.fetchone()

        if existe:
            self.var_situacao.set("Situação: Matrícula já Cadastrada")
            con.close()
            return

        sql.execute("INSERT INTO registros (matricula, nome) VALUES (?, ?)",
                    (matricula, aluno))
        con.commit()

        # lista todos os alunos no console (fora da interface)
        sql.execute("SELECT matricula, nome FROM registros")
        print("Alunos cadastrados:")
        for m, n in sql.fetchall():
            print(f"  Matrícula: {m} - Nome: {n}")

        con.close()

        self.var_situacao.set("Situação: Aluno Cadastrado com Sucesso!!!")
        self.entry_matricula.delete(0, END)
        self.entry_aluno.delete(0, END)
        self.entry_matricula.focus_set()


if __name__ == "__main__":
    app = InclusaoAlunos()
    app.mainloop()