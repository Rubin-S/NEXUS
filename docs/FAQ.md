# NEXUS FAQ

Frequently asked questions about NEXUS installation, configuration, and usage.

## 🚀 Getting Started

### What is NEXUS?

NEXUS is an AI-powered email management system that enhances your Gmail experience with local AI processing, smart content detection, and beautiful theming. It's privacy-first, open-source, and runs entirely on your machine.

### What are the system requirements?

**Minimum**:
- Python 3.9+
- Node.js 18+
- 8GB RAM (for Ollama)
- 10GB free disk space
- Windows 10/11, macOS 11+, or Ubuntu 20.04+

**Recommended**:
- Python 3.11+
- Node.js 18+
- 16GB RAM
- 20GB free disk space
- GPU for faster AI processing (optional)

### How do I install NEXUS?

See the complete [Installation Guide](guides/INSTALLATION_GUIDE.md). Quick summary:

1. Clone the repository
2. Install Python and Node.js dependencies
3. Install and configure Ollama
4. Setup Gmail API credentials
5. Run startup scripts

```bash
git clone https://github.com/Rubin-S/NEXUS.git
cd NEXUS
# Follow Installation Guide for detailed steps
```

### Is NEXUS free?

Yes! NEXUS is completely free and open-source under the MIT License. There are no subscription fees, API costs, or hidden charges.

---

## 🔐 Authentication & Security

### How do I get Gmail API credentials?

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project or select existing
3. Enable Gmail API
4. Create OAuth 2.0 credentials
5. Download as `credentials.json`
6. Place in `backend/` directory

See [Installation Guide](guides/INSTALLATION_GUIDE.md#gmail-api-setup) for detailed steps with screenshots.

### Is my email data safe?

Yes! NEXUS is designed with privacy as a priority:

- **Local Processing**: All AI analysis happens on your machine
- **No Cloud**: Your emails never leave your device
- **No Tracking**: No telemetry, analytics, or tracking
- **Open Source**: Code is public and auditable
- **Encrypted Storage**: OAuth tokens stored securely

### What permissions does NEXUS need?

NEXUS requests these Gmail permissions:
- `gmail.readonly`: Read emails (required)
- `gmail.labels`: Manage labels/tags (optional)
- `gmail.modify`: Mark read/unread, star emails (optional)

You can revoke permissions anytime in your [Google Account settings](https://myaccount.google.com/permissions).

### Can I use NEXUS with multiple Gmail accounts?

Currently, NEXUS supports one Gmail account at a time. Multi-account support is planned for a future release. You can switch accounts by deleting `token.json` and re-authenticating.

---

## 🤖 AI Features

### What AI models does NEXUS use?

NEXUS uses Ollama for local LLM processing. Default model is `llama3.1:8b`. You can configure different models via environment variables:

```bash
OLLAMA_MODEL=gemma2:9b
```

Supported models: Any Ollama-compatible model (llama3, gemma2, mistral, etc.)

### Why is AI analysis slow?

AI analysis speed depends on:

1. **Model Size**: Larger models = slower but more accurate
2. **Hardware**: CPU vs GPU (GPU is 10-100x faster)
3. **First Run**: Model loading takes time initially

**Solutions**:
- Use smaller models (`llama3.1:8b` → `gemma2:2b`)
- Enable GPU acceleration in Ollama
- Analysis results are cached (only slow once per email)

### Can I use cloud AI APIs instead?

Currently, NEXUS is designed for local AI processing. Cloud API integration (OpenAI, Anthropic) is possible but not implemented. This is intentional to maintain privacy. Consider contributing if you need this feature!

### What happens if Ollama is not running?

NEXUS will show an error and AI features won't work. Email reading and management still function normally. Start Ollama:

```bash
ollama serve
```

Or use the startup scripts which handle this automatically.

---

## 🎨 Themes & Customization

### How do I change themes?

Click the **Settings** icon (gear) in the top bar → **Themes** section → Select from 9 available themes. Changes apply instantly.

### Can I create custom themes?

Yes! Edit `frontend/src/contexts/ThemeContext.tsx` and add your theme to the `themes` object:

```typescript
myTheme: {
  primary: '#your-color',
  secondary: '#your-color',
  // ... other colors
}
```

We welcome theme contributions! See [CONTRIBUTING.md](../CONTRIBUTING.md).

### Why do some themes look glitchy?

Ensure your browser supports:
- CSS backdrop-filter (glassmorphism)
- CSS custom properties (variables)

Update to the latest Chrome, Firefox, Edge, or Safari.

---

## 📧 Email Management

### Can I send emails from NEXUS?

Currently, NEXUS is read-only with label management. Sending emails is planned for a future release. For now, use generated replies by copying them to Gmail.

### Why aren't my emails loading?

**Troubleshooting**:

1. **Check authentication**: Visit Settings → Verify Gmail is connected
2. **Check backend**: Ensure backend is running (`http://localhost:8000/api/v1/health`)
3. **Check token**: Delete `backend/token.json` and re-authenticate
4. **Check internet**: Gmail API requires internet connection
5. **Check logs**: Look at terminal output for errors

### Can I use NEXUS offline?

Partially. AI analysis works offline (local Ollama), but email fetching requires internet (Gmail API). Once emails are loaded, reading and analysis work offline.

### How do tags/labels work?

NEXUS syncs with your Gmail labels. Any changes you make in NEXUS reflect in Gmail and vice versa. Create labels in Gmail, and they'll appear in NEXUS automatically.

---

## 🔧 Technical Issues

### "Port already in use" error

Kill the process using the port:

**Windows**:
```bash
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

**Linux/Mac**:
```bash
lsof -ti:8000 | xargs kill -9
```

Or change the port in `.env`:
```bash
PORT=8001
```

### Frontend won't start

```bash
# Clear cache and reinstall
cd frontend
rm -rf node_modules .next
npm install
npm run dev
```

### Backend won't start

```bash
# Verify Python environment
cd backend
python --version  # Should be 3.9+

# Reinstall dependencies
pip install -r requirements.txt

# Check for errors
python main_v2.py
```

### "Module not found" errors

**Python**:
```bash
cd backend
pip install -r requirements.txt
```

**Node.js**:
```bash
cd frontend
npm install
```

### Ollama connection errors

```bash
# Check if Ollama is running
ollama list

# Start Ollama service
ollama serve

# Pull required model
ollama pull llama3.1:8b

# Test Ollama
curl http://localhost:11434/api/tags
```

### Database/token.json corruption

If authentication breaks:

```bash
# Delete and regenerate token
cd backend
rm token.json
# Re-authenticate via web interface
```

---

## 🚀 Performance

### How can I make NEXUS faster?

**Frontend**:
- Disable animations (Settings → Animations → Off)
- Use compact mode (Settings → Compact Mode)
- Close unused panels

**Backend**:
- Use smaller AI models
- Increase Uvicorn workers
- Enable caching

**Ollama**:
- Use GPU acceleration
- Use quantized models (faster, less accurate)
- Increase context window

### How much RAM does NEXUS use?

**Typical Usage**:
- Frontend: ~200-300MB
- Backend: ~100-200MB
- Ollama: 4-8GB (depends on model)

**Total**: ~5-9GB RAM

### Can I run NEXUS on a Raspberry Pi?

Yes, but with limitations:
- Use small AI models (< 4B parameters)
- Expect slower AI analysis
- May need additional cooling
- Raspberry Pi 4 (8GB) minimum recommended

---

## 🛠️ Development

### How do I contribute?

See [CONTRIBUTING.md](../CONTRIBUTING.md) for guidelines. Quick start:

1. Fork the repository
2. Create feature branch
3. Make changes with tests
4. Submit pull request
5. Respond to review feedback

### Where should I report bugs?

Open an issue on [GitHub](https://github.com/Rubin-S/NEXUS/issues) with:
- Clear description
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python/Node versions)
- Logs/screenshots

### How do I run tests?

**Backend**:
```bash
cd backend
pytest tests/
```

**Frontend**:
```bash
cd frontend
npm test
```

### How is the project structured?

```
NEXUS/
├── backend/        # FastAPI backend
│   ├── src/       # V2 service layer
│   └── routers/   # Legacy direct routers
├── frontend/       # Next.js frontend
│   └── src/
│       ├── app/           # Next.js pages
│       └── components/    # React components
└── docs/          # Documentation
```

See [ARCHITECTURE.md](ARCHITECTURE.md) for detailed overview.

---

## 📱 Features

### What email formats are supported?

NEXUS supports:
- HTML emails (with CSS)
- Plain text emails
- Markdown emails
- Mixed format emails

All rendered securely with XSS prevention.

### What gets auto-detected in emails?

- **OTP codes**: 6-digit, alphanumeric verification codes
- **Offers**: Discount codes, promotions, expiry dates
- **Reservations**: Flights, hotels, restaurants, events
- **Tracking numbers**: UPS, FedEx, USPS, DHL, etc.
- **Code blocks**: Syntax highlighting for 50+ languages

### Can I disable image loading?

Yes, external images are **blocked by default** for privacy. Click "Load Images" button to display them manually per email.

### What keyboard shortcuts are available?

**Fullscreen/Theater Mode**:
- `j` or `↓`: Next email
- `k` or `↑`: Previous email
- `Esc`: Exit fullscreen

**Fullscreen Only**:
- `h` or `←`: Toggle email list
- `l` or `→`: Toggle quick actions
- `?`: Show help

---

## 🌐 Deployment

### Can I deploy NEXUS to the cloud?

Yes! See [DEPLOYMENT.md](DEPLOYMENT.md) for guides on:
- Docker deployment
- Heroku
- Vercel + Railway
- Self-hosted VPS

**Note**: Cloud deployment requires setting up Ollama on a server with sufficient resources.

### What about mobile apps?

Mobile apps are planned but not yet available. The web interface is responsive and works on mobile browsers.

### Can I use NEXUS for my team?

Currently, NEXUS is single-user. Multi-user/team features are planned for future releases. You can deploy separate instances per user.

---

## 💡 Best Practices

### Recommended workflow?

1. **Triage**: Use AI batch analysis to prioritize inbox
2. **Focus**: Enable theater mode for important emails
3. **Organize**: Apply tags for categorization
4. **Respond**: Use AI reply generation as starting point
5. **Archive**: Keep inbox clean with quick actions

### How often should I update?

Check for updates weekly:

```bash
git pull origin main
cd backend && pip install -r requirements.txt
cd ../frontend && npm install
```

Subscribe to GitHub releases for notifications.

### Should I modify the code?

Yes! NEXUS is open source. Common customizations:
- Add new themes
- Customize AI prompts
- Add integrations
- Improve UI components

Please contribute improvements back to the project!

---

## 🆘 Getting Help

### Where can I get support?

1. **Documentation**: Check [docs/](.) first
2. **GitHub Issues**: Report bugs or request features
3. **Discussions**: Ask questions in GitHub Discussions
4. **Email**: Contact maintainers (see README.md)

### How do I debug issues?

**Enable debug logging**:

Backend (`.env`):
```bash
DEBUG=true
LOG_LEVEL=DEBUG
```

Frontend:
```bash
NODE_ENV=development
```

Check logs:
```bash
# Backend
tail -f backend/logs/app.log

# Frontend
npm run dev  # Logs to terminal
```

### Something is broken, what do I do?

1. **Check logs** for error messages
2. **Search issues** on GitHub
3. **Try clean install** (delete node_modules, venv, reinstall)
4. **Ask for help** via GitHub Issues with:
   - Error messages
   - Steps to reproduce
   - Environment details

---

## 📊 Metrics & Analytics

### Does NEXUS collect any data?

**No.** NEXUS does not collect, transmit, or store any analytics, telemetry, or usage data. Everything stays on your machine.

### Can I track my email habits?

Currently, NEXUS doesn't persist analytics. This feature is planned (optional, local-only storage). You'll be able to track:
- Emails per day
- Response times
- Category distribution
- Reading patterns

---

## 🔮 Roadmap

### What features are coming next?

See [CHANGELOG.md](../CHANGELOG.md) for roadmap. Highlights:

- **v2.1**: Email sending, scheduled sending
- **v2.2**: Advanced filters, smart folders
- **v2.3**: Mobile apps
- **v3.0**: Multi-user support, team features

### Can I request features?

Absolutely! Open a [feature request](https://github.com/Rubin-S/NEXUS/issues/new?template=feature_request.md) with:
- Clear use case
- Expected behavior
- Why it's valuable
- Willingness to contribute

---

## 📚 Additional Resources

- [Installation Guide](guides/INSTALLATION_GUIDE.md)
- [Features Overview](FEATURES.md)
- [API Reference](API.md)
- [Architecture Overview](ARCHITECTURE.md)
- [Deployment Guide](DEPLOYMENT.md)
- [Contributing Guidelines](../CONTRIBUTING.md)

---

**Still have questions?** Open a [GitHub Discussion](https://github.com/Rubin-S/NEXUS/discussions) or [Issue](https://github.com/Rubin-S/NEXUS/issues)!
