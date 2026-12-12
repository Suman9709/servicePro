# ServicePro – Equipment Maintenance & AMC Management Platform

**ServicePro** is a full-stack equipment maintenance and Annual Maintenance Contract (AMC) management platform designed to simplify equipment servicing, maintenance tracking, and communication between administrators, customers, and service engineers.

The platform helps businesses manage equipment-related service requests, assign engineers, track maintenance progress, and maintain service histories through a centralized dashboard.

---

## 🚀 Key Features

### 1. Role-Based Authentication & Authorization

ServicePro supports three different user roles:

| Role | Description |
|---|---|
| Admin | Manages customers, engineers, service requests, and assignments. |
| Customer | Registers independently, raises service requests, and tracks maintenance history. |
| Engineer | Receives assigned service requests and updates their progress. |

### 2. Admin Dashboard

- Centralized dashboard for managing service operations.
- Create and manage service engineers.
- View and manage registered customers.
- Monitor all service requests.
- Assign service requests to engineers.
- Track service progress and completion.
- Manage equipment maintenance activities.

### 3. Customer Dashboard

- Customer self-registration and authentication.
- Raise new equipment service requests.
- View submitted service requests.
- Track service request status.
- Access previous service request history.
- Monitor maintenance activities.

### 4. Engineer Dashboard

- View assigned service requests.
- Access relevant service request details.
- Update service request status.
- Track ongoing and completed maintenance tasks.

### 5. Service Request Management

Complete service request lifecycle:

1. Customer submits a service request.
2. Admin reviews the request.
3. Admin assigns an available engineer.
4. Engineer receives the assigned task.
5. Engineer updates the service status.
6. Customer can track the updated status.
7. Completed requests remain available in service history.

---

## 🛠️ Technology Stack

### Backend

- Python
- Django 6.1
- Django REST Framework 3.17.2
- Django Simple JWT
- PostgreSQL
- Redis
- Docker

### Frontend

- React.js
- TypeScript (TSX)
- Vite
- Tailwind CSS v4
- DaisyUI
- Phosphor Icons

### Authentication & Security

- JWT-based authentication
- Access and refresh tokens
- HTTP-only cookie-based token storage
- Refresh token rotation
- Refresh token blacklisting
- Role-based access control

### Infrastructure & Development

- Docker & Docker Compose
- PostgreSQL container
- Redis container
- REST API architecture

---

## 🏗️ Application Architecture

ServicePro follows a client-server architecture.

```text
             SERVICEPRO PLATFORM
                     |
          +----------+----------+
          |                     |
       Frontend              Backend
       React.js               Django
       TypeScript             DRF
          |                     |
          |                 REST APIs
          |                     |
          +----------+----------+
                     |
             Authentication
                JWT Cookies
                     |
          +----------+----------+
          |                     |
       PostgreSQL             Redis
       Database              Cache
          |
       Docker
```

---

## 🔄 Application Workflow

### Admin Workflow

```text
Admin Login
    |
    v
Admin Dashboard
    |
    +---- Manage Customers
    |
    +---- Create Engineers
    |
    +---- View Service Requests
    |
    +---- Assign Engineers
    |
    +---- Monitor Service Progress
```

### Customer Workflow

```text
Customer Registration
        |
        v
    Customer Login
        |
        v
   Customer Dashboard
        |
        v
 Create Service Request
        |
        v
 Track Request Status
        |
        v
 View Service History
```

### Engineer Workflow

```text
Engineer Login
      |
      v
Engineer Dashboard
      |
      v
View Assigned Requests
      |
      v
Update Service Status
      |
      v
Complete Maintenance Task
```

---

## 📁 Project Modules

| Module | Responsibility |
|---|---|
| Authentication | Login, registration, JWT authentication |
| User Management | Customer, admin, and engineer management |
| Customer Management | Customer profiles and service requests |
| Engineer Management | Engineer creation and assignments |
| Service Management | Service request lifecycle and status tracking |
| Dashboard | Role-specific dashboard and information |

---

## ⚙️ Installation & Setup

### Prerequisites

Make sure you have installed:

- Python 3.12+
- Node.js and npm
- PostgreSQL (if running without Docker)
- Docker Desktop
- Git

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd ServicePro
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```powershell
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your environment variables in the backend `.env` file.

Example configuration:

```env
DEBUG=True
SECRET_KEY=your_secret_key

DATABASE_NAME=servicepro
DATABASE_USER=your_database_user
DATABASE_PASSWORD=your_database_password
DATABASE_HOST=localhost
DATABASE_PORT=5433

REDIS_URL=redis://localhost:6379/0
```

Run database migrations:

```bash
python manage.py migrate
```

Create a superuser:

```bash
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

### 4. Docker Services

ServicePro uses Docker to manage its supporting services.

Start the PostgreSQL and Redis containers using your Docker Compose configuration:

```bash
docker compose up -d
```

Check running containers:

```bash
docker ps
```

Stop containers:

```bash
docker compose down
```

---

## 🔐 Security Implementation

Security is an important part of ServicePro.

- JWT-based authentication.
- HTTP-only cookies for token storage.
- Short-lived access tokens.
- Refresh token rotation.
- Refresh token blacklisting.
- Role-based authorization.
- Backend API permission validation.
- Environment-based configuration for sensitive credentials.

---

## 🎯 Project Objectives

ServicePro aims to:

- Digitize equipment maintenance operations.
- Reduce manual service request management.
- Simplify engineer assignment.
- Improve service request tracking.
- Maintain centralized maintenance histories.
- Improve coordination between customers, administrators, and engineers.

---

## 🔮 Future Enhancements

Potential future improvements include:

- AMC contract lifecycle management.
- Equipment inventory and asset tracking.
- Automated service reminders.
- Email and SMS notifications.
- Service performance analytics.
- Maintenance scheduling calendar.
- Customer feedback and service ratings.
- Detailed reporting and export functionality.

---

## 👨‍💻 Developer

**Suman Kumar**

Full Stack Developer

**GitHub:** [Suman9709](https://github.com/Suman9709)

**Portfolio:** [View Portfolio](https://portfolio-suman9709-20.vercel.app/)

---

## 📄 License

This project is currently developed as a software application project. Licensing and redistribution terms should be defined before public commercial distribution.

---

**Built with ❤️ using Django, Django REST Framework, React, TypeScript, PostgreSQL, Redis, and Docker.**
