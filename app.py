from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, date
import os
from functools import wraps
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)

# Database Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    full_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    line_id = db.Column(db.String(50), nullable=True)
    room_number = db.Column(db.String(10), nullable=True)
    profile_image = db.Column(db.String(200), nullable=True)
    user_type = db.Column(db.String(20), default='user')  # user, admin, technician
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    repair_requests = db.relationship('RepairRequest', backref='requester', lazy=True)

class Technician(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    employee_id = db.Column(db.String(20), unique=True, nullable=False)
    specialization = db.Column(db.String(100), nullable=True)
    status = db.Column(db.String(20), default='active')  # active, inactive
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', backref='technician_profile', lazy=True)
    assigned_repairs = db.relationship('RepairRequest', backref='assigned_technician', lazy=True)

class RepairRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    technician_id = db.Column(db.Integer, db.ForeignKey('technician.id'), nullable=True)
    room_number = db.Column(db.String(10), nullable=False)
    repair_type = db.Column(db.String(50), nullable=False)  # plumbing, electrical, furniture, etc.
    description = db.Column(db.Text, nullable=False)
    image_path = db.Column(db.String(200), nullable=True)
    status = db.Column(db.String(20), default='pending')  # pending, assigned, in_progress, completed, cancelled
    priority = db.Column(db.String(10), default='medium')  # low, medium, high, urgent
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    completed_at = db.Column(db.DateTime, nullable=True)
    completion_image = db.Column(db.String(200), nullable=True)
    admin_notes = db.Column(db.Text, nullable=True)

# Decorators for role-based access
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        user = User.query.get(session['user_id'])
        if user.user_type != 'admin':
            flash('คุณไม่มีสิทธิ์เข้าถึงหน้านี้', 'error')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

def technician_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        user = User.query.get(session['user_id'])
        if user.user_type not in ['admin', 'technician']:
            flash('คุณไม่มีสิทธิ์เข้าถึงหน้านี้', 'error')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

# Routes
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.id
            session['user_type'] = user.user_type
            session['user_name'] = user.full_name
            session['user_profile_image'] = user.profile_image
            
            flash('เข้าสู่ระบบสำเร็จ', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('อีเมลหรือรหัสผ่านไม่ถูกต้อง', 'error')
    
    return render_template('auth/login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        full_name = request.form['full_name']
        phone = request.form.get('phone')
        line_id = request.form.get('line_id')
        room_number = request.form.get('room_number')
        
        # Check if user already exists
        if User.query.filter_by(email=email).first():
            flash('อีเมลนี้มีผู้ใช้งานแล้ว', 'error')
            return render_template('auth/register.html')
        
        # Create new user
        user = User(
            email=email,
            password_hash=generate_password_hash(password),
            full_name=full_name,
            phone=phone,
            line_id=line_id,
            room_number=room_number,
            user_type='user'
        )
        
        db.session.add(user)
        db.session.commit()
        
        flash('สมัครสมาชิกสำเร็จ กรุณาเข้าสู่ระบบ', 'success')
        return redirect(url_for('login'))
    
    return render_template('auth/register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('ออกจากระบบแล้ว', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    user = User.query.get(session['user_id'])
    
    if user.user_type == 'admin':
        return redirect(url_for('admin_dashboard'))
    elif user.user_type == 'technician':
        return redirect(url_for('technician_dashboard'))
    else:
        return redirect(url_for('user_dashboard'))

# Admin Routes
@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    # Get statistics for charts
    total_requests = RepairRequest.query.count()
    pending_requests = RepairRequest.query.filter_by(status='pending').count()
    in_progress_requests = RepairRequest.query.filter_by(status='in_progress').count()
    completed_requests = RepairRequest.query.filter_by(status='completed').count()
    
    # Get recent requests
    recent_requests = RepairRequest.query.order_by(RepairRequest.created_at.desc()).limit(10).all()
    
    # Get repair types for pie chart
    repair_types = db.session.query(
        RepairRequest.repair_type,
        db.func.count(RepairRequest.id)
    ).group_by(RepairRequest.repair_type).all()
    
    # Convert to list of dictionaries for JSON serialization
    repair_types_data = [{'type': item[0], 'count': item[1]} for item in repair_types]
    
    return render_template('admin/dashboard.html',
                         total_requests=total_requests,
                         pending_requests=pending_requests,
                         in_progress_requests=in_progress_requests,
                         completed_requests=completed_requests,
                         recent_requests=recent_requests,
                         repair_types=repair_types_data)

@app.route('/admin/repair-requests')
@admin_required
def admin_repair_requests():
    page = request.args.get('page', 1, type=int)
    status_filter = request.args.get('status', '')
    type_filter = request.args.get('type', '')
    
    query = RepairRequest.query
    
    if status_filter:
        query = query.filter_by(status=status_filter)
    if type_filter:
        query = query.filter_by(repair_type=type_filter)
    
    repair_requests = query.options(
        db.joinedload(RepairRequest.assigned_technician).joinedload(Technician.user)
    ).order_by(RepairRequest.created_at.desc()).paginate(
        page=page, per_page=20, error_out=False)
    
    return render_template('admin/repair_requests.html', 
                         repair_requests=repair_requests,
                         status_filter=status_filter,
                         type_filter=type_filter)

@app.route('/admin/technicians')
@admin_required
def admin_technicians():
    technicians = Technician.query.options(db.joinedload(Technician.user)).all()
    return render_template('admin/technicians.html', technicians=technicians)

@app.route('/admin/technicians/add', methods=['GET', 'POST'])
@admin_required
def admin_add_technician():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        full_name = request.form['full_name']
        phone = request.form.get('phone')
        employee_id = request.form['employee_id']
        specialization = request.form.get('specialization')
        
        # Create user account
        user = User(
            email=email,
            password_hash=generate_password_hash(password),
            full_name=full_name,
            phone=phone,
            user_type='technician'
        )
        
        db.session.add(user)
        db.session.flush()  # Get the user ID
        
        # Create technician record
        technician = Technician(
            user_id=user.id,
            employee_id=employee_id,
            specialization=specialization
        )
        
        db.session.add(technician)
        db.session.commit()
        
        flash('เพิ่มช่างซ่อมสำเร็จ', 'success')
        return redirect(url_for('admin_technicians'))
    
    return render_template('admin/add_technician.html')

@app.route('/admin/technicians/edit/<int:technician_id>', methods=['GET', 'POST'])
@admin_required
def admin_edit_technician(technician_id):
    technician = Technician.query.get_or_404(technician_id)
    
    if request.method == 'POST':
        # Update technician data
        technician.employee_id = request.form['employee_id']
        technician.specialization = request.form.get('specialization', '')
        technician.status = request.form['status']
        
        # Update user data
        technician.user.full_name = request.form['full_name']
        technician.user.email = request.form['email']
        technician.user.phone = request.form.get('phone', '')
        technician.user.line_id = request.form.get('line_id', '')
        
        db.session.commit()
        flash('แก้ไขข้อมูลช่างซ่อมสำเร็จ', 'success')
        return redirect(url_for('admin_technicians'))
    
    return render_template('admin/edit_technician.html', technician=technician)

@app.route('/admin/technicians/delete/<int:technician_id>', methods=['POST'])
@admin_required
def admin_delete_technician(technician_id):
    technician = Technician.query.get_or_404(technician_id)
    
    # Check if technician has assigned repairs
    if technician.assigned_repairs:
        flash('ไม่สามารถลบช่างซ่อมที่มีงานมอบหมายได้', 'error')
        return redirect(url_for('admin_technicians'))
    
    # Delete the user account as well
    user = technician.user
    db.session.delete(technician)
    db.session.delete(user)
    db.session.commit()
    
    flash('ลบช่างซ่อมสำเร็จ', 'success')
    return redirect(url_for('admin_technicians'))

@app.route('/admin/assign-repair/<int:repair_id>', methods=['POST'])
@admin_required
def admin_assign_repair(repair_id):
    repair = RepairRequest.query.get_or_404(repair_id)
    technician_id = request.form['technician_id']
    
    repair.technician_id = technician_id
    repair.status = 'assigned'
    repair.updated_at = datetime.utcnow()
    
    db.session.commit()
    
    flash('มอบหมายงานให้ช่างซ่อมสำเร็จ', 'success')
    return redirect(url_for('admin_repair_requests'))

@app.route('/admin/profile', methods=['GET', 'POST'])
@admin_required
def admin_profile():
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        user.full_name = request.form.get('full_name', user.full_name)
        user.phone = request.form.get('phone', user.phone)
        user.email = request.form.get('email', user.email)
        
        # Handle profile image upload
        if 'profile_image' in request.files:
            file = request.files['profile_image']
            if file and file.filename:
                filename = f"admin_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"
                file.save(os.path.join('static/uploads', filename))
                user.profile_image = filename
                
                # Update session
                session['user_profile_image'] = filename
        
        # Update session
        session['user_name'] = user.full_name
        
        db.session.commit()
        flash('อัปเดตโปรไฟล์สำเร็จ', 'success')
        return redirect(url_for('admin_profile'))
    
    return render_template('admin/profile.html', user=user)

# Technician Routes
@app.route('/technician/dashboard')
@technician_required
def technician_dashboard():
    user = User.query.get(session['user_id'])
    technician = Technician.query.filter_by(user_id=user.id).first()
    
    if not technician:
        flash('ไม่พบข้อมูลช่างซ่อม', 'error')
        return redirect(url_for('logout'))
    
    # Get assigned repairs
    assigned_repairs = RepairRequest.query.filter_by(
        technician_id=technician.id
    ).order_by(RepairRequest.created_at.desc()).all()
    
    return render_template('technician/dashboard.html', 
                         technician=technician,
                         user=user,
                         assigned_repairs=assigned_repairs)

@app.route('/technician/update-status/<int:repair_id>', methods=['POST'])
@technician_required
def technician_update_status(repair_id):
    repair = RepairRequest.query.get_or_404(repair_id)
    new_status = request.form['status']
    
    repair.status = new_status
    repair.updated_at = datetime.utcnow()
    
    if new_status == 'completed':
        repair.completed_at = datetime.utcnow()
    
    db.session.commit()
    
    flash('อัปเดตสถานะสำเร็จ', 'success')
    return redirect(url_for('technician_dashboard'))

@app.route('/technician/profile', methods=['GET', 'POST'])
@technician_required
def technician_profile():
    user = User.query.get(session['user_id'])
    technician = Technician.query.filter_by(user_id=user.id).first()
    
    if request.method == 'POST':
        user.full_name = request.form.get('full_name', user.full_name)
        user.phone = request.form.get('phone', user.phone)
        user.line_id = request.form.get('line_id', user.line_id)
        technician.specialization = request.form.get('specialization', technician.specialization)
        
        # Handle profile image upload
        if 'profile_image' in request.files:
            file = request.files['profile_image']
            if file and file.filename:
                filename = f"tech_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"
                file.save(os.path.join('static/uploads', filename))
                user.profile_image = filename
                
                # Update session
                session['user_profile_image'] = filename
        
        # Update session
        session['user_name'] = user.full_name
        
        db.session.commit()
        flash('อัปเดตข้อมูลสำเร็จ', 'success')
        return redirect(url_for('technician_profile'))
    
    return render_template('technician/profile.html', 
                         user=user, 
                         technician=technician)

# User Routes
@app.route('/user/dashboard')
@login_required
def user_dashboard():
    user = User.query.get(session['user_id'])
    
    # Get user's repair requests
    repair_requests = RepairRequest.query.options(
        db.joinedload(RepairRequest.assigned_technician).joinedload(Technician.user)
    ).filter_by(
        user_id=user.id
    ).order_by(RepairRequest.created_at.desc()).all()
    
    return render_template('user/dashboard.html', 
                         user=user,
                         repair_requests=repair_requests)

@app.route('/user/repair-request', methods=['GET', 'POST'])
@login_required
def user_repair_request():
    if request.method == 'POST':
        user = User.query.get(session['user_id'])
        
        repair_type = request.form['repair_type']
        description = request.form['description']
        room_number = request.form['room_number']
        priority = request.form.get('priority', 'medium')
        
        # Handle file upload
        image_path = None
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename:
                filename = f"repair_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"
                file.save(os.path.join('static/uploads', filename))
                image_path = filename
        
        repair_request = RepairRequest(
            user_id=user.id,
            room_number=room_number,
            repair_type=repair_type,
            description=description,
            image_path=image_path,
            priority=priority
        )
        
        db.session.add(repair_request)
        db.session.commit()
        
        flash('แจ้งซ่อมสำเร็จ', 'success')
        return redirect(url_for('user_dashboard'))
    
    user = User.query.get(session['user_id'])
    return render_template('user/repair_request.html', user=user)

@app.route('/user/edit-repair/<int:repair_id>', methods=['GET', 'POST'])
@login_required
def user_edit_repair(repair_id):
    repair_request = RepairRequest.query.get_or_404(repair_id)
    user = User.query.get(session['user_id'])
    
    # ตรวจสอบว่าเป็นเจ้าของการแจ้งซ่อมหรือไม่
    if repair_request.user_id != user.id:
        flash('คุณไม่มีสิทธิ์แก้ไขการแจ้งซ่อมนี้', 'error')
        return redirect(url_for('user_dashboard'))
    
    # ตรวจสอบว่าสามารถแก้ไขได้หรือไม่ (เฉพาะสถานะ pending)
    if repair_request.status != 'pending':
        flash('ไม่สามารถแก้ไขการแจ้งซ่อมที่กำลังดำเนินการหรือเสร็จสิ้นแล้ว', 'error')
        return redirect(url_for('user_dashboard'))
    
    if request.method == 'POST':
        repair_request.repair_type = request.form['repair_type']
        repair_request.description = request.form['description']
        repair_request.room_number = request.form['room_number']
        repair_request.priority = request.form.get('priority', 'medium')
        
        # Handle file upload
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename:
                # ลบรูปเก่า
                if repair_request.image_path:
                    old_image_path = os.path.join('static/uploads', repair_request.image_path)
                    if os.path.exists(old_image_path):
                        os.remove(old_image_path)
                
                # บันทึกรูปใหม่
                filename = f"repair_{repair_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"
                file.save(os.path.join('static/uploads', filename))
                repair_request.image_path = filename
        
        db.session.commit()
        flash('แก้ไขการแจ้งซ่อมสำเร็จ', 'success')
        return redirect(url_for('user_dashboard'))
    
    return render_template('user/edit_repair_request.html', 
                         repair_request=repair_request, 
                         user=user)

@app.route('/user/delete-repair/<int:repair_id>', methods=['POST'])
@login_required
def user_delete_repair(repair_id):
    repair_request = RepairRequest.query.get_or_404(repair_id)
    user = User.query.get(session['user_id'])
    
    # ตรวจสอบว่าเป็นเจ้าของการแจ้งซ่อมหรือไม่
    if repair_request.user_id != user.id:
        flash('คุณไม่มีสิทธิ์ลบการแจ้งซ่อมนี้', 'error')
        return redirect(url_for('user_dashboard'))
    
    # ตรวจสอบว่าสามารถลบได้หรือไม่ (เฉพาะสถานะ pending)
    if repair_request.status != 'pending':
        flash('ไม่สามารถลบการแจ้งซ่อมที่กำลังดำเนินการหรือเสร็จสิ้นแล้ว', 'error')
        return redirect(url_for('user_dashboard'))
    
    # ลบรูปภาพถ้ามี
    if repair_request.image_path:
        image_path = os.path.join('static/uploads', repair_request.image_path)
        if os.path.exists(image_path):
            os.remove(image_path)
    
    db.session.delete(repair_request)
    db.session.commit()
    
    flash('ลบการแจ้งซ่อมสำเร็จ', 'success')
    return redirect(url_for('user_dashboard'))

@app.route('/user/profile', methods=['GET', 'POST'])
@login_required
def user_profile():
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        user.full_name = request.form.get('full_name', user.full_name)
        user.phone = request.form.get('phone', user.phone)
        user.line_id = request.form.get('line_id', user.line_id)
        user.room_number = request.form.get('room_number', user.room_number)
        
        # Handle profile image upload
        if 'profile_image' in request.files:
            file = request.files['profile_image']
            if file and file.filename:
                filename = f"profile_{user.id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"
                file.save(os.path.join('static/uploads', filename))
                user.profile_image = filename
        
        db.session.commit()
        
        # อัปเดต session
        session['user_name'] = user.full_name
        session['user_profile_image'] = user.profile_image
        
        flash('อัปเดตข้อมูลสำเร็จ', 'success')
        return redirect(url_for('user_profile'))
    
    return render_template('user/profile.html', user=user)

# API Routes for Charts
@app.route('/api/repair-stats')
@admin_required
def api_repair_stats():
    # Monthly repair statistics
    monthly_stats = db.session.query(
        db.func.date_format(RepairRequest.created_at, '%Y-%m'),
        db.func.count(RepairRequest.id)
    ).group_by(
        db.func.date_format(RepairRequest.created_at, '%Y-%m')
    ).order_by(
        db.func.date_format(RepairRequest.created_at, '%Y-%m')
    ).all()
    
    return jsonify({
        'monthly': [{'month': stat[0], 'count': stat[1]} for stat in monthly_stats]
    })

@app.route('/api/repair-types')
@admin_required
def api_repair_types():
    repair_types = db.session.query(
        RepairRequest.repair_type,
        db.func.count(RepairRequest.id)
    ).group_by(RepairRequest.repair_type).all()
    
    return jsonify({
        'types': [{'type': stat[0], 'count': stat[1]} for stat in repair_types]
    })

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Create uploads directory
        os.makedirs('static/uploads', exist_ok=True)
        
        # Create default users if not exists
        admin = User.query.filter_by(user_type='admin').first()
        if not admin:
            admin = User(
                email='admin@example.com',
                password_hash=generate_password_hash('admin123'),
                full_name='Administrator',
                user_type='admin'
            )
            db.session.add(admin)
            db.session.commit()
            print("Default admin created: admin@example.com / admin123")
        
        # Create technician user if not exists
        tech_user = User.query.filter_by(user_type='technician').first()
        if not tech_user:
            tech_user = User(
                email='tech@example.com',
                password_hash=generate_password_hash('tech123'),
                full_name='สมชาย ใจดี',
                phone='0811111111',
                line_id='tech_line',
                room_number='TECH',
                user_type='technician'
            )
            db.session.add(tech_user)
            db.session.flush()  # Get the user ID
            
            # Create technician record
            technician = Technician(
                user_id=tech_user.id,
                employee_id='TECH001',
                specialization='ไฟฟ้า',
                status='active'
            )
            db.session.add(technician)
            db.session.commit()
            print("Default technician created: tech@example.com / tech123")
        
        # Create regular user if not exists
        regular_user = User.query.filter_by(user_type='user').first()
        if not regular_user:
            regular_user = User(
                email='user@example.com',
                password_hash=generate_password_hash('user123'),
                full_name='สมหมาย ดีใจ',
                phone='0844444444',
                line_id='user_line',
                room_number='101',
                user_type='user'
            )
            db.session.add(regular_user)
            db.session.commit()
            print("Default user created: user@example.com / user123")
    
    app.run(debug=True)
