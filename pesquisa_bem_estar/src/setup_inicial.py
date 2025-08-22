#!/usr/bin/env python3
"""
Script para popular o banco de dados com dados iniciais
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.models.pesquisa import db, Instituicao, Usuario, PerguntaEspecifica
from werkzeug.security import generate_password_hash
import json

def criar_instituicoes():
    """Cria instituições de exemplo"""
    instituicoes = [
        {'nome': 'Escola Municipal João Silva', 'municipio': 'São Paulo'},
        {'nome': 'EMEF Maria Santos', 'municipio': 'São Paulo'},
        {'nome': 'Creche Municipal Pequenos Passos', 'municipio': 'São Paulo'},
        {'nome': 'EMEI Jardim das Flores', 'municipio': 'São Paulo'},
        {'nome': 'Escola Municipal Dom Pedro', 'municipio': 'São Paulo'}
    ]
    
    for inst_data in instituicoes:
        if not Instituicao.query.filter_by(nome=inst_data['nome']).first():
            instituicao = Instituicao(**inst_data)
            db.session.add(instituicao)
    
    db.session.commit()
    print("Instituições criadas com sucesso!")

def criar_usuarios():
    """Cria usuários de exemplo"""
    usuarios = [
        {
            'email': 'admin@educacao.sp.gov.br',
            'senha': 'admin123',
            'tipo_acesso': 'admin_municipal',
            'instituicao_id': None
        },
        {
            'email': 'gestor1@escola.edu.br',
            'senha': 'gestor123',
            'tipo_acesso': 'gestor_instituicao',
            'instituicao_id': 1
        },
        {
            'email': 'gestor2@escola.edu.br',
            'senha': 'gestor123',
            'tipo_acesso': 'gestor_instituicao',
            'instituicao_id': 2
        }
    ]
    
    for user_data in usuarios:
        if not Usuario.query.filter_by(email=user_data['email']).first():
            usuario = Usuario(
                email=user_data['email'],
                senha_hash=generate_password_hash(user_data['senha']),
                tipo_acesso=user_data['tipo_acesso'],
                instituicao_id=user_data['instituicao_id']
            )
            db.session.add(usuario)
    
    db.session.commit()
    print("Usuários criados com sucesso!")

def criar_perguntas_especificas():
    """Cria perguntas específicas para cada função"""
    
    # Perguntas para Função Pedagógica
    perguntas_pedagogica = [
        {
            'pergunta': 'Como você avalia sua carga de trabalho atual?',
            'tipo_resposta': 'multipla_escolha',
            'opcoes': ['Muito baixa', 'Baixa', 'Adequada', 'Alta', 'Muito alta']
        },
        {
            'pergunta': 'Você se sente valorizado(a) pela instituição?',
            'tipo_resposta': 'multipla_escolha',
            'opcoes': ['Sempre', 'Frequentemente', 'Às vezes', 'Raramente', 'Nunca']
        },
        {
            'pergunta': 'Como está seu nível de estresse no trabalho?',
            'tipo_resposta': 'multipla_escolha',
            'opcoes': ['Muito baixo', 'Baixo', 'Moderado', 'Alto', 'Muito alto']
        },
        {
            'pergunta': 'Você tem oportunidades de desenvolvimento profissional?',
            'tipo_resposta': 'multipla_escolha',
            'opcoes': ['Sempre', 'Frequentemente', 'Às vezes', 'Raramente', 'Nunca']
        }
    ]
    
    # Perguntas para Função de Gestão
    perguntas_gestao = [
        {
            'pergunta': 'Como você avalia o apoio da Secretaria de Educação?',
            'tipo_resposta': 'multipla_escolha',
            'opcoes': ['Excelente', 'Bom', 'Regular', 'Ruim', 'Péssimo']
        },
        {
            'pergunta': 'Qual o principal desafio na gestão da sua unidade?',
            'tipo_resposta': 'multipla_escolha',
            'opcoes': ['Recursos financeiros', 'Recursos humanos', 'Infraestrutura', 'Relacionamento com comunidade', 'Questões pedagógicas']
        },
        {
            'pergunta': 'Como está sua satisfação com o trabalho de gestão?',
            'tipo_resposta': 'multipla_escolha',
            'opcoes': ['Muito satisfeito', 'Satisfeito', 'Neutro', 'Insatisfeito', 'Muito insatisfeito']
        }
    ]
    
    # Perguntas para Função Técnica e de Apoio
    perguntas_tecnica = [
        {
            'pergunta': 'Você se sente integrado(a) à equipe escolar?',
            'tipo_resposta': 'multipla_escolha',
            'opcoes': ['Totalmente', 'Bastante', 'Moderadamente', 'Pouco', 'Nada']
        },
        {
            'pergunta': 'Como avalia as condições de trabalho na sua função?',
            'tipo_resposta': 'multipla_escolha',
            'opcoes': ['Excelentes', 'Boas', 'Regulares', 'Ruins', 'Péssimas']
        },
        {
            'pergunta': 'Você recebe treinamento adequado para suas funções?',
            'tipo_resposta': 'multipla_escolha',
            'opcoes': ['Sempre', 'Frequentemente', 'Às vezes', 'Raramente', 'Nunca']
        }
    ]
    
    # Inserir perguntas no banco
    funcoes_perguntas = [
        ('pedagogica', perguntas_pedagogica),
        ('gestao', perguntas_gestao),
        ('tecnica_apoio', perguntas_tecnica)
    ]
    
    for funcao, perguntas in funcoes_perguntas:
        for i, pergunta_data in enumerate(perguntas, 1):
            if not PerguntaEspecifica.query.filter_by(
                funcao=funcao, 
                pergunta=pergunta_data['pergunta']
            ).first():
                pergunta = PerguntaEspecifica(
                    funcao=funcao,
                    pergunta=pergunta_data['pergunta'],
                    tipo_resposta=pergunta_data['tipo_resposta'],
                    opcoes=json.dumps(pergunta_data['opcoes']),
                    ordem=i,
                    ativa=True
                )
                db.session.add(pergunta)
    
    db.session.commit()
    print("Perguntas específicas criadas com sucesso!")

def main():
    """Função principal para executar o setup"""
    from flask import Flask
    
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    db.init_app(app)
    
    with app.app_context():
        # Criar todas as tabelas
        db.create_all()
        
        # Popular dados iniciais
        criar_instituicoes()
        criar_usuarios()
        criar_perguntas_especificas()
        
        print("\n=== Setup inicial concluído! ===")
        print("Usuários criados:")
        print("- Admin Municipal: admin@educacao.sp.gov.br / admin123")
        print("- Gestor 1: gestor1@escola.edu.br / gestor123")
        print("- Gestor 2: gestor2@escola.edu.br / gestor123")

if __name__ == '__main__':
    main()

