from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Instituicao(db.Model):
    __tablename__ = 'instituicoes'
    
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(200), nullable=False)
    municipio = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relacionamento com respostas
    respostas = db.relationship('RespostaPesquisa', backref='instituicao_ref', lazy=True)

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha_hash = db.Column(db.String(128), nullable=False)
    tipo_acesso = db.Column(db.String(20), nullable=False)  # 'gestor_instituicao', 'admin_municipal'
    instituicao_id = db.Column(db.Integer, db.ForeignKey('instituicoes.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relacionamento com instituição
    instituicao = db.relationship('Instituicao', backref='gestores', lazy=True)

class RespostaPesquisa(db.Model):
    __tablename__ = 'respostas_pesquisa'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Dados demográficos
    genero = db.Column(db.String(50), nullable=False)
    faixa_etaria = db.Column(db.String(50), nullable=False)
    escolaridade = db.Column(db.String(100), nullable=False)
    tempo_atuacao = db.Column(db.String(50), nullable=False)
    funcao_atual = db.Column(db.String(50), nullable=False)
    
    # Referência à instituição
    instituicao_id = db.Column(db.Integer, db.ForeignKey('instituicoes.id'), nullable=False)
    
    # Dados específicos por função (JSON para flexibilidade)
    respostas_especificas = db.Column(db.Text, nullable=True)  # JSON string
    
    # Metadados
    ip_address = db.Column(db.String(45), nullable=True)
    user_agent = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<RespostaPesquisa {self.id} - {self.funcao_atual}>'

class PerguntaEspecifica(db.Model):
    __tablename__ = 'perguntas_especificas'
    
    id = db.Column(db.Integer, primary_key=True)
    funcao = db.Column(db.String(50), nullable=False)  # 'pedagogica', 'gestao', 'tecnica_apoio'
    pergunta = db.Column(db.Text, nullable=False)
    tipo_resposta = db.Column(db.String(20), nullable=False)  # 'multipla_escolha', 'escala', 'texto'
    opcoes = db.Column(db.Text, nullable=True)  # JSON string com opções
    ordem = db.Column(db.Integer, nullable=False)
    ativa = db.Column(db.Boolean, default=True)
    
    def __repr__(self):
        return f'<PerguntaEspecifica {self.id} - {self.funcao}>'

