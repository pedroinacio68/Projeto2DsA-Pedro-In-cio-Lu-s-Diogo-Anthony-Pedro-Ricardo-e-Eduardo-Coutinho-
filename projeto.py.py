import tkinter as tk
from tkinter import messagebox

class Pessoa:
    def __init__(self, cpf, nome, nascimento, email):
        self.cpf = cpf
        self.nome = nome
        self.nascimento = nascimento
        self.email = email

    def __str__(self):
        return f"{self.nome} | CPF: {self.cpf} | Nasc: {self.nascimento} | Email: {self.email}"


class SistemaCadastro:
    def __init__(self, root):
        self.root = root
        self.root.title("Cadastro de Pessoas")

        # CENTRALIZAR
        largura = 700
        altura = 350
        screen_w = root.winfo_screenwidth()
        screen_h = root.winfo_screenheight()
        x = (screen_w // 2) - (largura // 2)
        y = (screen_h // 2) - (altura // 2)
        root.geometry(f"{largura}x{altura}+{x}+{y}")

        # CORES (AZUL MODERNO)
        bg_principal = "#0f172a"   # azul escuro
        bg_secundario = "#1e293b"  # azul acinzentado
        azul_destaque = "#3b82f6"  # azul vivo
        texto = "#e2e8f0"          # branco suave

        root.configure(bg=bg_principal)

        self.pessoas = []

        frame = tk.Frame(root, bg=bg_principal)
        frame.place(relx=0.5, rely=0.45, anchor="center")

        tk.Label(frame, text="CPF", fg=texto, bg=bg_principal).grid(row=0, column=0, padx=5, pady=5)
        self.cpf_entry = tk.Entry(frame, bg=bg_secundario, fg=texto, insertbackground="white")
        self.cpf_entry.grid(row=0, column=1)

        tk.Label(frame, text="Nome", fg=texto, bg=bg_principal).grid(row=1, column=0)
        self.nome_entry = tk.Entry(frame, bg=bg_secundario, fg=texto, insertbackground="white")
        self.nome_entry.grid(row=1, column=1)

        tk.Label(frame, text="Data de Nascimento", fg=texto, bg=bg_principal).grid(row=2, column=0)
        self.nasc_entry = tk.Entry(frame, bg=bg_secundario, fg=texto, insertbackground="white")
        self.nasc_entry.grid(row=2, column=1)

        tk.Label(frame, text="Email", fg=texto, bg=bg_principal).grid(row=3, column=0)
        self.email_entry = tk.Entry(frame, bg=bg_secundario, fg=texto, insertbackground="white")
        self.email_entry.grid(row=3, column=1)

        tk.Button(frame, text="Cadastrar", bg=azul_destaque, fg="white",
                  activebackground="#2563eb", command=self.cadastrar).grid(row=4, column=0, pady=10)

        tk.Button(frame, text="Listar", bg="#38bdf8", fg="black",
                  activebackground="#0ea5e9", command=self.listar).grid(row=4, column=1)

        self.lista_box = tk.Listbox(root, width=70, bg=bg_secundario, fg=texto)
        self.lista_box.place(relx=0.5, rely=0.85, anchor="center")

    def cadastrar(self):
        import re
        cpf = self.cpf_entry.get().strip()
        nome = self.nome_entry.get().strip()
        nasc = self.nasc_entry.get().strip()
        email = self.email_entry.get().strip()

        if not cpf.isdigit() or len(cpf) != 11:
            messagebox.showwarning("Erro", "CPF deve ter 11 dígitos.")
            return

        if not email.endswith("@gmail.com"):
            messagebox.showwarning("Erro", "Email deve terminar com @gmail.com")
            return

        if not re.match(r"^\d{4}/\d{2}/\d{2}$", nasc):
            messagebox.showwarning("Erro", "Formato: YYYY/MM/DD")
            return

        from datetime import datetime
        try:
            datetime.strptime(nasc, "%Y/%m/%d")
        except ValueError:
            messagebox.showwarning("Erro", "Data inválida")
            return

        if not nome:
            messagebox.showwarning("Erro", "Nome obrigatório!")
            return

        pessoa = Pessoa(cpf, nome, nasc, email)
        self.pessoas.append(pessoa)

        messagebox.showinfo("Sucesso", "Pessoa cadastrada!")
        self.limpar_campos()

    def listar(self):
        self.lista_box.delete(0, tk.END)
        for p in self.pessoas:
            self.lista_box.insert(tk.END, str(p))

    def limpar_campos(self):
        self.cpf_entry.delete(0, tk.END)
        self.nome_entry.delete(0, tk.END)
        self.nasc_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaCadastro(root)
    root.mainloop()