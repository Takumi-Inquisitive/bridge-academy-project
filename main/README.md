# Bridge Academy - Online Education Platform

A modern, professional Django-based online education website with comprehensive course management, user authentication, and responsive design.

## 🚀 Features

- **Modern UI/UX**: Clean, professional design with Bootstrap 5 and custom CSS
- **User Management**: Student, instructor, and admin roles with Django Allauth
- **Course System**: Complete course creation, enrollment, and progress tracking
- **Responsive Design**: Mobile-first approach with modern animations
- **Security**: Environment-based configuration with Django security best practices
- **Search & Filtering**: Advanced course search and category filtering
- **Progress Tracking**: Student progress monitoring and analytics
- **Admin Interface**: Comprehensive Django admin for content management

## 🛠️ Technology Stack

- **Backend**: Django 5.2.7
- **Database**: PostgreSQL
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Authentication**: Django Allauth
- **Forms**: Django Crispy Forms with Bootstrap 5
- **Icons**: Font Awesome 6
- **Fonts**: Google Fonts (Inter)

## 📋 Prerequisites

- Python 3.11+
- PostgreSQL 12+
- pip (Python package manager)
- Git

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd bridgeacademy/main
```

### 2. Create Virtual Environment

```bash
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the `main/` directory:

```bash
# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Configuration
DB_NAME=bridgeacademy
DB_USER=bridgeuser
DB_PASSWORD=your-secure-password
DB_HOST=localhost
DB_PORT=5432

# Email Configuration
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### 5. Database Setup

Create PostgreSQL database:

```sql
CREATE DATABASE bridgeacademy;
CREATE USER bridgeuser WITH PASSWORD 'your-secure-password';
GRANT ALL PRIVILEGES ON DATABASE bridgeacademy TO bridgeuser;
```

### 6. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create Superuser

```bash
python manage.py createsuperuser
```

### 8. Collect Static Files

```bash
python manage.py collectstatic
```

### 9. Run Development Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` to see your application.

## 🏗️ Project Structure

```
bridgeacademy/
├── main/
│   ├── config/              # Django settings and configuration
│   ├── core/                # Core app with main views and models
│   ├── courses/             # Course management app
│   ├── accounts/            # User management and profiles
│   ├── templates/           # HTML templates
│   ├── static/              # CSS, JS, and images
│   ├── media/               # User-uploaded files
│   ├── manage.py            # Django management script
│   └── requirements.txt     # Python dependencies
└── env/                     # Virtual environment
```

## 🔧 Configuration

### Django Settings

The main configuration is in `config/settings.py`:

- **Security**: CSRF protection, secure cookies, XSS protection
- **Database**: PostgreSQL with environment variables
- **Static Files**: WhiteNoise for production serving
- **Email**: SMTP configuration for password reset
- **Authentication**: Django Allauth integration

### Environment Variables

Key environment variables:

- `SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode (False for production)
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts
- `DB_*`: Database connection parameters
- `EMAIL_*`: Email configuration

## 👥 User Roles

### Student
- Browse and enroll in courses
- Track learning progress
- Submit assignments
- Rate and review courses

### Instructor
- Create and manage courses
- Upload course content
- Monitor student progress
- Grade assignments

### Administrator
- Manage all users and courses
- Site configuration
- Analytics and reporting
- Content moderation

## 🎨 Customization

### Styling
- **CSS Variables**: Custom properties in `static/css/custom.css`
- **Color Scheme**: Easily modifiable primary/secondary colors
- **Typography**: Google Fonts integration
- **Components**: Bootstrap 5 components with custom styling

### Templates
- **Base Template**: `templates/base.html`
- **Partials**: Reusable components in `templates/partials/`
- **Responsive**: Mobile-first design approach

## 🚀 Deployment

### Production Checklist

1. **Environment Variables**
   - Set `DEBUG=False`
   - Configure production database
   - Set secure `SECRET_KEY`
   - Configure production email

2. **Static Files**
   ```bash
   python manage.py collectstatic
   ```

3. **Database**
   - Run migrations
   - Create production database user

4. **Web Server**
   - Configure Nginx/Apache
   - Set up Gunicorn/uWSGI
   - Configure SSL certificates

### Recommended Production Stack

- **Web Server**: Nginx
- **Application Server**: Gunicorn
- **Database**: PostgreSQL
- **Cache**: Redis (optional)
- **File Storage**: AWS S3 or similar (optional)

## 🔒 Security Features

- **CSRF Protection**: Enabled by default
- **XSS Protection**: Security headers
- **SQL Injection**: ORM protection
- **Password Validation**: Strong password requirements
- **Session Security**: Secure session configuration
- **HTTPS**: SSL/TLS enforcement in production

## 📱 Mobile Responsiveness

- **Bootstrap 5**: Mobile-first framework
- **Custom CSS**: Responsive breakpoints
- **Touch-Friendly**: Mobile-optimized interactions
- **Performance**: Optimized for mobile devices

## 🧪 Testing

Run tests with:

```bash
python manage.py test
```

## 📊 Performance Optimization

- **Database**: Optimized queries with select_related
- **Static Files**: WhiteNoise for efficient serving
- **Caching**: Ready for Redis integration
- **Images**: Optimized image handling

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Support

For support and questions:

- Create an issue in the repository
- Contact: info@bridgeacademy.com
- Documentation: [Add your docs URL]

## 🔄 Updates

Keep your project updated:

```bash
pip install --upgrade -r requirements.txt
python manage.py migrate
python manage.py collectstatic
```

## 📈 Roadmap

- [ ] Video streaming integration
- [ ] Live chat support
- [ ] Advanced analytics dashboard
- [ ] Mobile app development
- [ ] Payment gateway integration
- [ ] Multi-language support

---

**Bridge Academy** - Empowering learners worldwide with quality online education.
