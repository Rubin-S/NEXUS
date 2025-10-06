# NEXUS Architecture Overview

This document provides a comprehensive technical overview of NEXUS architecture, design decisions, and implementation details.

## 🏗️ System Architecture

### High-Level Overview

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend                             │
│  ┌────────────┐  ┌────────────┐  ┌────────────────────┐    │
│  │ Next.js 15 │  │ React 19   │  │ Tailwind CSS 4     │    │
│  │ (SSR/CSR)  │  │ Components │  │ Theme System       │    │
│  └────────────┘  └────────────┘  └────────────────────┘    │
└───────────────────────────┬─────────────────────────────────┘
                            │ REST API (HTTP/JSON)
┌───────────────────────────┴─────────────────────────────────┐
│                     Backend API Layer                        │
│  ┌─────────────────────────────────────────────────────┐    │
│  │           FastAPI 2.0 (Async Python)                │    │
│  │  ┌──────────────┐  ┌──────────────┐                │    │
│  │  │ V1 Endpoints │  │ Legacy API   │                │    │
│  │  │ (Service     │  │ (Direct      │                │    │
│  │  │  Layer)      │  │  Routers)    │                │    │
│  │  └──────────────┘  └──────────────┘                │    │
│  └─────────────────────────────────────────────────────┘    │
└───────────────────────────┬─────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
┌───────▼────────┐ ┌────────▼────────┐ ┌───────▼────────┐
│  Gmail API     │ │   Ollama AI     │ │ File Storage   │
│  (OAuth2)      │ │ (Local LLM)     │ │ (Credentials)  │
│                │ │                 │ │                │
│ - Email CRUD   │ │ - Analysis      │ │ - token.json   │
│ - Labels       │ │ - Reply Gen     │ │ - credentials  │
│ - Search       │ │ - Summarization │ │                │
└────────────────┘ └─────────────────┘ └────────────────┘
```

---

## 🎯 Core Components

### Frontend Architecture

#### Technology Stack
- **Framework**: Next.js 15 (React 19, App Router)
- **Language**: TypeScript 5.x
- **Styling**: Tailwind CSS 4, Custom theme system
- **State Management**: React Context API (no external state library)
- **Animation**: Framer Motion
- **Icons**: Lucide React

#### Key Components

**1. NexusDashboard** (`components/layout/NexusDashboard.tsx`)
- Root orchestration component
- Manages authentication state
- Controls layout and view modes
- Coordinates email list and detail views

**2. EmailContentRenderer** (`components/email/EmailContentRenderer.tsx`)
- Advanced email rendering engine
- Multi-format support (HTML, Markdown, Plain Text)
- Smart content detection (OTP, offers, reservations, tracking)
- Security features (XSS prevention, image blocking)
- Theme-aware rendering

**3. EmailDetail** (`components/email/EmailDetail.tsx`)
- Email detail view controller
- AI feature integration
- Tag management
- Keyboard navigation
- View mode handling

**4. EmailList** (`components/email/EmailList.tsx`)
- Intelligent email grouping
- Virtual scrolling (future optimization)
- Tag/label display
- Read/unread indicators

**5. Sidebar** (`components/layout/Sidebar.tsx`)
- Category navigation
- AI automation controls
- Focus mode toggles
- Layout presets

#### Design Patterns

**Component Composition**:
```typescript
<ThemeProvider>
  <LayoutProvider>
    <NexusDashboard>
      <Sidebar />
      <EmailList />
      <EmailDetail>
        <EmailContentRenderer />
      </EmailDetail>
    </NexusDashboard>
  </LayoutProvider>
</ThemeProvider>
```

**Context Architecture**:
- `ThemeContext`: Theme, customization, animations
- `LayoutContext`: Panel visibility, layout presets, productivity settings

**Data Flow**:
1. User action triggers event handler
2. Handler calls API via fetch
3. Response updates local state
4. React re-renders affected components
5. Context propagates global changes

---

### Backend Architecture

#### Technology Stack
- **Framework**: FastAPI 2.0
- **Language**: Python 3.11+
- **Async**: asyncio, aiohttp
- **Validation**: Pydantic v2
- **API Docs**: OpenAPI/Swagger (auto-generated)

#### Two-Tier Architecture

**1. Legacy API** (`backend/main.py`)
- Direct router integration
- Simple endpoint definitions
- Minimal abstraction
- Maintained for compatibility

**2. V2 API** (`backend/main_v2.py`) - **Recommended**
- Service layer architecture
- Better separation of concerns
- Comprehensive error handling
- Response caching support

#### Service Layer Pattern

```
┌─────────────────────────────────────────┐
│         API Endpoints (FastAPI)          │
│  - Request validation (Pydantic)        │
│  - Response serialization               │
│  - Error handling                       │
└──────────────┬──────────────────────────┘
               │
┌──────────────▼──────────────────────────┐
│          Service Layer                   │
│  - Business logic                       │
│  - Data transformation                  │
│  - Integration orchestration            │
└──────────────┬──────────────────────────┘
               │
    ┌──────────┼──────────┐
    │          │          │
┌───▼────┐ ┌──▼─────┐ ┌──▼──────┐
│ Gmail  │ │ Ollama │ │ Utils   │
│ Service│ │ Service│ │ Module  │
└────────┘ └────────┘ └─────────┘
```

#### Key Services

**1. GmailService** (`src/services/gmail_service.py`)
- OAuth2 authentication flow
- Email CRUD operations
- Label/tag management
- Search functionality
- Token caching and refresh

**2. AIService** (`src/services/ai_service.py`)
- LLM interaction layer
- Prompt engineering
- Response parsing
- JSON extraction
- Error fallbacks

**3. EmailService** (`src/services/email_service.py`)
- Email business logic
- Data transformation
- Batch operations
- Caching layer

**4. OllamaService** (`services/ollama_service.py` - Legacy)
- Direct Ollama API calls
- Model management
- Analysis functions

---

## 🔐 Security Architecture

### Authentication Flow

```
1. User clicks "Connect Gmail"
   ↓
2. Backend redirects to Google OAuth2
   ↓
3. User authorizes app
   ↓
4. Google redirects to callback with code
   ↓
5. Backend exchanges code for tokens
   ↓
6. Tokens saved to token.json
   ↓
7. Frontend receives auth confirmation
   ↓
8. Subsequent requests use stored tokens
```

### Security Measures

**Frontend**:
- XSS prevention via DOMPurify
- External image blocking by default
- Link preview before navigation
- Content Security Policy headers

**Backend**:
- OAuth2 token management
- Rate limiting per IP
- CORS configuration
- Input validation via Pydantic
- SQL injection prevention (no direct DB queries)

**Data Privacy**:
- Local AI processing (no cloud)
- Credentials stored locally only
- No telemetry or tracking
- Open source transparency

---

## 📊 Data Flow

### Email Retrieval Flow

```
Frontend                Backend              Gmail API
   │                       │                    │
   │─────GET /emails──────>│                    │
   │                       │                    │
   │                       │────List Messages──>│
   │                       │<───Message IDs─────│
   │                       │                    │
   │                       │────Get Details────>│
   │                       │<───Email Data──────│
   │                       │                    │
   │<────Email List────────│                    │
   │                       │                    │
```

### AI Analysis Flow

```
Frontend              Backend               Ollama
   │                     │                    │
   │──POST /ai/summarize>│                    │
   │  {subject, body}    │                    │
   │                     │                    │
   │                     │──Generate Request──>│
   │                     │  (Prompt + Content)│
   │                     │                    │
   │                     │<──LLM Response─────│
   │                     │  (JSON text)       │
   │                     │                    │
   │                     │──Parse JSON────────┤
   │                     │                    │
   │<──Analysis Result───│                    │
   │  {sentiment, etc}   │                    │
```

---

## 🎨 Theme System Architecture

### Theme Structure

```typescript
interface ThemeConfig {
  primary: string;      // Primary color
  secondary: string;    // Secondary color
  background: string;   // Background gradient
  accent: string;       // Accent color
  text: string;        // Text color
  glassBg: string;     // Glass background
  glassAccent: string; // Glass accent
}
```

### Theme Application Pipeline

1. User selects theme → Context updates
2. ThemeProvider propagates config
3. Components consume via `useTheme()`
4. CSS variables updated dynamically
5. Tailwind classes applied conditionally
6. Glassmorphism calculated via `useGlassmorphism()`

### Customization System

**Multipliers**:
- `fontSize`: 0.875 (small) | 1 (normal) | 1.125 (large)
- `spacingMultiplier`: 0.75 (compact) | 1 (normal)
- `transitionDuration`: 0s (disabled) | 0.2s (enabled)

---

## 🚀 Performance Optimizations

### Frontend

**1. Code Splitting**
- Next.js automatic code splitting
- Dynamic imports for heavy components
- Route-based splitting

**2. Rendering Optimization**
- React.memo for expensive components
- useMemo for computed values
- useCallback for stable references
- Virtual scrolling (planned)

**3. Asset Optimization**
- Image lazy loading
- External image blocking
- CDN integration (configurable)
- Tailwind CSS purging

**4. Caching Strategy**
- Analysis results cached in state
- API responses cached (future)
- Browser cache headers

### Backend

**1. Async Operations**
- FastAPI native async support
- Async Gmail API calls
- Concurrent request handling

**2. Connection Pooling**
- HTTP client reuse
- Persistent connections
- Request batching

**3. Response Optimization**
- Pydantic serialization
- Gzip compression
- Streaming responses (future)

---

## 🔧 Configuration Management

### Environment Variables

**Backend** (`.env`):
```ini
# Server
HOST=0.0.0.0
PORT=8000
DEBUG=false

# Gmail API
GMAIL_CREDENTIALS_PATH=credentials.json

# Ollama
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1:8b

# Security
SECRET_KEY=your-secret-key
BACKEND_CORS_ORIGINS=http://localhost:3000
```

**Frontend** (`next.config.ts`):
```typescript
module.exports = {
  env: {
    NEXT_PUBLIC_API_URL: process.env.NEXT_PUBLIC_API_URL,
  },
};
```

---

## 🗄️ Data Storage

### Current Implementation

**Token Storage** (`backend/token.json`):
- Gmail OAuth tokens
- Refresh tokens
- Expiry timestamps

**Credentials** (`backend/credentials.json`):
- Gmail API client ID
- Client secret
- OAuth redirect URIs

### Future Database Schema

```sql
-- Users
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email VARCHAR(255) UNIQUE,
  created_at TIMESTAMP
);

-- Email Cache
CREATE TABLE emails (
  id VARCHAR(255) PRIMARY KEY,
  user_id UUID REFERENCES users(id),
  subject TEXT,
  body TEXT,
  from_email VARCHAR(255),
  received_at TIMESTAMP,
  cached_at TIMESTAMP
);

-- Analysis Cache
CREATE TABLE analyses (
  id UUID PRIMARY KEY,
  email_id VARCHAR(255) REFERENCES emails(id),
  sentiment VARCHAR(50),
  urgency VARCHAR(50),
  category VARCHAR(50),
  summary TEXT,
  analyzed_at TIMESTAMP
);
```

---

## 📈 Scalability Considerations

### Current Limitations
- Single-user design (one Gmail account)
- File-based token storage
- No persistent email cache
- Synchronous analysis operations

### Future Enhancements

**1. Multi-User Support**
- User authentication system
- Database for user management
- Per-user token storage
- Tenant isolation

**2. Performance Scaling**
- Redis caching layer
- Background job processing (Celery)
- Email prefetching
- Analysis queue system

**3. High Availability**
- Load balancing
- Database replication
- Stateless backend design
- CDN for static assets

---

## 🧪 Testing Strategy

### Frontend Testing
- **Unit Tests**: Jest + React Testing Library
- **Component Tests**: Storybook
- **E2E Tests**: Playwright (future)

### Backend Testing
- **Unit Tests**: pytest
- **Integration Tests**: TestClient (FastAPI)
- **API Tests**: Postman/Newman

### CI/CD Pipeline
```yaml
Lint → Test → Build → Deploy
  ↓      ↓      ↓       ↓
ESLint  Jest  Next.js  Vercel
flake8  pytest Docker  Railway
```

---

## 🔄 API Versioning Strategy

### Current Approach
- **Legacy**: `/api/*` (no version prefix)
- **V2**: `/api/v1/*` (explicit versioning)

### Future Versions
- `/api/v2/*` - Breaking changes
- Deprecation warnings in responses
- Migration guides provided
- Sunset timeline communicated

---

## 📝 Design Decisions

### Why FastAPI?
- Native async support
- Automatic OpenAPI docs
- Pydantic integration
- High performance
- Type safety

### Why Next.js 15?
- Server-side rendering
- App Router (React Server Components)
- API routes capability
- Automatic code splitting
- Production optimizations

### Why Local AI (Ollama)?
- Privacy-first approach
- No API costs
- No rate limits
- Offline capability
- Full control

### Why No Database (Yet)?
- Simplifies initial setup
- Reduces dependencies
- Gmail is source of truth
- Suitable for single-user
- Easy migration path when needed

---

## 🛠️ Development Workflow

```
1. Feature Planning
   ├── GitHub Issue
   └── Architecture Design
       ↓
2. Development
   ├── Feature Branch
   ├── Local Testing
   └── Code Review
       ↓
3. Testing
   ├── Unit Tests
   ├── Integration Tests
   └── Manual Testing
       ↓
4. Deployment
   ├── Merge to Main
   ├── CI/CD Pipeline
   └── Production Deploy
       ↓
5. Monitoring
   ├── Error Tracking
   ├── Performance Metrics
   └── User Feedback
```

---

## 📚 Further Reading

- [Features Guide](FEATURES.md) - User-facing features
- [API Reference](API.md) - Complete API docs
- [Deployment Guide](DEPLOYMENT.md) - Production deployment
- [Email Renderer Guide](guides/EMAIL_RENDERER_GUIDE.md) - Rendering deep dive

---

## 🤝 Contributing to Architecture

When proposing architecture changes:

1. Open a GitHub discussion
2. Explain rationale and trade-offs
3. Provide migration path
4. Update this document
5. Submit PR with implementation

See [CONTRIBUTING.md](../CONTRIBUTING.md) for details.
