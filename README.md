# 🏫 EduPulse — School Notification & Automation Platform

EduPulse is a scalable FastAPI-based backend to automate school-to-family communications such as:

- 📝 Homework Diary Notifications
- 💰 Fee Reminders & Confirmations
- 📅 Date Sheets & Exam Results
- ✅ Attendance Alerts
- 📷 Event Photo Sharing
- 📤 Leave Requests and Approvals (Paperless!)

Designed for small and mid-sized schools in Pakistan to modernize family communication via WhatsApp or Email.

---

## 🚀 Features

- Multi-school support
- Role-based access control (Parent, Teacher, Admin, Superadmin)
- WhatsApp and Email message support
- Fee & attendance tracking
- Student-linked parent access
- Homework publishing with daily logs

---

## 🧱 Tech Stack

- **FastAPI** + **SQLAlchemy** + **PostgreSQL**
- **Docker + Docker Compose**
- **Celery + Redis** (for background tasks)
- **Alembic** (for migrations)

---

## 📦 Local Development Setup

```bash
# Clone the repo
git clone https://github.com/your-org/edupulse.git
cd edupulse

# Create environment file
cp .env.example .env

# Start the app (includes auto DB seed for dev)
docker compose up --build
