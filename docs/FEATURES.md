# NEXUS Features Guide

NEXUS is an AI-powered email management system that transforms how you interact with your inbox. This guide showcases all major features with examples and use cases.

## 🤖 AI-Powered Features

### Smart Email Analysis
Automatically analyze emails to extract key information:

- **Sentiment Analysis**: Detect positive, negative, or neutral tone
- **Urgency Detection**: Identify time-sensitive emails (high, medium, low)
- **Category Classification**: Auto-categorize as work, personal, promotional, etc.
- **Action Item Extraction**: Automatically detect tasks and TODOs

**Example Use Case**: Quickly triage your inbox by urgency and sentiment, focusing on high-priority items first.

### Intelligent Reply Generation
Generate context-aware replies in 4 different tones:

1. **Professional** - Formal business communication
2. **Casual** - Friendly, relaxed tone
3. **Concise** - Brief, to-the-point responses
4. **Enthusiastic** - Warm and engaging

**Example Use Case**: Generate a professional reply to a client email, then switch to casual for responding to colleagues.

### Smart Email Search
Semantic search powered by local LLM:

- Natural language queries
- Context-aware results
- Intent detection
- No cloud processing (privacy-first)

**Example Use Case**: Search "meeting with Sarah last week" instead of complex filters.

### Batch Operations
Process multiple emails simultaneously:

- Batch analysis for inbox triage
- Bulk categorization
- Mass reply generation
- Smart prioritization

**Example Use Case**: Analyze 50 unread emails in one click, sort by urgency.

## 📧 Advanced Email Rendering

### Multi-Format Support
Seamlessly render various email formats:

- **HTML Emails**: Full CSS styling with security sandboxing
- **Markdown**: Clean rendering with syntax highlighting
- **Plain Text**: Enhanced readability with smart formatting
- **Mixed Content**: Intelligently handles hybrid formats

### Smart Content Detection

#### OTP & Verification Codes
- Automatic detection of one-time passwords
- Prominent display with copy-to-clipboard
- Pattern recognition for various formats (6-digit, alphanumeric)
- Visual highlighting for easy spotting

**Example**: 
```
Your verification code is: 123456
→ Displays as highlighted banner with copy button
```

#### Offer & Promotion Detection
- Identifies discount codes and promotions
- Highlights savings and expiration dates
- Quick-copy coupon codes
- Visual cards for easy scanning

**Example**:
```
Use code SAVE20 for 20% off!
→ Displays as attractive offer card with copy button
```

#### Travel & Reservations
Automatically detects and formats:

- **Flight Bookings**: Flight number, departure/arrival, airline
- **Hotel Reservations**: Check-in/out dates, hotel name, confirmation
- **Restaurant Bookings**: Date, time, location, party size
- **Event Tickets**: Event name, venue, date/time

**Example**: Flight confirmation email shows structured card with all details, add-to-calendar button.

#### Tracking Numbers
- Detects shipping/delivery tracking numbers
- Identifies carrier (UPS, FedEx, USPS, DHL, etc.)
- Direct links to tracking pages
- Visual badges for easy identification

**Example**: "Your package 1Z999AA10123456784 is on the way" → Shows UPS badge with tracking link.

### Privacy & Security Features

#### Image Blocking
- All external images blocked by default
- Prevents tracking pixels
- Manual load option per image
- Lazy loading for performance
- Privacy warnings for external content

#### Link Safety
- External link warnings
- Preview URLs before clicking
- Suspicious link detection
- Visual indicators for external/internal links

#### Content Sanitization
- XSS prevention via DOMPurify
- Script tag removal
- Dangerous attribute filtering
- Safe HTML rendering

### Reading Experience

#### Customizable Reading Preferences
- **Font Scale**: Adjust text size (85% - 125%)
- **Column Width**: Narrow, normal, wide layouts
- **Line Height**: Comfortable spacing options
- **Typography**: Serif vs sans-serif
- **Focus Mode**: Distraction-free reading

#### Reading Statistics
- Word count
- Estimated reading time
- Complexity analysis
- Visual progress indicators

#### Code Block Support
- Syntax highlighting for 50+ languages
- Line numbers
- Copy-to-clipboard
- Theme-aware styling

## 🎨 Theme System

### 9 Beautiful Themes
1. **Aurora** - Purple gradient with glassmorphism
2. **Ocean** - Blue depths with wave accents
3. **Forest** - Green nature tones
4. **Sunset** - Warm orange/pink gradients
5. **Midnight** - Dark blue professional
6. **Cyberpunk** - Neon pink/purple futuristic
7. **Monochrome** - Classic black/white minimalist
8. **Lavender** - Soft purple/pink calming
9. **Ember** - Red/orange energetic

### Theme Features
- Glassmorphism effects
- Smooth transitions
- Dark/light mode variants
- Customizable opacity
- Animation controls

## 🏷️ Tag Management System

### Gmail Label Integration
- Sync with existing Gmail labels
- Color-coded organization
- Quick filtering by tag
- Bulk tagging operations
- Tag-based search

### Smart Tag Suggestions
- AI-powered categorization
- Auto-tagging based on content
- Learning from your patterns

## 📊 Productivity Features

### Email Analytics
- Unread count by category
- Response time tracking
- Email volume trends
- Category distribution

### Focus Modes
- **Distraction-Free Reading**: Hide sidebars, focus on content
- **Theater Mode**: Expanded view with minimal UI
- **Fullscreen Mode**: Immersive reading experience

### Keyboard Shortcuts
- **j/k or ↑/↓**: Navigate emails (fullscreen/theater mode)
- **h/l or ←/→**: Toggle panels (fullscreen mode)
- **?**: Show help overlay
- **Esc**: Exit fullscreen/theater mode

### Layout Presets
- **Default**: Balanced 3-column layout
- **Focus**: Minimal distractions, centered content
- **Power User**: Maximum information density
- **Reading**: Optimized for email consumption

## 🔄 Email Operations

### Category Filtering
- **Inbox**: Primary incoming emails
- **Sent**: Your outgoing messages
- **Drafts**: Work in progress
- **Starred**: Important/flagged emails
- **Snoozed**: Temporarily hidden
- **Spam**: Filtered junk
- **Trash**: Deleted items

### Quick Actions
- Star/unstar emails
- Mark read/unread
- Archive/delete
- Move to folder
- Apply labels

### Smart Prioritization
- AI-powered importance ranking
- Urgent email highlighting
- VIP sender detection
- Follow-up reminders

## 🔒 Privacy & Local Processing

### Local AI Processing
- All AI features run on your machine
- No data sent to cloud services
- Powered by Ollama (local LLM)
- Your emails stay private

### Secure Authentication
- OAuth2 with Gmail
- Token-based authentication
- Secure credential storage
- Session management

### No Tracking
- No analytics or telemetry
- No third-party cookies
- Privacy-first design
- Open source transparency

## 🚀 Performance

### Fast & Efficient
- Lazy loading for images
- Virtual scrolling for large lists
- Analysis caching (no re-processing)
- Optimized rendering pipeline

### Responsive Design
- Works on desktop, tablet, mobile
- Adaptive layouts
- Touch-friendly controls
- Progressive enhancement

## 🔧 Customization

### UI Customization
- Font size adjustment
- Compact vs comfortable spacing
- Animation speed control
- Panel visibility toggles

### AI Model Selection
- Choose your preferred LLM
- Configurable via environment variables
- Support for various Ollama models

### API Configuration
- Adjustable rate limiting
- CORS configuration
- Timeout settings
- Cache duration

## 📱 Integration

### Gmail API
- Full Gmail integration
- Bidirectional sync
- Label management
- Send/receive emails

### Ollama AI
- Local LLM integration
- Model switching
- Prompt customization
- Temperature control

## 🎯 Use Cases

### Personal Email Management
- Triage personal inbox efficiently
- Auto-categorize newsletters vs important emails
- Quick replies to friends and family
- Track packages and reservations

### Professional Communication
- Prioritize client emails
- Generate professional responses
- Extract action items from meetings
- Search past conversations semantically

### Newsletter Reading
- Focus mode for long-form content
- Smart offer extraction
- Quick unsubscribe detection
- Reading time estimation

### E-commerce
- Track all your orders in one place
- Automatic shipping updates
- Coupon code extraction
- Delivery notifications

## 💡 Tips & Best Practices

### Getting Started
1. Authenticate with Gmail
2. Let NEXUS sync your emails
3. Try AI analysis on a few emails
4. Explore different themes
5. Customize reading preferences

### Power User Tips
- Use keyboard shortcuts in fullscreen mode
- Create custom tags for project organization
- Use batch analysis for inbox zero
- Enable focus mode for deep reading
- Try different themes for time of day

### Privacy Tips
- Keep external images blocked
- Review links before clicking
- Use local AI processing only
- Regularly clear analysis cache
- Review security settings

## 🆕 Coming Soon

Features in development:
- Email templates
- Scheduled sending
- Advanced search filters
- Email snoozing
- Smart notifications
- Mobile app
- Browser extension

---

**Need Help?** Check out the [FAQ](FAQ.md) or [Installation Guide](guides/INSTALLATION_GUIDE.md).

**Want to Contribute?** See [CONTRIBUTING.md](../CONTRIBUTING.md) for guidelines.
