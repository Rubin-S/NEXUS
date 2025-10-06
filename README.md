<div align="center">

# 🚀 NEXUS

### AI-Powered Email Management System

*Transform your Gmail inbox with local AI processing, smart content detection, and beautiful theming*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Node.js 18+](https://img.shields.io/badge/node.js-18+-green.svg)](https://nodejs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-2.0-009688.svg)](https://fastapi.tiangolo.com/)
[![Next.js 15](https://img.shields.io/badge/Next.js-15-black.svg)](https://nextjs.org/)
[![React 19](https://img.shields.io/badge/React-19-61dafb.svg)](https://react.dev/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

[Features](#-features) •
[Quick Start](#-quick-start) •
[Documentation](docs/README.md) •
[API Reference](docs/API.md) •
[Contributing](CONTRIBUTING.md)

</div>

---

## 📖 Overview

NEXUS is a privacy-first, AI-enhanced email client that runs entirely on your machine. It combines the power of local LLMs (via Ollama) with Gmail's API to provide intelligent email analysis, smart content detection, and a beautiful, customizable interface—all without sending your data to the cloud.

**Perfect for**: Developers, privacy-conscious users, and anyone who wants Gmail with superpowers.

---

## ✨ Features

### 🤖 AI-Powered Intelligence (Local Processing)
- **📝 Email Summarization** - Get instant summaries with sentiment and urgency analysis
- **💬 Smart Reply Generation** - AI-generated responses in 4 tones (professional, casual, concise, enthusiastic)
- **✅ Action Item Extraction** - Automatically detect tasks and TODOs
- **🔍 Semantic Search** - Natural language email search powered by local LLM
- **📊 Batch Analysis** - Analyze multiple emails simultaneously for efficient inbox triage
- **� Intent Detection** - Classify email purpose (question, request, information, etc.)

### 🎨 Advanced Email Rendering
- **✈️ Reservation Detection** - Auto-detects flights, hotels, restaurants with rich cards and countdown timers
- **🔐 OTP Detection** - Automatically extracts verification codes with one-click copy
- **📦 Package Tracking** - Auto-detects UPS, FedEx, USPS, DHL, Amazon tracking numbers with direct links
- **💰 Offer Highlighting** - Detects and highlights promotions, discounts, and coupon codes
- **🖼️ Privacy-First Images** - Images blocked by default, lazy loading, zoom modal, download support
- **🔗 Link Security** - Warns about external/suspicious links before opening
- **💻 Code Formatting** - Syntax-highlighted code blocks for 50+ languages with copy buttons
- **🛡️ XSS Protection** - DOMPurify sanitization ensures safe HTML rendering

### 🏷️ Organization & Management
- **📂 Smart Categories** - Inbox, Starred, Sent, Drafts, Snoozed, Spam, Trash
- **🏷️ Tag System** - Gmail label integration with color-coded tags
- **🔍 Advanced Filtering** - Filter by tags, categories, read/unread status
- **⌨️ Keyboard Shortcuts** - Navigate emails efficiently (j/k, h/l, Esc)
- **📱 View Modes** - Normal, Theater, and Fullscreen modes for focused reading

### � Customization & Themes
- **🌈 9 Beautiful Themes** - Aurora, Ocean, Forest, Sunset, Midnight, Cyberpunk, Monochrome, Lavender, Ember
- **✨ Glassmorphism Effects** - Modern backdrop blur and transparency
- **📏 Reading Preferences** - Adjustable font size, line height, column width
- **🎭 Focus Mode** - Distraction-free reading experience
- **⚡ Animation Controls** - Enable/disable transitions and effects

### 🔒 Privacy & Security
- **🏠 100% Local AI** - All AI processing happens on your machine via Ollama
- **🔐 OAuth2 Authentication** - Secure Gmail integration with token management
- **🚫 No Cloud Processing** - Your emails never leave your device
- **📊 No Tracking** - Zero telemetry, analytics, or data collection
- **🔓 Open Source** - Fully transparent, auditable codebase

---

## 🛠️ Technology Stack

### Backend
- **[FastAPI](https://fastapi.tiangolo.com/)** 2.0 - High-performance async Python web framework
- **[Pydantic](https://docs.pydantic.dev/)** v2 - Data validation and settings management
- **[Gmail API](https://developers.google.com/gmail/api)** - OAuth2 authentication and email operations
- **[Ollama](https://ollama.ai/)** - Local LLM inference (llama3.1:8b default)

### Frontend
- **[Next.js](https://nextjs.org/)** 15 - React framework with App Router
- **[React](https://react.dev/)** 19 - Latest React with Server Components
- **[TypeScript](https://www.typescriptlang.org/)** 5.x - Type-safe development
- **[Tailwind CSS](https://tailwindcss.com/)** 4 - Utility-first styling
- **[Framer Motion](https://www.framer.com/motion/)** - Smooth animations
- **[Lucide React](https://lucide.dev/)** - Beautiful icons

### Tools & Libraries
- **[DOMPurify](https://github.com/cure53/DOMPurify)** - XSS sanitization
- **[Marked](https://marked.js.org/)** - Markdown parsing
- **pytest** - Backend testing
- **Jest** - Frontend testing
- **GitHub Actions** - CI/CD automation

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.11+** (with conda recommended)
- **Node.js 18+** and npm
- **[Ollama](https://ollama.ai/)** installed
- **Gmail API credentials** ([Setup Guide](docs/guides/INSTALLATION_GUIDE.md#gmail-api-setup))
- **8GB RAM minimum** (16GB recommended for better AI performance)

### Installation

#### 1. Clone the Repository
```bash
git clone https://github.com/Rubin-S/NEXUS.git
cd NEXUS
```

#### 2. Backend Setup
```bash
cd backend

# Create Python environment
conda create -n mail python=3.11
conda activate mail

# Install dependencies
pip install -r requirements.txt
```

#### 3. Frontend Setup
```bash
cd frontend

# Install Node.js dependencies
npm install
```

#### 4. Gmail API Configuration
1. Visit [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project and enable **Gmail API**
3. Create **OAuth 2.0 credentials** (Desktop app)
4. Download `credentials.json` and place in `backend/` directory

📖 **Detailed guide**: See [Installation Guide](docs/guides/INSTALLATION_GUIDE.md)

#### 5. Ollama Model Setup
```bash
# Install Ollama from https://ollama.ai/

# Pull the default model
ollama pull llama3.1:8b

# Verify installation
ollama list
```

#### 6. Environment Configuration
```bash
# Copy environment template
cp .env.example .env

# Edit .env with your settings (optional - defaults work for most users)
```

### Running NEXUS

#### Option 1: Automated Start (Windows)
```bash
# Interactive setup (first time)
start.bat

# Quick start (subsequent runs)
start-quick.bat
```

#### Option 2: Manual Start
```bash
# Terminal 1 - Start Ollama (if not running)
ollama serve

# Terminal 2 - Start Backend
cd backend
conda activate mail
python main_v2.py

# Terminal 3 - Start Frontend
cd frontend
npm run dev
```

#### Option 3: Docker (Production)
```bash
docker-compose up -d
```

### Access the Application

Open your browser and navigate to:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

### First-Time Setup

1. Click **"Connect Gmail"** button
2. Authorize NEXUS in Google OAuth screen
3. Grant requested permissions
4. Start managing your emails with AI! 🎉

---

## � Usage Guide

### First-Time Setup
1. Launch NEXUS and click **"Connect Gmail"**
2. Sign in with your Google account
3. Grant necessary permissions
4. Your emails will sync automatically
5. Start exploring AI features!

### Key Workflows

#### 📧 Reading & Analyzing Emails
- Browse emails in the left panel
- Click any email to view full content
- AI features available in the detail view:
  - **Analyze** - Get summary, sentiment, urgency
  - **Generate Reply** - Choose from 4 tones
  - **Extract Tasks** - Auto-create TODO list
  - **Smart Replies** - Quick response suggestions

#### 🎨 Customizing Your Experience
1. Click **Settings** (⚙️) in the top bar
2. **Themes**: Choose from 9 beautiful themes
3. **Display**: Adjust font size and compact mode
4. **Effects**: Toggle animations and glassmorphism
5. **Reading**: Customize line height and column width

#### 🏷️ Organizing with Tags
1. Click **Tags** button in the top bar
2. View all your Gmail labels
3. Click on an email → Select tags to apply
4. Filter emails by clicking tags in the tag panel

#### ⌨️ Keyboard Shortcuts (Fullscreen/Theater Mode)
- `j` or `↓` - Next email
- `k` or `↑` - Previous email
- `h` or `←` - Toggle email list (fullscreen only)
- `l` or `→` - Toggle quick actions (fullscreen only)
- `?` - Show keyboard shortcuts help
- `Esc` - Exit fullscreen/theater mode

📖 **Detailed usage**: See [Features Guide](docs/FEATURES.md)

---

## 📁 Project Structure

```
NEXUS/
├── backend/                    # FastAPI backend
│   ├── main.py                # Legacy API entry point
│   ├── main_v2.py             # V2 API entry point (recommended)
│   ├── src/                   # Refactored service layer
│   │   ├── api/v1/endpoints/  # API route handlers
│   │   ├── core/              # Configuration & exceptions
│   │   ├── models/            # Pydantic models
│   │   ├── services/          # Business logic layer
│   │   └── utils/             # Helper functions
│   ├── routers/               # Legacy direct routers
│   ├── services/              # Legacy services
│   ├── credentials.json       # Gmail OAuth credentials (gitignored)
│   ├── token.json            # OAuth token cache (gitignored)
│   └── requirements.txt       # Python dependencies
│
├── frontend/                   # Next.js 15 frontend
│   └── src/
│       ├── app/               # Next.js App Router
│       │   └── page.tsx       # Main application page
│       ├── components/
│       │   ├── layout/        # Layout components
│       │   │   ├── NexusDashboard.tsx
│       │   │   └── Sidebar.tsx
│       │   ├── email/         # Email components
│       │   │   ├── EmailList.tsx
│       │   │   ├── EmailDetail.tsx
│       │   │   └── EmailContentRenderer.tsx
│       │   ├── ui/            # Reusable UI components
│       │   └── types.ts       # TypeScript definitions
│       └── contexts/          # React contexts
│           ├── ThemeContext.tsx
│           └── LayoutContext.tsx
│
├── docs/                       # Documentation
│   ├── README.md              # Documentation hub
│   ├── FEATURES.md            # Feature showcase
│   ├── API.md                 # API reference
│   ├── DEPLOYMENT.md          # Deployment guide
│   ├── ARCHITECTURE.md        # Technical overview
│   ├── FAQ.md                 # Troubleshooting
│   ├── guides/                # User guides
│   └── architecture/          # Technical deep-dives
│
├── .github/                    # GitHub templates
│   ├── workflows/ci.yml       # CI/CD pipeline
│   ├── ISSUE_TEMPLATE/        # Issue templates
│   └── PULL_REQUEST_TEMPLATE.md
│
├── start.bat                  # Windows quick start
├── start-quick.bat            # Windows rapid launch
├── verify.bat                 # System verification
├── test_setup.py              # Setup validation script
├── .env.example               # Environment template
├── .gitignore                 # Git ignore rules
├── LICENSE                    # MIT License
├── CONTRIBUTING.md            # Contribution guidelines
├── CODE_OF_CONDUCT.md         # Community guidelines
├── SECURITY.md                # Security policy
├── CHANGELOG.md               # Version history
└── README.md                  # This file
```

---

## 🔍 Why NEXUS?

### vs. Traditional Email Clients

| Feature | NEXUS | Gmail | Outlook | Superhuman |
|---------|-------|-------|---------|-----------|
| **AI Processing** | ✅ Local (Free) | ⚠️ Cloud (Limited) | ⚠️ Cloud (Premium) | ✅ Cloud ($30/mo) |
| **Privacy** | ✅ 100% Local | ⚠️ Cloud Processed | ⚠️ Cloud Processed | ⚠️ Cloud Processed |
| **OTP Detection** | ✅ Automatic | ❌ Manual | ❌ Manual | ✅ Yes |
| **Smart Replies** | ✅ 4 Tones | ⚠️ Limited | ❌ No | ✅ Yes |
| **Custom Themes** | ✅ 9 Themes | ⚠️ 2-3 Options | ⚠️ Limited | ⚠️ Limited |
| **Code Highlighting** | ✅ 50+ Languages | ❌ No | ❌ No | ⚠️ Basic |
| **Package Tracking** | ✅ Auto-detect | ⚠️ Manual | ⚠️ Manual | ✅ Yes |
| **Reservation Cards** | ✅ Auto-format | ✅ Yes | ⚠️ Limited | ✅ Yes |
| **Open Source** | ✅ MIT License | ❌ Proprietary | ❌ Proprietary | ❌ Proprietary |
| **Cost** | ✅ Free | ✅ Free* | ⚠️ Freemium | ❌ $30/month |
| **Offline AI** | ✅ Yes | ❌ No | ❌ No | ❌ No |

**NEXUS combines the best features of premium email clients with complete privacy and zero cost.**

---

## 📚 Documentation

### Getting Started
- **[Installation Guide](docs/guides/INSTALLATION_GUIDE.md)** - Complete setup instructions with screenshots
- **[Features Overview](docs/FEATURES.md)** - Comprehensive feature showcase with examples
- **[FAQ](docs/FAQ.md)** - Frequently asked questions and troubleshooting

### For Developers
- **[API Reference](docs/API.md)** - Complete REST API documentation with examples
- **[Architecture Overview](docs/ARCHITECTURE.md)** - System design and technical decisions
- **[Contributing Guidelines](CONTRIBUTING.md)** - How to contribute to NEXUS
- **[Email Renderer Guide](docs/guides/EMAIL_RENDERER_GUIDE.md)** - Deep dive into rendering system

### Deployment & Operations
- **[Deployment Guide](docs/DEPLOYMENT.md)** - Docker, cloud platforms, and self-hosted options
- **[Security Policy](SECURITY.md)** - Security best practices and vulnerability reporting

### Visual Guides
- **[Visual Showcase](docs/guides/VISUAL_SHOWCASE.md)** - Screenshots and feature demonstrations
- **[Professional Layout Guide](docs/guides/PROFESSIONAL_LAYOUT_GUIDE.md)** - UI/UX patterns

📖 **[Full Documentation Index](docs/README.md)**

---

## 🔒 Security & Privacy

NEXUS is designed with security and privacy as top priorities:

### Data Privacy
- **🏠 100% Local Processing** - All AI analysis happens on your machine
- **🔒 No Cloud Storage** - Emails never leave your device
- **📊 Zero Telemetry** - No tracking, analytics, or data collection
- **🔓 Open Source** - Fully transparent and auditable code

### Security Features
- **🛡️ XSS Protection** - DOMPurify sanitization for all HTML content
- **🔐 OAuth2 Authentication** - Secure Gmail integration with token management
- **🖼️ Image Blocking** - External images blocked by default to prevent tracking
- **🔗 Link Warnings** - Alerts for suspicious or external links
- **📝 Scope Control** - Minimal Gmail API permissions requested

### Best Practices
- Regular security audits
- Dependency vulnerability scanning via CI/CD
- Secure credential storage
- HTTPS-only in production
- Rate limiting on API endpoints

📖 **Full security policy**: [SECURITY.md](SECURITY.md)

---

## 🐛 **Troubleshooting**

### **Authentication Issues**
```bash
# Delete token and re-authenticate
rm backend/token.json
# Restart backend and authenticate again
```

### **Ollama Not Running**
```bash
# Check if Ollama is running
ollama list

# Start Ollama
ollama serve

# Pull model if missing
ollama pull llama3.1:8b
```

### **Port Already in Use**
```bash
# Kill process on port 8000 (backend)
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Kill process on port 3000 (frontend)
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

---

## � Screenshots

> *Screenshots coming soon! Help us by contributing screenshots of your favorite NEXUS features.*

**Want to contribute screenshots?**
1. Take screenshots of NEXUS in action
2. Save as high-quality PNG/JPG
3. Open a PR with images in `docs/screenshots/`
4. We'll feature the best ones here!

---

---

## 🎯 Use Cases

### Personal Email Management
- **Inbox Zero**: Use AI batch analysis to quickly triage and organize
- **Package Tracking**: All your deliveries in one place with automatic updates
- **Travel Plans**: Automatic detection of flight, hotel, and event reservations
- **OTP Codes**: Never miss verification codes with instant extraction

### Professional Communication
- **Email Analysis**: Quickly assess urgency and sentiment of client emails
- **Smart Replies**: Generate professional responses in seconds
- **Task Extraction**: Automatically create TODO lists from meeting emails
- **Category Organization**: Keep work and personal emails properly tagged

### Privacy-Conscious Users
- **Local AI Processing**: All analysis happens on your machine
- **No Cloud Dependency**: Works offline after initial email sync
- **Transparent Code**: Fully open source and auditable
- **Secure by Default**: Images blocked, links checked, XSS protected

---

## 🤝 Contributing

We welcome contributions from the community! Whether it's bug fixes, new features, documentation improvements, or translations.

### How to Contribute

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add some AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

Please read our [Contributing Guidelines](CONTRIBUTING.md) for detailed information on:
- Code style and conventions
- Development setup
- Testing requirements
- Pull request process

### Code of Conduct

We are committed to providing a welcoming and inclusive community. Please read our [Code of Conduct](CODE_OF_CONDUCT.md) before contributing.

---

## � Troubleshooting

### Common Issues

**Port Already in Use**
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

**Ollama Connection Failed**
```bash
# Check Ollama status
ollama list

# Start Ollama service
ollama serve

# Pull model if missing
ollama pull llama3.1:8b
```

**Authentication Issues**
```bash
# Delete token and re-authenticate
cd backend
rm token.json
# Restart backend and re-authenticate via web UI
```

📖 **More solutions**: See [FAQ](docs/FAQ.md) for comprehensive troubleshooting.

---

## �️ Roadmap

### v2.0 (Current - Stable)
- ✅ Local AI processing with Ollama
- ✅ Smart email rendering with content detection
- ✅ 9 beautiful themes with glassmorphism
- ✅ Tag system with Gmail label sync
- ✅ AI-powered email analysis and reply generation
- ✅ Privacy-first image handling
- ✅ Comprehensive documentation

### v2.1 (Next Release)
- [ ] Email composition and sending
- [ ] Scheduled email sending
- [ ] Advanced search with filters
- [ ] Email templates
- [ ] Attachment management
- [ ] Dark mode improvements

### v2.2 (Future)
- [ ] Multi-account support
- [ ] Database persistence for caching
- [ ] Mobile responsive improvements
- [ ] Browser extension
- [ ] Smart folders and automation rules
- [ ] Calendar integration

### v3.0 (Long-term)
- [ ] Native mobile apps (iOS/Android)
- [ ] Team features and collaboration
- [ ] Email analytics dashboard
- [ ] Integration with other email providers (Outlook, etc.)

📋 See [CHANGELOG.md](CHANGELOG.md) for version history.

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

**TL;DR**: You can freely use, modify, and distribute this software, even for commercial purposes, as long as you include the original license and copyright notice.

---

## 🙏 Acknowledgments

NEXUS is built on the shoulders of giants. Special thanks to:

### Core Technologies
- **[FastAPI](https://fastapi.tiangolo.com/)** by Sebastián Ramírez - Modern Python web framework
- **[Next.js](https://nextjs.org/)** by Vercel - React framework
- **[Ollama](https://ollama.ai/)** - Local LLM inference
- **[Gmail API](https://developers.google.com/gmail/api)** by Google - Email integration

### Libraries & Tools
- **[Pydantic](https://docs.pydantic.dev/)** - Data validation
- **[Tailwind CSS](https://tailwindcss.com/)** - Utility-first CSS
- **[Framer Motion](https://www.framer.com/motion/)** - Animations
- **[DOMPurify](https://github.com/cure53/DOMPurify)** - XSS sanitization
- **[Marked](https://marked.js.org/)** - Markdown parsing
- **[Lucide](https://lucide.dev/)** - Beautiful icons

### Inspiration
- **Gmail** - For setting the standard in email UX
- **Superhuman** - For showing what's possible with email clients
- **Hey** - For privacy-first email design principles

### Community
- All contributors who have helped improve NEXUS
- The open source community for their amazing tools and libraries
- Everyone who reported bugs, suggested features, or spread the word

---

## 📞 Support & Community

### Get Help
- 📖 **Documentation**: [docs/README.md](docs/README.md)
- ❓ **FAQ**: [docs/FAQ.md](docs/FAQ.md)
- 🐛 **Bug Reports**: [GitHub Issues](https://github.com/Rubin-S/NEXUS/issues/new?template=bug_report.md)
- 💡 **Feature Requests**: [GitHub Issues](https://github.com/Rubin-S/NEXUS/issues/new?template=feature_request.md)
- 💬 **Discussions**: [GitHub Discussions](https://github.com/Rubin-S/NEXUS/discussions)

### Security
Found a security vulnerability? Please review our [Security Policy](SECURITY.md) and report it responsibly via GitHub Security Advisories.

### Stay Updated
- ⭐ **Star this repo** to stay notified of new releases
- 👁️ **Watch** for updates and announcements
- 🔔 Enable notifications for release announcements

---

## 📊 Project Stats

![GitHub stars](https://img.shields.io/github/stars/Rubin-S/NEXUS?style=social)
![GitHub forks](https://img.shields.io/github/forks/Rubin-S/NEXUS?style=social)
![GitHub watchers](https://img.shields.io/github/watchers/Rubin-S/NEXUS?style=social)

**Status**: ✅ Production Ready  
**Version**: 2.0.0  
**Last Updated**: October 7, 2025  
**Maintained**: ✅ Yes

---

<div align="center">

### Built with ❤️ for better email management

**[⬆ Back to Top](#-nexus)**

*If you find NEXUS useful, please consider starring ⭐ the repository!*

</div>
