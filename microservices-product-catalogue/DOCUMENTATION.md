# Documentation Index

## 📚 Quick Navigation

### Getting Started
- **[README.md](./README.md)** - Start here! Project overview, quick start, and architecture
- **[PROJECT_SUMMARY.md](./PROJECT_SUMMARY.md)** - Complete project status and deliverables

### Setup and Deployment
- **[DEPLOYMENT.md](./DEPLOYMENT.md)** - Comprehensive deployment guide for all environments
- **[setup.sh](./setup.sh)** - Automated setup for Linux/Mac
- **[setup.bat](./setup.bat)** - Automated setup for Windows
- **[DATABASE.md](./DATABASE.md)** - Database setup and management

### Development
- **[API.md](./API.md)** - Complete API endpoint documentation
- **[ARCHITECTURE.md](./ARCHITECTURE.md)** - System design and architecture details
- **[CONTRIBUTING.md](./CONTRIBUTING.md)** - Development guidelines and best practices

### Help and Support
- **[TROUBLESHOOTING.md](./TROUBLESHOOTING.md)** - Common issues and solutions
- **[API.md](./API.md)** - API testing and integration guide

---

## 🚀 Quick Start Paths

### For New Users
1. Read [README.md](./README.md) - 5 min
2. Run `setup.sh` or `setup.bat` - 5 min
3. Open http://localhost:3000 - Done!

### For Developers
1. Read [ARCHITECTURE.md](./ARCHITECTURE.md) - 10 min
2. Review [CONTRIBUTING.md](./CONTRIBUTING.md) - 5 min
3. Check [API.md](./API.md) - As needed
4. Make changes and test locally

**Docker base image fallback & troubleshooting**

- **Problem**: Some environments may fail to pull images from Docker Hub (e.g. TLS handshake timeouts or corporate network/proxy restrictions).
- **Workaround**: Dockerfiles in this project support an overridable `BASE_IMAGE` build-arg. By default Node-based services use an MCR (Microsoft) devcontainer image that is often reachable when Docker Hub is blocked.

- **How to override at build time**: run `docker build --build-arg BASE_IMAGE=your_registry/your-node-image:tag .` or when using `docker-compose`:

```powershell
# Example: override to Docker Hub node image
docker-compose build --build-arg BASE_IMAGE=node:20-bullseye user-service
```

- **Quick network checks**:
  - `docker pull node:20-bullseye` — tests direct pull from Docker Hub
  - `docker pull mcr.microsoft.com/devcontainers/javascript-node:0-20` — tests pull from MCR
  - `docker login` — authenticate to Docker Hub to avoid anonymous rate limits
  - Disable VPN temporarily or configure Docker Desktop proxy settings if behind a corporate proxy

- **If you see `failed to fetch oauth token` / TLS handshake timeouts**:
  1. Run `nslookup auth.docker.io` to check DNS resolution
  2. Run `curl -v https://auth.docker.io/token` to test HTTPS connectivity
  3. If behind proxy, set `HTTP_PROXY`/`HTTPS_PROXY` in Docker daemon settings

These steps should help most developers build and run the services even when Docker Hub access is unreliable.

---

## 🌐 Comment Accéder aux Sites

### Sites Disponibles

Une fois que le système est lancé avec `docker-compose up -d` ou les scripts de configuration, vous pouvez accéder à:

#### 1. **Site Public (E-commerce)**
- **URL**: http://localhost:3000
- **Description**: Site web public pour consulter et parcourir les produits
- **Accès**: Ouvert à tous, aucune authentification requise
- **Fonctionnalités**:
  - 🛍️ Parcourir les produits
  - 🔍 Rechercher les produits
  - 📂 Filtrer par catégorie
  - 📄 Voir les détails d'un produit
  - ⭐ Consulter les avis et notes

#### 2. **Panneau d'Administration**
- **URL**: http://localhost:4200
- **Description**: Interface d'administration pour gérer les produits, utilisateurs et statistiques
- **Accès**: Authentification requise (voir section ci-dessous)
- **Fonctionnalités**:
  - 📊 Tableau de bord avec statistiques
  - 📦 Gestion des produits (ajouter, modifier, supprimer)
  - 👥 Gestion des utilisateurs
  - 📈 Rapports analytiques

#### 3. **Passerelle API (Gateway)**
- **URL**: http://localhost (port 80)
- **Description**: Point d'entrée central pour tous les appels API
- **Accès**: Via des requêtes HTTP
- **Documentation**: http://localhost:8001/api/v1/docs (Swagger UI)

---

### 🔐 Authentification pour le Panneau Admin

#### Créer un Compte Administrateur

**Étape 1**: Enregistrement
```bash
curl -X POST http://localhost:8002/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "Admin123!",
    "name": "Administrator"
  }'
```

**Étape 2**: Connexion
```bash
curl -X POST http://localhost:8002/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "Admin123!"
  }'
```

Vous recevrez un token JWT à utiliser pour les requêtes authentifiées.

#### Se Connecter au Panneau Admin

1. Allez à http://localhost:4200
2. Remplissez le formulaire de connexion:
   - **Email**: admin@example.com
   - **Mot de passe**: Admin123!
3. Cliquez sur "Connexion"
4. Accès au tableau de bord

---

### 📍 Accès Rapide - Tableau Récapitulatif

| Service | URL | Type | Authentification |
|---------|-----|------|------------------|
| Site Public | http://localhost:3000 | 🌐 Web | ❌ Non |
| Admin Panel | http://localhost:4200 | 🌐 Web | ✅ Oui |
| API Gateway | http://localhost | 🔌 API | Dépend endpoint |
| Docs API | http://localhost:8001/api/v1/docs | 📚 Docs | ❌ Non |
| Product API | http://localhost:8001 | 🔌 API | ❌ Non |
| User API | http://localhost:8002 | 🔌 API | Dépend endpoint |
| Analytics API | http://localhost:8003 | 🔌 API | ❌ Non |

---

### 🚀 Démarrage Rapide (2 minutes)

#### **IMPORTANT: Commande OBLIGATOIRE à exécuter d'abord!**

Avant d'accéder à localhost:3000 et localhost:4200, vous DEVEZ démarrer tous les services avec Docker:

**Option 1: Script Automatisé (Recommandé)**
```bash
# Windows
setup.bat

# Linux/Mac
bash setup.sh
```

**Option 2: Commande Manuelle**
```bash
docker-compose up -d
```

**Option 3: Vérifier que tout fonctionne**
```bash
docker-compose ps
```

#### Étapes Détaillées:

1. **Ouvrir PowerShell/Terminal** dans le dossier du projet

2. **Exécuter l'une de ces commandes**:
   - **Windows**: Tapez `setup.bat` et appuyez sur Entrée
   - **Linux/Mac**: Tapez `bash setup.sh` et appuyez sur Entrée
   - **Manuel**: Tapez `docker-compose up -d` et appuyez sur Entrée

3. **Attendre 1-2 minutes** que tous les services démarrent
   - Les services ont besoin de temps pour se lancer
   - Vous verrez des messages de démarrage

4. **Vérifier que tout est prêt**:
   ```bash
   docker-compose ps
   ```
   - Tous les services doivent avoir le statut "Up"

5. **Maintenant accéder aux sites**:
   - Site public: http://localhost:3000 ✅
   - Admin panel: http://localhost:4200 ✅

6. **Se connecter à l'admin** (optionnel):
   - Email: admin@example.com
   - Mot de passe: Admin123!

#### ⚠️ Avant de commencer:
- Docker Desktop doit être installé et lancé
- Vous devez être dans le dossier du projet
- Les ports 3000, 4200, 5432, 27017, 6379, 80 doivent être disponibles

---

### ⚠️ Remarques Importantes

- **Premiers lancement**: Il faut attendre que tous les services démarrent (~1-2 minutes)
- **Vérifier l'état**: `docker-compose ps` pour voir tous les services
- **Logs**: `docker-compose logs -f` pour voir les logs en temps réel
- **Redémarrage**: `docker-compose restart` pour redémarrer si nécessaire
- **Arrêt complet**: `docker-compose down` pour arrêter tous les services

### For DevOps/Ops
1. Read [DEPLOYMENT.md](./DEPLOYMENT.md) - 15 min
2. Review [DATABASE.md](./DATABASE.md) - 10 min
3. Check [TROUBLESHOOTING.md](./TROUBLESHOOTING.md) - As needed
4. Deploy to your environment

### For Troubleshooting
1. Check [TROUBLESHOOTING.md](./TROUBLESHOOTING.md)
2. Review [DEPLOYMENT.md](./DEPLOYMENT.md) - Diagnostics section
3. Check service logs: `docker-compose logs`
4. Review specific service documentation

---

## 📋 Document Purposes

| Document | Purpose | Audience | Time |
|----------|---------|----------|------|
| README.md | Project overview & quick start | Everyone | 5-10 min |
| DEPLOYMENT.md | Deploy and run the system | DevOps/Ops | 15-20 min |
| API.md | API endpoint documentation | Developers | 15-30 min |
| ARCHITECTURE.md | System design details | Architects/Lead Dev | 20-30 min |
| CONTRIBUTING.md | Development guidelines | Developers | 10-15 min |
| DATABASE.md | Database setup & management | DBAs/DevOps | 10-15 min |
| TROUBLESHOOTING.md | Problem solving | Everyone | As needed |
| PROJECT_SUMMARY.md | Project completion status | PMs/Managers | 10-15 min |

---

## 🏗️ Project Structure Overview

```
microservices-product-catalogue/
├── 📁 frontend/                  # Frontend applications
│   ├── admin-panel/              # Angular admin dashboard
│   └── public-website/           # Next.js public website
├── 📁 backend/                   # Microservices
│   ├── product-service/          # FastAPI product management
│   ├── user-service/             # Express.js authentication
│   └── analytics-service/        # FastAPI analytics
├── 📁 gateway/                   # API Gateway
│   └── nginx.conf               # Nginx configuration
├── 📄 docker-compose.yml        # Development compose file
├── 📄 docker-compose.prod.yml   # Production compose file
├── 📄 .env.example              # Environment variables template
├── 📄 .gitignore                # Git ignore patterns
├── 📄 setup.sh / setup.bat      # Automated setup scripts
└── 📄 Documentation files       # This structure
```

---

## 🔧 Key Commands Reference

### Setup
```bash
# Linux/Mac
bash setup.sh

# Windows
setup.bat

# Manual
docker-compose up -d
```

### Manage Services
```bash
# Start all
docker-compose up -d

# Stop all
docker-compose down

# View status
docker-compose ps

# View logs
docker-compose logs -f
```

### Access Applications
```bash
# Public Website
http://localhost:3000

# Admin Panel
http://localhost:4200

# API Gateway
http://localhost

# Product API Docs
http://localhost:8001/api/v1/docs
```

### Database Access
```bash
# PostgreSQL
docker exec -it postgres psql -U postgres

# MongoDB
docker exec -it mongodb mongosh

# Redis
docker exec -it redis redis-cli
```

---

## 📞 Common Questions

**Q: Where do I start?**
A: Read README.md, then run setup.sh/setup.bat

**Q: How do I deploy to production?**
A: Follow DEPLOYMENT.md - Production Deployment section

**Q: What if something breaks?**
A: Check TROUBLESHOOTING.md for common issues

**Q: How do I add a new feature?**
A: Follow CONTRIBUTING.md guidelines

**Q: Where's the API documentation?**
A: See API.md or visit http://localhost:8001/api/v1/docs

**Q: How do I backup the database?**
A: See DATABASE.md - Backup and Recovery section

**Q: Can I use this in production?**
A: Yes, but see DEPLOYMENT.md - Security Checklist

---

## 🎯 Common Tasks

### Local Development
1. Read: ARCHITECTURE.md, API.md
2. Run: setup.sh/setup.bat
3. Edit: Source files in respective directories
4. Test: Using API endpoints or web interfaces
5. Follow: CONTRIBUTING.md guidelines

### Deployment
1. Read: DEPLOYMENT.md (all sections)
2. Configure: .env file for your environment
3. Build: docker-compose build
4. Push: To Docker Hub (if using docker-compose.prod.yml)
5. Run: docker-compose -f docker-compose.prod.yml up -d

### Adding New Service
1. Create: New directory under backend/
2. Implement: Following CONTRIBUTING.md standards
3. Containerize: Create Dockerfile
4. Update: docker-compose.yml files
5. Document: Update README.md and API.md
6. Submit: PR following CONTRIBUTING.md

### Scaling the Application
1. Read: ARCHITECTURE.md - Scalability section
2. Follow: DEPLOYMENT.md - Production setup
3. Consider: Kubernetes (see ARCHITECTURE.md - Future)
4. Monitor: Add Prometheus + Grafana
5. Load test: Use tools like k6 or Locust

---

## 📊 Documentation Statistics

- **Total Documents**: 8 markdown files
- **Total Lines**: ~3000+ documentation lines
- **Coverage Areas**: Setup, API, Architecture, Deployment, Troubleshooting
- **Code Examples**: 50+ examples included
- **Languages**: English (easily translatable)

---

## 🔄 Documentation Maintenance

### Update Schedule
- API.md: When endpoints change
- ARCHITECTURE.md: When architecture changes
- DEPLOYMENT.md: When deployment process changes
- TROUBLESHOOTING.md: Continuously as issues arise
- Others: As needed

### How to Contribute Docs
See CONTRIBUTING.md - Documentation section

---

## 📱 Mobile Documentation

All documentation is markdown-based and mobile-friendly:
- GitHub renders markdown perfectly
- Use any markdown viewer
- PDFs can be generated from markdown

---

## 🎓 Learning Resources

### External Resources
- [Docker Documentation](https://docs.docker.com/)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Express.js Guide](https://expressjs.com/)
- [Angular Docs](https://angular.io/)
- [Next.js Documentation](https://nextjs.org/)
- [Nginx Documentation](https://nginx.org/)

### Internal Resources
- All documentation files
- Inline code comments
- API endpoint examples
- Sample configurations

---

## ✅ Document Checklist

Use this to verify all documentation:
- [ ] README.md exists and is current
- [ ] DEPLOYMENT.md covers all scenarios
- [ ] API.md documents all endpoints
- [ ] ARCHITECTURE.md explains the design
- [ ] Contributing.md guides contributors
- [ ] DATABASE.md covers database operations
- [ ] TROUBLESHOOTING.md solves common problems
- [ ] PROJECT_SUMMARY.md shows completion status

---

## 🚨 Emergency Quick Links

**Everything is broken:**
1. TROUBLESHOOTING.md - System Issues section
2. Check: docker-compose ps
3. Run: docker-compose down -v && docker-compose up -d

**API not responding:**
1. TROUBLESHOOTING.md - API Gateway Issues
2. Check: docker logs nginx-gateway

**Database issues:**
1. TROUBLESHOOTING.md - Database Issues
2. Check: DATABASE.md - Troubleshooting section

**Need help:**
1. TROUBLESHOOTING.md - Getting Help
2. Check: All relevant documentation
3. Open GitHub issue with full context

---

## 📝 Version Information

- **Project Version**: 1.0.0
- **Documentation Version**: 1.0.0
- **Last Updated**: 2024
- **Maintained By**: Development Team

---

**Start with [README.md](./README.md) and let the journey begin! 🚀**
