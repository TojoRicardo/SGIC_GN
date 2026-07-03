# SGIC - Système de Gestion Intelligente Criminelle

**Intelligent Criminal Management System** for the Gendarmerie Nationale

## 📋 Description

SGIC is a comprehensive Django-based backend system for managing criminal records, investigations, evidence, and biometric data. It includes advanced features like facial recognition, AI-powered analysis, and comprehensive reporting.

## 🏗️ Project Structure

```
backend/
├── 📂 config/                    # Django configuration
├── 📂 authentication/            # 🔐 User management and roles
├── 📂 criminal/                  # 👮 Criminal records management
├── 📂 investigation/             # 🔍 Investigation and case management
├── 📂 evidence/                  # 🧾 Evidence and scientific reports
├── 📂 biometrics/                # 🧬 Biometric data and facial recognition
├── 📂 ai_integration/            # 🤖 AI analysis and predictions
├── 📂 reports/                   # 📊 Reports and statistics
├── 📂 audit/                     # 🧾 Audit trails and logging
├── 📂 notifications/             # 🔔 Notification system
├── 📂 core/                      # 🧩 Global utilities
├── 📂 media/                     # 📷 Uploaded files
├── 📂 static/                    # 🎨 Static assets
├── 📂 templates/                 # 🧱 HTML templates
├── 📂 locale/                    # 🌍 Translations
├── 📂 fixtures/                  # 🧪 Initial data
├── 📄 manage.py                  # Django management script
├── 📄 requirements.txt           # Python dependencies
├── 📄 .env.example               # Environment variables template
└── 📄 Dockerfile                 # Docker configuration
```

## 🚀 Getting Started

### Prerequisites

- Python 3.11+
- PostgreSQL 14+
- Redis (for Celery)
- Virtual environment tool (venv or virtualenv)

### Installation

1. **Clone the repository**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Create PostgreSQL database**
   ```sql
   CREATE DATABASE sgic_db;
   CREATE USER sgic_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE sgic_db TO sgic_user;
   ```

6. **Run migrations**
   ```bash
   python manage.py migrate
   ```

7. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

8. **Load initial data (optional)**
   ```bash
   python manage.py loaddata fixtures/roles.json
   ```

9. **Run development server**
   ```bash
   python manage.py runserver
   ```

The API will be available at `http://localhost:8000/`

## 📚 API Documentation

Once the server is running, access the API documentation:

- **Swagger UI**: http://localhost:8000/api/docs/
- **ReDoc**: http://localhost:8000/api/redoc/
- **Admin Panel**: http://localhost:8000/admin/

## 🔑 API Endpoints

### Authentication
- `POST /api/auth/login/` - User login
- `GET /api/auth/users/me/` - Get current user
- `POST /api/auth/users/` - Create user

### Criminals
- `GET /api/criminals/criminals/` - List criminals
- `POST /api/criminals/criminals/` - Create criminal
- `GET /api/criminals/criminals/{id}/` - Get criminal details
- `GET /api/criminals/criminals/recherches/` - List wanted criminals

### Investigations
- `GET /api/investigations/enquetes/` - List investigations
- `POST /api/investigations/enquetes/` - Create investigation
- `GET /api/investigations/enquetes/mes_enquetes/` - My investigations
- `POST /api/investigations/enquetes/{id}/cloturer/` - Close investigation

### Evidence
- `GET /api/evidence/preuves/` - List evidence
- `POST /api/evidence/preuves/` - Create evidence
- `GET /api/evidence/rapports/` - List scientific reports

### Biometrics
- `GET /api/biometrics/empreintes/` - List fingerprints
- `POST /api/biometrics/photos/` - Upload photo
- `POST /api/biometrics/reconnaissances/` - Facial recognition

### Reports
- `GET /api/reports/rapports/` - List reports
- `POST /api/reports/rapports/generer/` - Generate report
- `GET /api/reports/statistiques/dashboard/` - Dashboard statistics

## 🐳 Docker Deployment

Build and run with Docker:

```bash
# Build image
docker build -t sgic-backend .

# Run container
docker run -p 8000:8000 --env-file .env sgic-backend
```

Or use Docker Compose (create docker-compose.yml):

```bash
docker-compose up -d
```

## 🔐 Security

- All API endpoints require authentication (except login)
- Role-based access control (RBAC)
- Audit logging for all actions
- PostgreSQL for secure data storage
- Environment-based configuration
- CORS configuration for frontend

## 🧪 Testing

Run tests:

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test authentication

# Run with pytest
pytest

# Run with coverage
pytest --cov=.
```

## 📊 Database Models

### Key Models
- **User**: Extended user model with roles and gendarmerie affiliation
- **Criminal**: Criminal records with biometric data
- **Enquete**: Investigation cases
- **Preuve**: Evidence management
- **PhotoCriminelle**: Criminal photos with facial encoding
- **AuditTrail**: System audit logs

## 🤖 AI Features

- Facial recognition (DeepFace/face_recognition)
- Pattern detection in criminal activities
- Predictive analytics for recidivism
- Anomaly detection in investigations

## 📱 Notification System

- In-app notifications
- Email notifications
- SMS alerts (Twilio integration)

## 🔧 Maintenance

### Backup Database
```bash
pg_dump sgic_db > backup.sql
```

### Collect Static Files
```bash
python manage.py collectstatic
```

### Create Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

## 👥 User Roles

- **ADMIN**: Full system access
- **INVESTIGATOR**: Manage investigations and criminals
- **ANALYST**: Generate reports and statistics
- **BIOMETRIC_SPECIALIST**: Manage biometric data
- **VIEWER**: Read-only access

## 📄 License

Proprietary - Gendarmerie Nationale

## 📞 Support

For support, contact the SGIC development team.

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Developed for**: Gendarmerie Nationale

