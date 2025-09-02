import sqlite3
from pathlib import Path
import logging


class AlunoModel:
    def __init__(self):
        self.db_path = Path(__file__).parent / 'data' / 'alunos.db'
        self._setup_logging()
        self._inicializar_banco_dados()

    def _setup_logging(self):
        """Configura o sistema de logs"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            filename='aluno_model.log'
        )
        self.logger = logging.getLogger(__name__)

    def _inicializar_banco_dados(self):
        """Cria o banco de dados e estrutura de tabelas se não existirem"""
        try:
            self.db_path.parent.mkdir(parents=True, exist_ok=True)

            with self._get_connection() as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS alunos (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nome TEXT NOT NULL,
                        email TEXT NOT NULL UNIQUE,
                        matricula TEXT NOT NULL UNIQUE,
                        curso TEXT,
                        telefone TEXT,
                        data_nascimento TEXT,
                        endereco TEXT,
                        data_cadastro TEXT DEFAULT (datetime('now', 'localtime')),
                        ativo INTEGER DEFAULT 1
                    )
                """)
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS usuarios (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        username TEXT UNIQUE NOT NULL,
                        password_hash TEXT NOT NULL,
                        nivel_acesso INTEGER DEFAULT 1,
                        ultimo_login TEXT
                    )
                """)
            self.logger.info("Banco de dados inicializado com sucesso")
        except Exception as e:
            self.logger.error(f"Erro ao inicializar banco de dados: {str(e)}")
            raise

    def _get_connection(self):
        """Retorna uma conexão com o banco de dados"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def cadastrar_aluno(self, aluno_data):
        """Cadastra um novo aluno no sistema"""
        try:
            campos_obrigatorios = ['nome', 'email', 'matricula']
            for campo in campos_obrigatorios:
                if not aluno_data.get(campo):
                    raise ValueError(f"Campo obrigatório faltando: {campo}")

            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO alunos (
                        nome, email, matricula, curso, telefone, 
                        data_nascimento, endereco
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    aluno_data['nome'].strip(),
                    aluno_data['email'].strip().lower(),
                    aluno_data['matricula'].strip(),
                    aluno_data.get('curso', '').strip(),
                    aluno_data.get('telefone', '').strip(),
                    aluno_data.get('data_nascimento', ''),
                    aluno_data.get('endereco', '')
                ))
                conn.commit()
                self.logger.info(f"Aluno cadastrado: {aluno_data['matricula']}")
                return True
        except sqlite3.IntegrityError as e:
            if "UNIQUE constraint failed: alunos.email" in str(e):
                self.logger.warning(f"Email já cadastrado: {aluno_data['email']}")
                raise ValueError("Este email já está cadastrado")
            elif "UNIQUE constraint failed: alunos.matricula" in str(e):
                self.logger.warning(f"Matrícula duplicada: {aluno_data['matricula']}")
                raise ValueError("Esta matrícula já está em uso")
            else:
                self.logger.error(f"Erro de integridade: {str(e)}")
                raise ValueError("Erro ao cadastrar aluno")
        except Exception as e:
            self.logger.error(f"Erro ao cadastrar aluno: {str(e)}")
            raise

    def listar_alunos(self, filtro=None, ativos=True):
        """Lista todos os alunos cadastrados com opção de filtro"""
        try:
            query = "SELECT * FROM alunos WHERE ativo = ?"
            params = [1 if ativos else 0]

            if filtro:
                query += " AND (nome LIKE ? OR matricula LIKE ? OR email LIKE ?)"
                params.extend([f"%{filtro}%"] * 3)

            query += " ORDER BY nome"

            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(query, params)
                return [dict(row) for row in cursor.fetchall()]
        except Exception as e:
            self.logger.error(f"Erro ao listar alunos: {str(e)}")
            raise ValueError("Erro ao buscar lista de alunos")

    def buscar_aluno(self, matricula):
        """Busca um aluno específico por matrícula"""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT * FROM alunos 
                    WHERE matricula = ? AND ativo = 1
                """, (matricula,))
                resultado = cursor.fetchone()
                if resultado:
                    return dict(resultado)
                raise ValueError("Aluno não encontrado")
        except Exception as e:
            self.logger.error(f"Erro ao buscar aluno {matricula}: {str(e)}")
            raise

    def atualizar_aluno(self, matricula, novos_dados):
        """Atualiza os dados de um aluno existente"""
        try:
            if not novos_dados:
                raise ValueError("Nenhum dado fornecido para atualização")

            campos_validos = ['nome', 'email', 'curso', 'telefone', 'data_nascimento', 'endereco']
            campos_atualizar = {}

            for campo in campos_validos:
                if campo in novos_dados:
                    campos_atualizar[campo] = novos_dados[campo].strip() if novos_dados[campo] else None

            if not campos_atualizar:
                raise ValueError("Nenhum campo válido para atualização")

            sets = [f"{campo} = ?" for campo in campos_atualizar]
            valores = list(campos_atualizar.values())
            valores.append(matricula)

            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(f"""
                    UPDATE alunos 
                    SET {', '.join(sets)}
                    WHERE matricula = ? AND ativo = 1
                """, valores)

                if cursor.rowcount == 0:
                    raise ValueError("Aluno não encontrado ou nenhum dado alterado")

                conn.commit()
                self.logger.info(f"Aluno atualizado: {matricula}")
                return True
        except sqlite3.IntegrityError as e:
            if "UNIQUE constraint failed: alunos.email" in str(e):
                raise ValueError("Este email já está cadastrado para outro aluno")
            raise ValueError("Erro de integridade ao atualizar")
        except Exception as e:
            self.logger.error(f"Erro ao atualizar aluno {matricula}: {str(e)}")
            raise

    def remover_aluno(self, matricula, desativar=True):
        """Remove ou desativa um aluno do sistema"""
        try:
            with self._get_connection() as conn:
                cursor = conn.cursor()

                if desativar:
                    # Marca como inativo (remoção lógica)
                    cursor.execute("""
                        UPDATE alunos 
                        SET ativo = 0 
                        WHERE matricula = ? AND ativo = 1
                    """, (matricula,))
                else:
                    # Remoção física do registro
                    cursor.execute("""
                        DELETE FROM alunos 
                        WHERE matricula = ?
                    """, (matricula,))

                if cursor.rowcount == 0:
                    raise ValueError("Aluno não encontrado")

                conn.commit()
                tipo = "desativado" if desativar else "removido"
                self.logger.info(f"Aluno {tipo}: {matricula}")
                return True
        except Exception as e:
            self.logger.error(f"Erro ao remover aluno {matricula}: {str(e)}")
            raise

    def autenticar_usuario(self, username, password):
        """Autentica um usuário no sistema"""
        try:
            # Implementação básica - substituir por hash seguro na prática
            with self._get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT * FROM usuarios 
                    WHERE username = ? AND password_hash = ?
                """, (username, password))  # Na prática, usar bcrypt ou similar

                usuario = cursor.fetchone()
                if usuario:
                    # Atualiza último login
                    cursor.execute("""
                        UPDATE usuarios 
                        SET ultimo_login = datetime('now') 
                        WHERE id = ?
                    """, (usuario['id'],))
                    conn.commit()
                    return dict(usuario)
                return None
        except Exception as e:
            self.logger.error(f"Erro na autenticação: {str(e)}")
            raise ValueError("Erro durante a autenticação")

    def backup_dados(self, destino):
        """Cria um backup do banco de dados"""
        try:
            import shutil
            destino = Path(destino)
            destino.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(self.db_path, destino)
            self.logger.info(f"Backup criado em: {destino}")
            return True
        except Exception as e:
            self.logger.error(f"Erro ao criar backup: {str(e)}")
            raise ValueError("Falha ao criar backup")