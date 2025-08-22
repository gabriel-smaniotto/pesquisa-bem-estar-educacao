from flask import Blueprint, request, jsonify, session
from src.models.pesquisa import db, RespostaPesquisa, Instituicao, PerguntaEspecifica
import json
from datetime import datetime

pesquisa_bp = Blueprint('pesquisa', __name__)

@pesquisa_bp.route('/instituicoes', methods=['GET'])
def listar_instituicoes():
    """Lista todas as instituições disponíveis"""
    try:
        instituicoes = Instituicao.query.all()
        return jsonify([{
            'id': inst.id,
            'nome': inst.nome,
            'municipio': inst.municipio
        } for inst in instituicoes])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@pesquisa_bp.route('/perguntas/<funcao>', methods=['GET'])
def obter_perguntas_especificas(funcao):
    """Obtém perguntas específicas para uma função"""
    try:
        perguntas = PerguntaEspecifica.query.filter_by(
            funcao=funcao, 
            ativa=True
        ).order_by(PerguntaEspecifica.ordem).all()
        
        return jsonify([{
            'id': p.id,
            'pergunta': p.pergunta,
            'tipo_resposta': p.tipo_resposta,
            'opcoes': json.loads(p.opcoes) if p.opcoes else None,
            'ordem': p.ordem
        } for p in perguntas])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@pesquisa_bp.route('/responder', methods=['POST'])
def salvar_resposta():
    """Salva uma resposta completa do questionário"""
    try:
        dados = request.get_json()
        
        # Validar dados obrigatórios
        campos_obrigatorios = ['genero', 'faixa_etaria', 'escolaridade', 'tempo_atuacao', 'funcao_atual', 'instituicao_id']
        for campo in campos_obrigatorios:
            if campo not in dados:
                return jsonify({'error': f'Campo obrigatório: {campo}'}), 400
        
        # Verificar se a instituição existe
        instituicao = Instituicao.query.get(dados['instituicao_id'])
        if not instituicao:
            return jsonify({'error': 'Instituição não encontrada'}), 400
        
        # Criar nova resposta
        nova_resposta = RespostaPesquisa(
            genero=dados['genero'],
            faixa_etaria=dados['faixa_etaria'],
            escolaridade=dados['escolaridade'],
            tempo_atuacao=dados['tempo_atuacao'],
            funcao_atual=dados['funcao_atual'],
            instituicao_id=dados['instituicao_id'],
            respostas_especificas=json.dumps(dados.get('respostas_especificas', {})),
            ip_address=request.remote_addr,
            user_agent=request.headers.get('User-Agent')
        )
        
        db.session.add(nova_resposta)
        db.session.commit()
        
        # Gerar resultado individual
        resultado = gerar_resultado_individual(nova_resposta)
        
        return jsonify({
            'success': True,
            'resposta_id': nova_resposta.id,
            'resultado': resultado
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

def gerar_resultado_individual(resposta):
    """Gera resultado individual para o usuário que respondeu"""
    try:
        # Análise básica dos dados demográficos
        resultado = {
            'perfil': {
                'genero': resposta.genero,
                'faixa_etaria': resposta.faixa_etaria,
                'escolaridade': resposta.escolaridade,
                'tempo_atuacao': resposta.tempo_atuacao,
                'funcao': resposta.funcao_atual
            },
            'instituicao': resposta.instituicao_ref.nome,
            'data_resposta': resposta.created_at.strftime('%d/%m/%Y %H:%M'),
            'mensagem': 'Obrigado por participar da pesquisa sobre bem-estar dos trabalhadores da educação!'
        }
        
        # Adicionar análise das respostas específicas se existirem
        if resposta.respostas_especificas:
            respostas_esp = json.loads(resposta.respostas_especificas)
            resultado['respostas_detalhadas'] = respostas_esp
        
        return resultado
        
    except Exception as e:
        return {'error': f'Erro ao gerar resultado: {str(e)}'}

@pesquisa_bp.route('/resultado/<int:resposta_id>', methods=['GET'])
def obter_resultado_individual(resposta_id):
    """Obtém o resultado individual de uma resposta específica"""
    try:
        resposta = RespostaPesquisa.query.get(resposta_id)
        if not resposta:
            return jsonify({'error': 'Resposta não encontrada'}), 404
        
        resultado = gerar_resultado_individual(resposta)
        return jsonify(resultado)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@pesquisa_bp.route('/estatisticas/geral', methods=['GET'])
def estatisticas_gerais():
    """Estatísticas gerais para administradores municipais"""
    try:
        total_respostas = RespostaPesquisa.query.count()
        
        # Distribuição por gênero
        generos = db.session.query(
            RespostaPesquisa.genero,
            db.func.count(RespostaPesquisa.id)
        ).group_by(RespostaPesquisa.genero).all()
        
        # Distribuição por função
        funcoes = db.session.query(
            RespostaPesquisa.funcao_atual,
            db.func.count(RespostaPesquisa.id)
        ).group_by(RespostaPesquisa.funcao_atual).all()
        
        # Distribuição por instituição
        instituicoes = db.session.query(
            Instituicao.nome,
            db.func.count(RespostaPesquisa.id)
        ).join(RespostaPesquisa).group_by(Instituicao.nome).all()
        
        return jsonify({
            'total_respostas': total_respostas,
            'distribuicao_genero': dict(generos),
            'distribuicao_funcao': dict(funcoes),
            'distribuicao_instituicao': dict(instituicoes)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@pesquisa_bp.route('/estatisticas/instituicao/<int:instituicao_id>', methods=['GET'])
def estatisticas_instituicao(instituicao_id):
    """Estatísticas específicas de uma instituição"""
    try:
        instituicao = Instituicao.query.get(instituicao_id)
        if not instituicao:
            return jsonify({'error': 'Instituição não encontrada'}), 404
        
        respostas = RespostaPesquisa.query.filter_by(instituicao_id=instituicao_id)
        total_respostas = respostas.count()
        
        # Distribuição por gênero na instituição
        generos = respostas.with_entities(
            RespostaPesquisa.genero,
            db.func.count(RespostaPesquisa.id)
        ).group_by(RespostaPesquisa.genero).all()
        
        # Distribuição por função na instituição
        funcoes = respostas.with_entities(
            RespostaPesquisa.funcao_atual,
            db.func.count(RespostaPesquisa.id)
        ).group_by(RespostaPesquisa.funcao_atual).all()
        
        return jsonify({
            'instituicao': instituicao.nome,
            'total_respostas': total_respostas,
            'distribuicao_genero': dict(generos),
            'distribuicao_funcao': dict(funcoes)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

