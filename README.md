 Tarhivari.ro - Tomodan Ioan Zeno PFA

Professional website for archival services in Hunedoara and Romania.

![Status](https://img.shields.io/badge/status-live-brightgreen)
![Django](https://img.shields.io/badge/Django-5.0.1-green)
![Python](https://img.shields.io/badge/Python-3.11-blue)

 Live Website

- Production:https://tarhivari.ro
- Admin Panel: https://tarhivari.ro/admin
- Fly.io: https://tarhivari.fly.dev

About

Official website for **Tomodan Ioan Zeno PFA**, providing professional archival services in accordance with Romanian National Archives Law 16/1996.

Business Details:
- Company: Tomodan Ioan Zeno PFA
- Service: Professional Document Archiving
- Location: Brad, Hunedoara, Romania
- Coverage: All of Romania
- Phone: +40 734 567 890
- Email: contact@tarhivari.ro

Features

Public Website
- Professional homepage with hero section
-  Portfolio gallery with before/after images
-  Project filtering (High School, City Hall, Hospital)
-  Fully responsive design
-  Modern minimalist UI
-  Animated sticky header
-  Complete contact information
-  HTTPS/SSL encryption

Admin Dashboard
-  Secure authentication
-  Portfolio project management
-  Before/after image upload
-  Project categorization
-  Romanian language interface
-  Automatic saving

Technical
-  Fast loading with WhiteNoise
-  SEO optimized
-  Google Analytics ready
-  Google Business Profile configured
-  Auto SSL certificate renewal
-  Automated PostgreSQL backups

Tech Stack

Backend:
- Django 5.0.1
- Python 3.11
- PostgreSQL 17.2 (Production)
- SQLite3 (Development)

Frontend:
- HTML5 / CSS3
- Vanilla JavaScript
- Responsive design

Hosting:
- Web: Fly.io (Amsterdam)
- Database: Fly.io Postgres
- Domain: RackHost.ro
- SSL: Let's Encrypt

Key Dependencies:
- Django==5.0.1
- Pillow==10.1.0
- gunicorn==21.2.0
- whitenoise==6.6.0
- psycopg2-binary==2.9.9
- dj-database-url==2.1.0

Project Structure

tarhivari/ ├── config/              ├── core/                
├── templates/           ├── static/               ├── media/                ├── requirements.txt ├── Dockerfile ├── fly.toml └── README.md


Local Development

Prerequisites: Python 3.11+, pip, Git

Setup:

1. Clone repository
2. Create virtual environment: `python3 -m venv venv`
3. Activate: `source venv/bin/activate`
4. Install: `pip install -r requirements.txt`
5. Migrate: `python manage.py migrate`
6. Create superuser: `python manage.py createsuperuser`
7. Setup  `python manage.py setup_initial_data`
8. Run: `python manage.py runserver`
9. Access: http://127.0.0.1:8000

Deployment

Fly.io Commands:
- Deploy: `fly deploy`
- Logs: `fly logs`
- Status: `fly status`
- SSH: `fly ssh console`
- Migrations: `fly ssh console -C "python manage.py migrate"`

 Database

Development: SQLite3 (db.sqlite3)

Production: PostgreSQL 17.2 on Fly.io
- Region: Amsterdam
- Config: 256MB RAM, 1GB disk
- Always running (24/7)

Models:
- CompanyInfo: Company information
- PortfolioProject: Portfolio with before/after images

Admin Panel

URL: https://tarhivari.ro/admin

Features: Portfolio management, image upload, filtering, Romanian interface

 SEO & Marketing

Implemented:
- Meta tags, Open Graph, Schema.org
- sitemap.xml, robots.txt
- SSL/HTTPS, Mobile-friendly

Google Services:
- Search Console: Verified
- Business Profile: Pending verification (Tomodan Ioan Zeno PFA)

Target Keywords:
- arhivari hunedoara
- arhivari romania
- tomodan ioan zeno
- servicii arhivare

Domain & Hosting

Domain (RackHost.ro): tarhivari.ro

DNS Records:
- A: @ → 66.241.124.80
- AAAA: @ → 2a09:8280:1::b3:8db1:0
- CNAME: www → 5322x8n.tarhivari.fly.dev

Hosting (Fly.io):
- Plan: Free tier
- Region: Amsterdam
- Machines: 2x 1GB RAM
- Cost: $0/month

SSL:Let's Encrypt (auto-renewal)

Security

- HTTPS/SSL encryption
- Django security middleware
- CSRF protection
- XSS protection
- Secure password hashing

License

Private and Proprietary. All rights reserved by Tomodan Ioan Zeno PFA.

Developer

Developer:Tomodan Zeno Tudor (me)
Client:Tomodan Ioan Zeno PFA
Year: 2025

 Support

- Email: zeno.tomodan05@e-uvt.ro
- Phone: +40 774 010 919
- Website: https://tarhivari.ro

Changelog

 v1.0.0 (November 24, 2025)
- Initial launch
- Portfolio functionality
- Admin dashboard
- SEO optimization
- Google Business integration
- Fly.io deployment
- Custom domain setup

---

*
