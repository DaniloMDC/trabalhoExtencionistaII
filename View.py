import os
import sys
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk


class JanelaPrincipal:
    def __init__(self, controller):
        self.controller = controller
        self.root = Tk()
        self._configurar_janela()
        self._criar_componentes()
        self.root.mainloop()

    def _configurar_janela(self):
        self.root.title("Protótipo Sistema de Cadastro de Alunos")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        self.root.protocol("WM_DELETE_WINDOW", self.fechar_janela)
        self._configurar_estilos()

    def _configurar_estilos(self):
        self.style = ttk.Style()
        self.style.configure('TFrame', background='#f0f0f0')
        self.style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        self.style.configure('Small.TLabel', font=('Arial', 8))
        self.style.configure('Small.TButton', font=('Arial', 9))

        # Configurar ícone da janela (com verificação de arquivo)
        try:
            icon_path = os.path.join(os.path.dirname(__file__), 'assets', 'imagens', 'logo.png')
            if os.path.exists(icon_path):
                self.root.tk.call('wm', 'iconphoto', self.root._w, ImageTk.PhotoImage(file=icon_path))
            else:
                print(f"Aviso: Ícone não encontrado em {icon_path}")
        except Exception as e:
            print(f"Erro ao carregar ícone: {e}")

    def _criar_area_principal(self):
        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(expand=True, fill=BOTH, padx=10, pady=10)

        # Painel de login (sem logo)
        self.painel_login = ttk.Frame(self.main_frame)
        self._criar_formulario_login()

    def _criar_componentes(self):
        self._criar_menu()
        self._criar_area_principal()
        self._criar_rodape()

    def _criar_menu(self):
        menubar = Menu(self.root, tearoff=0)

        main_menu = Menu(menubar, tearoff=0)
        main_menu.add_command(label="Sobre", command=self._mostrar_sobre)
        main_menu.add_command(label="Ajuda", command=self._mostrar_ajuda)
        main_menu.add_command(
            label="Sair",
            command=self.fechar_janela,
            accelerator="Alt+F4"
        )

        menubar.add_cascade(label="Menu", menu=main_menu)
        self.root.config(menu=menubar)
        self.root.bind("<Alt-F4>", lambda e: self.fechar_janela())

    def _mostrar_sobre(self):
        """Janela 'Sobre' personalizada"""
        janela = Toplevel(self.root)
        janela.title("Sobre o Sistema")
        janela.resizable(False, False)

        frame = ttk.Frame(janela, padding=15)
        frame.pack()

        # Cabeçalho
        ttk.Label(frame,
                  text="Protótipo de Sistema de Cadastro de Alunos",
                  style='Header.TLabel').pack(pady=(0, 10))

        # Informações em formato de tabela
        info_frame = ttk.Frame(frame)
        info_frame.pack(pady=5)

        dados = [
            ("Versão:", "1.0"),
            ("Desenvolvedor:", "Danilo Ribeiro"),
            ("RU:", "213657"),
            ("Email:", "daniloribeiro1982@gmail.com"),
            ("Copyright:", "© 2025")
        ]

        for i, (label, valor) in enumerate(dados):
            ttk.Label(info_frame, text=label, style='Small.TLabel').grid(row=i, column=0, sticky='e', padx=5, pady=2)
            ttk.Label(info_frame, text=valor, style='Small.TLabel').grid(row=i, column=1, sticky='w', pady=2)

        # Botão OK
        ttk.Button(frame,
                   text="OK",
                   command=janela.destroy,
                   style='Small.TButton').pack(pady=(15, 5))

        self._centralizar_janela(janela)
        janela.grab_set()

    def _mostrar_ajuda(self):
        """Janela 'Ajuda' personalizada"""
        janela = Toplevel(self.root)
        janela.title("Ajuda do Sistema")
        janela.resizable(False, False)

        frame = ttk.Frame(janela, padding=15)
        frame.pack()

        ttk.Label(frame,
                  text="Ajuda do Sistema",
                  style='Header.TLabel').pack(pady=(0, 10))

        # Conteúdo da ajuda
        topicos = [
            "1. Cadastro de Alunos:",
            "   • Preencha todos os campos obrigatórios",
            "   • Matrícula e Email devem ser únicos",
            "   • Data de nascimento no formato DD/MM/AAAA",
            "",
            "2. Listagem de Alunos:",
            "   • Clique em 'Atualizar' para ver os registros",
            "",
            "Suporte Técnico:",
            "suporte@sistema.com"
        ]

        for topico in topicos:
            ttk.Label(frame,
                      text=topico,
                      style='Small.TLabel',
                      justify=LEFT).pack(anchor='w', pady=1)

        ttk.Button(frame,
                   text="OK",
                   command=janela.destroy,
                   style='Small.TButton').pack(pady=(15, 5))

        self._centralizar_janela(janela)
        janela.grab_set()

    def _centralizar_janela(self, janela):
        """Centraliza uma janela na tela"""
        janela.update_idletasks()
        width = janela.winfo_width()
        height = janela.winfo_height()
        x = (janela.winfo_screenwidth() // 2) - (width // 2)
        y = (janela.winfo_screenheight() // 2) - (height // 2)
        janela.geometry(f'+{x}+{y}')

    def _criar_formulario_login(self):
        self.painel_login.pack(expand=True)

        login_frame = ttk.Frame(self.painel_login)
        login_frame.pack(pady=20)

        ttk.Label(login_frame, text="Acesso ao Sistema", style='Header.TLabel').grid(row=0, columnspan=2, pady=10)

        ttk.Label(login_frame, text="Usuário:").grid(row=1, column=0, sticky=E, pady=5)
        self.usuario_entry = ttk.Entry(login_frame, width=30)
        self.usuario_entry.grid(row=1, column=1, pady=5)
        self.usuario_entry.bind('<Return>', lambda event: self._fazer_login())
        self.usuario_entry.bind('<KP_Enter>', lambda event: self._fazer_login())

        ttk.Label(login_frame, text="Senha:").grid(row=2, column=0, sticky=E, pady=5)
        self.senha_entry = ttk.Entry(login_frame, width=30, show="*")
        self.senha_entry.grid(row=2, column=1, pady=5)
        self.senha_entry.bind('<Return>', lambda event: self._fazer_login())
        self.senha_entry.bind('<KP_Enter>', lambda event: self._fazer_login())

        botoes_frame = ttk.Frame(login_frame)
        botoes_frame.grid(row=3, columnspan=2, pady=10)

        ttk.Button(botoes_frame, text="Entrar", command=self._fazer_login).pack(side=LEFT, padx=5)
        ttk.Button(botoes_frame, text="Cancelar", command=self.fechar_janela).pack(side=LEFT, padx=5)

    def _fazer_login(self):
        usuario = self.usuario_entry.get()
        senha = self.senha_entry.get()

        if self.controller.fazer_login(usuario, senha):
            self.painel_login.pack_forget()
            self.mostrar_painel_principal()
        else:
            self._mostrar_erro("Login", "Usuário ou senha incorretos")

    def _configurar_background(self):
        """Configura a imagem de fundo na tela principal"""
        try:
            bg_path = os.path.join('assets', 'imagens', 'background.png')
            if os.path.exists(bg_path):
                self.bg_image = Image.open(bg_path)
                self.bg_image = self.bg_image.resize((800, 600), Image.LANCZOS)
                self.bg_photo = ImageTk.PhotoImage(self.bg_image)

                self.background_label = Label(self.painel_principal, image=self.bg_photo)
                self.background_label.place(x=0, y=0, relwidth=1, relheight=1)
                self.background_label.lower()
        except Exception as e:
            print(f"Erro ao carregar background: {e}")

    def mostrar_painel_principal(self):
        """Mostra a tela principal após o login com background"""
        self.painel_principal = ttk.Frame(self.main_frame)
        self.painel_principal.pack(expand=True, fill=BOTH)

        # Configura o background
        self._configurar_background()

        # Componentes sobre o background
        ttk.Label(self.painel_principal,
                  text="Bem-vindo ao Protótipo Sistema de Cadastro de Alunos",
                  style='Header.TLabel').pack(pady=20)

        botoes_frame = ttk.Frame(self.painel_principal)
        botoes_frame.pack(pady=20)

        ttk.Button(botoes_frame,
                   text="Cadastrar Novo Aluno",
                   command=self.mostrar_formulario_cadastro).pack(side=LEFT, padx=10)

        ttk.Button(botoes_frame,
                   text="Listar Alunos Cadastrados",
                   command=self.mostrar_lista_alunos).pack(side=LEFT, padx=10)

    def mostrar_formulario_cadastro(self):
        self.janela_cadastro = Toplevel(self.root)
        self.janela_cadastro.title("Cadastro de Aluno")
        self.janela_cadastro.transient(self.root)
        self.janela_cadastro.grab_set()
        self.janela_cadastro.geometry("500x450")

        main_frame = ttk.Frame(self.janela_cadastro, padding=15)
        main_frame.pack(expand=True, fill=BOTH)

        ttk.Label(main_frame, text="Formulário de Cadastro", style='Header.TLabel').pack(pady=(0, 10))

        campos = [
            ("Nome Completo:", "nome"),
            ("Email:", "email"),
            ("Matrícula:", "matricula"),
            ("Data Nascimento:", "data_nascimento"),
            ("Curso:", "curso"),
            ("Telefone:", "telefone")
        ]

        self.entries_cadastro = {}

        for idx, (label, field) in enumerate(campos):
            frame = ttk.Frame(main_frame)
            frame.pack(fill=X, pady=5)

            ttk.Label(frame, text=label, width=15).pack(side=LEFT)

            if field == "data_nascimento":
                entry = ttk.Entry(frame, width=30)
                entry.pack(side=LEFT, expand=True, fill=X)
                entry.bind('<KeyRelease>', lambda e, field=field: self._formatar_data(e, field))
            else:
                entry = ttk.Entry(frame, width=30)
                entry.pack(side=LEFT, expand=True, fill=X)

            self.entries_cadastro[field] = entry

            if field == "data_nascimento":
                ttk.Label(frame, text="(DD/MM/AAAA)", style='Small.TLabel',
                          foreground='gray').pack(side=LEFT, padx=5)

        botoes_frame = ttk.Frame(main_frame)
        botoes_frame.pack(pady=10)

        ttk.Button(botoes_frame,
                   text="Salvar",
                   command=self._salvar_aluno).pack(side=LEFT, padx=5)

        ttk.Button(botoes_frame,
                   text="Cancelar",
                   command=self.janela_cadastro.destroy).pack(side=LEFT, padx=5)

    def _formatar_data(self, event, field):
        """Formata automaticamente o campo de data enquanto o usuário digita"""
        entry = self.entries_cadastro[field]
        texto = entry.get()

        # Remove qualquer formatação anterior
        texto = texto.replace('/', '').replace('-', '')

        if len(texto) > 8:
            texto = texto[:8]

        # Aplica a formatação
        if len(texto) > 4:
            texto = texto[:2] + '/' + texto[2:4] + '/' + texto[4:]
        elif len(texto) > 2:
            texto = texto[:2] + '/' + texto[2:]

        # Atualiza o campo
        entry.delete(0, END)
        entry.insert(0, texto)

        # Posiciona o cursor no final
        entry.icursor(END)

    def _validar_data(self, data_str):
        """Valida se a data está no formato correto"""
        try:
            if len(data_str) != 10 or data_str[2] != '/' or data_str[5] != '/':
                return False

            dia = int(data_str[:2])
            mes = int(data_str[3:5])
            ano = int(data_str[6:])

            # Validações básicas
            if dia < 1 or dia > 31:
                return False
            if mes < 1 or mes > 12:
                return False
            if ano < 1900 or ano > 2100:
                return False

            return True
        except:
            return False

    def _salvar_aluno(self):
        dados = {campo: entry.get() for campo, entry in self.entries_cadastro.items()}

        try:
            # Validação da data de nascimento
            if dados.get('data_nascimento'):
                if not self._validar_data(dados['data_nascimento']):
                    raise ValueError("Data de nascimento inválida. Use o formato DD/MM/AAAA")

            if self.controller.cadastrar_aluno(dados):
                self._mostrar_mensagem("Sucesso", "Aluno cadastrado com sucesso!")
                self.janela_cadastro.destroy()
                self.mostrar_lista_alunos()
        except Exception as e:
            self._mostrar_erro("Erro", str(e))

    def mostrar_lista_alunos(self):
        self.janela_lista = Toplevel(self.root)
        self.janela_lista.title("Lista de Alunos")
        self.janela_lista.geometry("900x400")

        main_frame = ttk.Frame(self.janela_lista)
        main_frame.pack(expand=True, fill=BOTH, padx=10, pady=10)

        toolbar = ttk.Frame(main_frame)
        toolbar.pack(fill=X, pady=5)

        ttk.Button(toolbar,
                   text="Atualizar",
                   command=self._atualizar_lista).pack(side=LEFT, padx=2)

        ttk.Button(toolbar,
                   text="Fechar",
                   command=self.janela_lista.destroy).pack(side=RIGHT, padx=2)

        columns = ("id", "nome", "email", "matricula", "data_nascimento", "curso", "telefone")
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings", selectmode="browse")

        col_widths = {
            "id": 50,
            "nome": 150,
            "email": 180,
            "matricula": 100,
            "data_nascimento": 100,
            "curso": 120,
            "telefone": 100
        }

        for col in columns:
            self.tree.heading(col, text=col.capitalize().replace('_', ' '))
            self.tree.column(col, width=col_widths.get(col, 100))

        scrollbar = ttk.Scrollbar(main_frame, orient=VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)

        self.tree.pack(side=LEFT, expand=True, fill=BOTH)
        scrollbar.pack(side=RIGHT, fill=Y)

        self._atualizar_lista()

    def _atualizar_lista(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        alunos = self.controller.listar_alunos()
        for aluno in alunos:
            self.tree.insert("", END, values=(
                aluno['id'],
                aluno['nome'],
                aluno['email'],
                aluno['matricula'],
                aluno.get('data_nascimento', ''),
                aluno.get('curso', ''),
                aluno.get('telefone', '')
            ))

    def _criar_rodape(self):
        rodape = ttk.Frame(self.root)
        rodape.pack(fill=X, pady=5)

        ttk.Label(rodape,
                  text="Desenvolvido @2025 - Uinter - Extensionista II - Protótipo Sistema de Cadastro de Alunos",
                  style='Small.TLabel').pack()

    def _mostrar_mensagem(self, titulo, mensagem):
        """Exibe mensagem em janela compacta"""
        janela = Toplevel(self.root)
        janela.title(titulo)
        janela.resizable(False, False)

        frame = ttk.Frame(janela, padding=10)
        frame.pack()

        label = ttk.Label(frame, text=mensagem, style='Small.TLabel', wraplength=300)
        label.pack(pady=5)

        btn = ttk.Button(frame, text="OK", command=janela.destroy, style='Small.TButton')
        btn.pack(pady=5)

        self._centralizar_janela(janela)
        janela.grab_set()

    def _mostrar_erro(self, titulo, mensagem):
        """Exibe mensagem de erro em janela compacta"""
        janela = Toplevel(self.root)
        janela.title(titulo)
        janela.resizable(False, False)

        frame = ttk.Frame(janela, padding=10)
        frame.pack()

        icon_label = ttk.Label(frame, text="⚠", font=('Arial', 14))
        icon_label.pack()

        msg_label = ttk.Label(frame, text=mensagem, style='Small.TLabel', wraplength=300)
        msg_label.pack(pady=5)

        btn = ttk.Button(frame, text="OK", command=janela.destroy, style='Small.TButton')
        btn.pack(pady=5)

        self._centralizar_janela(janela)
        janela.grab_set()

    def fechar_janela(self):
        if self._confirmar_acao("Sair", "Deseja realmente sair do sistema?"):
            self.fechar_aplicacao()

    def _confirmar_acao(self, titulo, mensagem):
        """Janela de confirmação compacta"""
        resultado = [False]

        janela = Toplevel(self.root)
        janela.title(titulo)
        janela.resizable(False, False)

        frame = ttk.Frame(janela, padding=10)
        frame.pack()

        label = ttk.Label(frame, text=mensagem, style='Small.TLabel', wraplength=300)
        label.pack(pady=5)

        btn_frame = ttk.Frame(frame)
        btn_frame.pack(pady=5)

        ttk.Button(btn_frame, text="Sim",
                   command=lambda: self._fechar_confirmacao(janela, resultado, True),
                   style='Small.TButton').pack(side=LEFT, padx=5)

        ttk.Button(btn_frame, text="Não",
                   command=lambda: self._fechar_confirmacao(janela, resultado, False),
                   style='Small.TButton').pack(side=LEFT, padx=5)

        self._centralizar_janela(janela)
        janela.grab_set()
        janela.wait_window()

        return resultado[0]

    def _fechar_confirmacao(self, janela, resultado, valor):
        resultado[0] = valor
        janela.destroy()

    def fechar_aplicacao(self):
        self.root.quit()
        self.root.destroy()
        sys.exit(0)
