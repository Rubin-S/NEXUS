# NEXUS Deployment Guide

This guide covers various deployment options for NEXUS, from local development to production environments.

## 📋 Prerequisites

Before deploying NEXUS, ensure you have:

- Gmail API credentials (`credentials.json`)
- Ollama installed with required models
- Python 3.9+ and Node.js 18+
- Environment variables configured (see `.env.example`)

---

## 🐳 Docker Deployment (Recommended)

### Quick Start with Docker Compose

1. **Create `Dockerfile` for Backend**:

```dockerfile
# Backend Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Ollama
RUN curl -fsSL https://ollama.ai/install.sh | sh

# Copy requirements
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY backend/ .

# Expose port
EXPOSE 8000

# Start Ollama and backend
CMD service ollama start && \
    ollama pull llama3.1:8b && \
    python main_v2.py
```

2. **Create `Dockerfile` for Frontend**:

```dockerfile
# Frontend Dockerfile
FROM node:18-alpine

WORKDIR /app

# Copy package files
COPY frontend/package*.json ./
RUN npm ci

# Copy source code
COPY frontend/ .

# Build for production
RUN npm run build

# Expose port
EXPOSE 3000

# Start production server
CMD ["npm", "start"]
```

3. **Create `docker-compose.yml`**:

```yaml
version: '3.8'

services:
  backend:
    build:
      context: .
      dockerfile: Dockerfile.backend
    ports:
      - "8000:8000"
    environment:
      - HOST=0.0.0.0
      - PORT=8000
      - BACKEND_CORS_ORIGINS=http://localhost:3000,http://frontend:3000
      - OLLAMA_BASE_URL=http://localhost:11434
      - OLLAMA_MODEL=llama3.1:8b
    volumes:
      - ./backend/credentials.json:/app/credentials.json
      - ./backend/token.json:/app/token.json
      - ollama_data:/root/.ollama
    networks:
      - nexus-network

  frontend:
    build:
      context: .
      dockerfile: Dockerfile.frontend
    ports:
      - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
    depends_on:
      - backend
    networks:
      - nexus-network

volumes:
  ollama_data:

networks:
  nexus-network:
    driver: bridge
```

4. **Deploy**:

```bash
# Build and start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Production Docker Build

For production, use multi-stage builds and optimize image size:

```dockerfile
# Frontend production build
FROM node:18-alpine AS builder
WORKDIR /app
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ .
RUN npm run build

FROM node:18-alpine
WORKDIR /app
COPY --from=builder /app/.next ./.next
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/package.json ./package.json
EXPOSE 3000
CMD ["npm", "start"]
```

---

## ☁️ Cloud Platform Deployments

### Heroku Deployment

1. **Create `Procfile`**:

```
web: cd frontend && npm start
worker: cd backend && python main_v2.py
```

2. **Create `heroku.yml`**:

```yaml
build:
  docker:
    web: Dockerfile.frontend
    worker: Dockerfile.backend
```

3. **Deploy**:

```bash
# Login to Heroku
heroku login

# Create app
heroku create nexus-email-app

# Set environment variables
heroku config:set OLLAMA_MODEL=llama3.1:8b
heroku config:set BACKEND_CORS_ORIGINS=https://nexus-email-app.herokuapp.com

# Deploy
git push heroku main

# Scale dynos
heroku ps:scale web=1 worker=1
```

**Note**: Heroku doesn't support Ollama natively. Consider using a separate AI service or self-hosted Ollama instance.

### Vercel (Frontend) + Railway (Backend)

#### Deploy Frontend to Vercel

1. **Connect GitHub repository to Vercel**
2. **Configure environment variables**:
   - `NEXT_PUBLIC_API_URL`: Your Railway backend URL

3. **Deploy**:

```bash
# Using Vercel CLI
npm i -g vercel
cd frontend
vercel --prod
```

#### Deploy Backend to Railway

1. **Connect GitHub repository**
2. **Configure environment variables** via Railway dashboard
3. **Add `railway.json`**:

```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "DOCKERFILE",
    "dockerfilePath": "Dockerfile.backend"
  },
  "deploy": {
    "startCommand": "python main_v2.py",
    "restartPolicyType": "ON_FAILURE"
  }
}
```

### Render Deployment

1. **Create `render.yaml`**:

```yaml
services:
  - type: web
    name: nexus-backend
    env: python
    buildCommand: pip install -r backend/requirements.txt
    startCommand: cd backend && python main_v2.py
    envVars:
      - key: PORT
        value: 8000
      - key: OLLAMA_BASE_URL
        sync: false

  - type: web
    name: nexus-frontend
    env: node
    buildCommand: cd frontend && npm install && npm run build
    startCommand: cd frontend && npm start
    envVars:
      - key: NEXT_PUBLIC_API_URL
        sync: false
```

2. **Deploy via Render dashboard** or CLI

---

## 🖥️ Self-Hosted Deployment

### Ubuntu Server (20.04+)

#### 1. Install Dependencies

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11
sudo apt install python3.11 python3.11-venv python3-pip -y

# Install Node.js 18
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install nodejs -y

# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh
```

#### 2. Clone and Setup

```bash
# Clone repository
git clone https://github.com/Rubin-S/NEXUS.git
cd NEXUS

# Setup backend
cd backend
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd ..

# Setup frontend
cd frontend
npm install
npm run build
cd ..

# Download Ollama model
ollama pull llama3.1:8b
```

#### 3. Configure Environment

```bash
# Copy and edit .env
cp .env.example .env
nano .env

# Add your Gmail credentials
cp path/to/credentials.json backend/
```

#### 4. Setup System Services

Create systemd service for backend:

```bash
sudo nano /etc/systemd/system/nexus-backend.service
```

```ini
[Unit]
Description=NEXUS Backend Service
After=network.target

[Service]
Type=simple
User=your-username
WorkingDirectory=/path/to/NEXUS/backend
Environment="PATH=/path/to/NEXUS/backend/venv/bin"
ExecStart=/path/to/NEXUS/backend/venv/bin/python main_v2.py
Restart=always

[Install]
WantedBy=multi-user.target
```

Create systemd service for frontend:

```bash
sudo nano /etc/systemd/system/nexus-frontend.service
```

```ini
[Unit]
Description=NEXUS Frontend Service
After=network.target

[Service]
Type=simple
User=your-username
WorkingDirectory=/path/to/NEXUS/frontend
Environment="NODE_ENV=production"
ExecStart=/usr/bin/npm start
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start services:

```bash
sudo systemctl daemon-reload
sudo systemctl enable nexus-backend nexus-frontend
sudo systemctl start nexus-backend nexus-frontend

# Check status
sudo systemctl status nexus-backend
sudo systemctl status nexus-frontend
```

#### 5. Configure Nginx Reverse Proxy

```bash
sudo apt install nginx -y
sudo nano /etc/nginx/sites-available/nexus
```

```nginx
server {
    listen 80;
    server_name your-domain.com;

    # Frontend
    location / {
        proxy_pass http://localhost:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    # Backend API
    location /api/ {
        proxy_pass http://localhost:8000;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Enable site and restart Nginx:

```bash
sudo ln -s /etc/nginx/sites-available/nexus /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### 6. Setup SSL with Let's Encrypt

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d your-domain.com
```

---

## 🔒 Production Security Checklist

### Environment Variables

- [ ] Set strong `SECRET_KEY`
- [ ] Use production CORS origins (no wildcards)
- [ ] Configure proper `ALLOWED_HOSTS`
- [ ] Disable debug mode (`DEBUG=false`)

### Gmail API

- [ ] Use production OAuth credentials
- [ ] Set proper redirect URIs
- [ ] Enable API restrictions
- [ ] Regular credential rotation

### Application Security

- [ ] Enable HTTPS/TLS
- [ ] Configure rate limiting
- [ ] Set up firewall rules
- [ ] Implement proper logging
- [ ] Regular security updates

### Monitoring

- [ ] Setup error tracking (Sentry, etc.)
- [ ] Configure uptime monitoring
- [ ] Log aggregation (ELK, CloudWatch)
- [ ] Performance monitoring (New Relic, DataDog)

---

## 📊 Performance Optimization

### Backend

```python
# Increase Uvicorn workers
uvicorn main_v2:app --workers 4 --host 0.0.0.0 --port 8000
```

### Frontend

```bash
# Enable production optimizations
NODE_ENV=production npm run build

# Use CDN for static assets
# Configure in next.config.ts:
module.exports = {
  assetPrefix: process.env.CDN_URL,
}
```

### Database (if added)

- Enable query caching
- Create proper indexes
- Use connection pooling

### Ollama

- Pre-load models at startup
- Increase context window if needed
- Use quantized models for faster inference

---

## 🔄 Continuous Deployment

### GitHub Actions

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Deploy to server
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.SERVER_HOST }}
          username: ${{ secrets.SERVER_USER }}
          key: ${{ secrets.SSH_PRIVATE_KEY }}
          script: |
            cd /path/to/NEXUS
            git pull origin main
            sudo systemctl restart nexus-backend nexus-frontend
```

---

## 🐛 Troubleshooting

### Common Issues

**Port already in use**:
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9
```

**Ollama not connecting**:
```bash
# Check Ollama status
ollama list
systemctl status ollama

# Restart Ollama
ollama serve
```

**Frontend build fails**:
```bash
# Clear cache and rebuild
rm -rf .next node_modules
npm install
npm run build
```

### Logs

```bash
# Backend logs
tail -f backend/logs/app.log

# Frontend logs
npm run dev --verbose

# System service logs
journalctl -u nexus-backend -f
journalctl -u nexus-frontend -f
```

---

## 📞 Support

For deployment issues:

1. Check [FAQ](FAQ.md)
2. Review [Installation Guide](guides/INSTALLATION_GUIDE.md)
3. Open an issue on GitHub
4. Join our community discussions

---

## 📝 Post-Deployment

After successful deployment:

1. ✅ Test all features (authentication, email retrieval, AI analysis)
2. ✅ Monitor logs for errors
3. ✅ Set up automated backups
4. ✅ Configure monitoring and alerts
5. ✅ Document your specific configuration
6. ✅ Plan regular maintenance windows

---

**Next Steps**: Configure monitoring and setup automated backups. See [ARCHITECTURE](ARCHITECTURE.md) for system design details.
