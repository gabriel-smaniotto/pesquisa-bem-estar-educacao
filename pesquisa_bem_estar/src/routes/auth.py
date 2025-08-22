from flask import Blueprint, request, jsonify, session
from werkzeug.security import check_password_hash, generate_password_hash
from src.models.pesquisa import db, Usuario, Instituicao
import functools

auth_bp = Blueprint('auth', __name__)

def login_required(f):
    """Decorator para rotas que requerem login"""
    @functools.wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Login necessário'}), 401
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorator para rotas que requerem acesso de administrador"""
    @functools.wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Login necessário'}), 401
        
        usuario = Usuario.query.get(session['user_id'])
        if not usuario or usuario.tipo_acesso != 'admin_municipal':
            return jsonify({'error': 'Acesso negado'}), 403
        
        return f(*args, **kwargs)
    return decorated_function

def gestor_required(f):
    """Decorator para rotas que requerem acesso de gestor ou admin"""
    @functools.wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Login necessário'}), 401
        
        usuario = Usuario.query.get(session['user_id'])
        if not usuario or usuario.tipo_acesso not in ['gestor_instituicao', 'admin_municipal']:
            return jsonify({'error': 'Acesso negado'}), 403
        
        return f(*args, **kwargs)
    return decorated_function

@auth_bp.route('/login', methods=['POST'])
def login():
    """Endpoint de login para gestores e administradores"""
    try:
        dados = request.get_json()
        email = dados.get('email')
        senha = dados.get('senha')
        
        if not email or not senha:
            return jsonify({'error': 'Email e senha são obrigatórios'}), 400
        
        usuario = Usuario.query.filter_by(email=email).first()
        
        if usuario and check_password_hash(usuario.senha_hash, senha):
            session['user_id'] = usuario.id
            session['tipo_acesso'] = usuario.tipo_acesso
            session['instituicao_id'] = usuario.instituicao_id
            
            return jsonify({
                'success': True,
                'usuario': {
                    'id': usuario.id,
                    'email': usuario.email,
                    'tipo_acesso': usuario.tipo_acesso,
                    'instituicao_id': usuario.instituicao_id,
                    'instituicao_nome': usuario.instituicao.nome if usuario.instituicao else None
                }
            })
        else:
            return jsonify({'error': 'Credenciais inválidas'}), 401
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    """Endpoint de logout"""
    session.clear()
    return jsonify({'success': True, 'message': 'Logout realizado com sucesso'})

@auth_bp.route('/perfil', methods=['GET'])
@login_required
def perfil():
    """Obtém informações do usuário logado"""
    try:
        usuario = Usuario.query.get(session['user_id'])
        if not usuario:
            return jsonify({'error': 'Usuário não encontrado'}), 404
        
        return jsonify({
            'id': usuario.id,
            'email': usuario.email,
            'tipo_acesso': usuario.tipo_acesso,
            'instituicao_id': usuario.instituicao_id,
            'instituicao_nome': usuario.instituicao.nome if usuario.instituicao else None
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/criar_usuario', methods=['POST'])
def criar_usuario():
    """Cria um novo usuário (temporário para testes)"""
    try:
        dados = request.get_json()
        
        # Verificar se o email já existe
        if Usuario.query.filter_by(email=dados['email']).first():
            return jsonify({'error': 'Email já cadastrado'}), 400
        
        # Criar hash da senha
        senha_hash = generate_password_hash(dados['senha'])
        
        # Criar novo usuário
        novo_usuario = Usuario(
            email=dados['email'],
            senha_hash=senha_hash,
            tipo_acesso=dados['tipo_acesso'],
            instituicao_id=dados.get('instituicao_id')
        )
        
        db.session.add(novo_usuario)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Usuário criado com sucesso',
            'usuario_id': novo_usuario.id
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

