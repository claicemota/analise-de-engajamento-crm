from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

# --- CONFIGURAÇÃO ---
app = Flask(__name__)
app.config['SECRET_KEY'] = 'claice-mota-RU: 4687200' 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///abracovirtual.db'
db = SQLAlchemy(app)

# --- MODELOS DO BANCO DE DADOS ---
# Modelo para os Usuários
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    
    # Relação com os check-ins
    checkins = db.relationship('DailyCheckin', backref='user', lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

# Modelo para o Registro Diário de Bem-Estar
class DailyCheckin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    mood = db.Column(db.Integer, nullable=False) # 1 a 5 (ex: 1=Muito mal, 5=Muito bem)
    journal_entry = db.Column(db.Text, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

# --- ROTAS DA APLICAÇÃO ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Verifica se o usuário já existe
        user = User.query.filter_by(username=username).first()
        if user:
            flash('Este nome de usuário já existe. Tente outro.', 'error')
            return redirect(url_for('registro'))
        
        # Cria um novo usuário
        new_user = User(username=username)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()

        flash('Conta criada com sucesso! Faça o login.', 'success')
        return redirect(url_for('login'))

    return render_template('registro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()

        if not user or not user.check_password(password):
            flash('Usuário ou senha inválidos.', 'error')
            return redirect(url_for('login'))
        
        # Armazena o ID do usuário na sessão
        session['user_id'] = user.id
        session['username'] = user.username
        return redirect(url_for('dashboard'))
    
    return render_template('login.html')

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']
    
    # Processa o formulário de check-in diário
    if request.method == 'POST':
        mood = request.form.get('mood')
        journal = request.form.get('journal')
        
        new_checkin = DailyCheckin(mood=int(mood), journal_entry=journal, user_id=user_id)
        db.session.add(new_checkin)
        db.session.commit()
        flash('Seu registro de bem-estar foi salvo!', 'success')
        return redirect(url_for('dashboard'))

    # Pega os registros anteriores do usuário para exibir
    past_checkins = DailyCheckin.query.filter_by(user_id=user_id).order_by(DailyCheckin.timestamp.desc()).all()
    
    return render_template('dashboard.html', username=session['username'], checkins=past_checkins)


@app.route('/logout')
def logout():
    session.clear() # Limpa a sessão
    flash('Você saiu da sua conta.', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Cria o banco de dados se ele não existir
    with app.app_context():
        db.create_all()
    app.run(debug=True) # debug=True é apenas para desenvolvimento