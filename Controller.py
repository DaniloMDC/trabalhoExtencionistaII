from Model import AlunoModel

class Controller:
    def __init__(self):
        self.view = None
        self.model = AlunoModel()
        self.usuario_logado = None

    def set_view(self, view):
        """Define a referência para a View"""
        self.view = view

    def fazer_login(self, usuario, senha):
        """Controla o processo de login"""
        try:
            # Validação básica - substitua por sua lógica real
            if not usuario or not senha:
                raise ValueError("Preencha todos os campos")

            # Exemplo simples de autenticação
            if usuario == "admin" and senha == "admin1234":
                self.usuario_logado = usuario
                return True
            else:
                raise ValueError("Credenciais inválidas")

        except Exception as e:
            if self.view:
                self.view.mostrar_erro("Erro no Login", str(e))
            return False

    def cadastrar_aluno(self, dados_aluno):
        """Controla o cadastro de novos alunos"""
        try:
            # Validação dos dados
            campos_obrigatorios = ['nome', 'email', 'matricula']
            for campo in campos_obrigatorios:
                if not dados_aluno.get(campo):
                    raise ValueError(f"O campo {campo} é obrigatório")

            # Padronização dos dados
            dados_aluno['nome'] = dados_aluno['nome'].strip().title()
            dados_aluno['email'] = dados_aluno['email'].strip().lower()
            dados_aluno['matricula'] = dados_aluno['matricula'].strip()

            # Envia para o Model
            resultado = self.model.cadastrar_aluno(dados_aluno)

            if resultado and self.view:
                self.view.mostrar_mensagem("Sucesso", "Aluno cadastrado com sucesso!")
                return True

        except ValueError as e:
            if self.view:
                self.view.mostrar_erro("Erro no Cadastro", str(e))
        except Exception as e:
            if self.view:
                self.view.mostrar_erro("Erro", f"Ocorreu um erro inesperado: {str(e)}")
        return False

    def listar_alunos(self):
        """Obtém a lista completa de alunos"""
        try:
            alunos = self.model.listar_alunos()
            return alunos
        except Exception as e:
            if self.view:
                self.view.mostrar_erro("Erro", f"Falha ao listar alunos: {str(e)}")
            return []

    def buscar_aluno(self, matricula):
        """Busca um aluno específico por matrícula"""
        try:
            aluno = self.model.buscar_aluno(matricula)
            if not aluno:
                raise ValueError("Aluno não encontrado")
            return aluno
        except Exception as e:
            if self.view:
                self.view.mostrar_erro("Busca", str(e))
            return None

    def atualizar_aluno(self, matricula, novos_dados):
        """Atualiza os dados de um aluno existente"""
        try:
            # Validação básica
            if not novos_dados.get('nome'):
                raise ValueError("O nome é obrigatório")

            # Padronização
            novos_dados['nome'] = novos_dados['nome'].strip().title()
            if 'email' in novos_dados:
                novos_dados['email'] = novos_dados['email'].strip().lower()

            # Envia para o Model
            sucesso = self.model.atualizar_aluno(matricula, novos_dados)

            if sucesso and self.view:
                self.view.mostrar_mensagem("Sucesso", "Dados atualizados com sucesso!")
                return True
            else:
                raise ValueError("Aluno não encontrado")

        except ValueError as e:
            if self.view:
                self.view.mostrar_erro("Erro", str(e))
        except Exception as e:
            if self.view:
                self.view.mostrar_erro("Erro", f"Falha na atualização: {str(e)}")
        return False

    def remover_aluno(self, matricula):
        """Remove um aluno do sistema"""
        try:
            if not matricula:
                raise ValueError("Informe a matrícula")

            # Confirmação antes de remover
            if self.view and not self.view.confirmar_acao("Confirmação",
                                                          f"Tem certeza que deseja remover o aluno {matricula}?"):
                return False

            # Envia para o Model
            sucesso = self.model.remover_aluno(matricula)

            if sucesso and self.view:
                self.view.mostrar_mensagem("Sucesso", "Aluno removido com sucesso!")
                return True
            else:
                raise ValueError("Aluno não encontrado")

        except ValueError as e:
            if self.view:
                self.view.mostrar_erro("Erro", str(e))
        except Exception as e:
            if self.view:
                self.view.mostrar_erro("Erro", f"Falha ao remover: {str(e)}")
        return False

    def ao_fechar(self):
        """Gerencia o fechamento da aplicação"""
        try:
            if self.view and hasattr(self.view, 'confirmar_acao'):
                if self.view.confirmar_acao("Sair", "Deseja realmente sair do sistema?"):
                    self.view.fechar_aplicacao()
            else:
                import sys
                sys.exit(0)
        except Exception as e:
            print(f"Erro ao fechar aplicação: {str(e)}")
            sys.exit(1)
