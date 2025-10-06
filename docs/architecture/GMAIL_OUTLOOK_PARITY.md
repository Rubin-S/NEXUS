# Gmail/Outlook Feature Parity Roadmap

## Current State Assessment
**NEXUS** has strong AI capabilities but lacks many core email client features that users expect from Gmail/Outlook. This document outlines the path to feature parity.

---

## 🔴 CRITICAL PRIORITY (Must Have)

### 1. Enhanced Image Rendering & Security ⭐⭐⭐⭐⭐
**Current Gap**: No image handling whatsoever
**Gmail/Outlook Features**:
- Load images with privacy protection (proxy server)
- Show image placeholders with "Load images" button
- Lazy loading for performance
- Zoom/fullscreen image view
- Image gallery for multiple images
- Warning for external images
- Download all images button

**Implementation**:
```typescript
// EmailContentRenderer.tsx additions
interface ImageInfo {
  src: string;
  alt: string;
  isExternal: boolean;
  isBlocked: boolean;
}

const [imagesBlocked, setImagesBlocked] = useState(true);
const [images, setImages] = useState<ImageInfo[]>([]);
const [selectedImage, setSelectedImage] = useState<number | null>(null);

// Parse images from HTML
const extractImages = (html: string): ImageInfo[] => {
  const imgRegex = /<img[^>]+src="([^"]+)"[^>]*alt="([^"]*)"[^>]*>/gi;
  const images: ImageInfo[] = [];
  let match;
  
  while ((match = imgRegex.exec(html)) !== null) {
    images.push({
      src: match[1],
      alt: match[2] || 'Image',
      isExternal: match[1].startsWith('http'),
      isBlocked: true
    });
  }
  return images;
};

// Render image banner
{images.length > 0 && imagesBlocked && (
  <div className="border-l-4 border-blue-500 bg-blue-50 dark:bg-blue-900/20 p-4 mb-4">
    <div className="flex items-center justify-between">
      <div className="flex items-center gap-2">
        <Image className="w-5 h-5" />
        <span>{images.length} images hidden for your privacy</span>
      </div>
      <button onClick={() => setImagesBlocked(false)}>
        Load Images
      </button>
    </div>
  </div>
)}

// Image gallery modal
{selectedImage !== null && (
  <ImageGalleryModal 
    images={images}
    currentIndex={selectedImage}
    onClose={() => setSelectedImage(null)}
  />
)}
```

**Files to Create**:
- `components/ImageGalleryModal.tsx`
- `components/ImagePlaceholder.tsx`

---

### 2. Rich Attachment Handling ⭐⭐⭐⭐⭐
**Current Gap**: No attachment display or download
**Gmail/Outlook Features**:
- Show attachment icons with file type
- Preview PDFs inline
- Preview images inline
- Show file sizes
- Download individual/all attachments
- Scan for viruses warning
- Save to Drive/OneDrive integration
- Drag-drop to save

**Implementation**:
```typescript
// types.ts
export interface Attachment {
  id: string;
  filename: string;
  mimeType: string;
  size: number;
  data?: string; // base64
}

export interface Email {
  // ... existing fields
  attachments: Attachment[];
  hasAttachments: boolean;
}

// backend/routers/gmail.py
def get_attachments(service, message_id: str, attachment_id: str):
    """Download attachment from Gmail"""
    attachment = service.users().messages().attachments().get(
        userId='me',
        messageId=message_id,
        id=attachment_id
    ).execute()
    
    return {
        'data': attachment['data'],
        'size': attachment['size']
    }

@router.get("/messages/{message_id}/attachments/{attachment_id}")
async def download_attachment(message_id: str, attachment_id: str):
    service = get_gmail_service()
    return get_attachments(service, message_id, attachment_id)

// EmailDetail.tsx - Attachment Card Component
<div className="border-t pt-4">
  <h3 className="font-semibold mb-2">
    {email.attachments.length} Attachment{email.attachments.length > 1 ? 's' : ''}
  </h3>
  <div className="grid grid-cols-2 gap-2">
    {email.attachments.map(att => (
      <AttachmentCard 
        key={att.id}
        attachment={att}
        onDownload={() => handleDownloadAttachment(att)}
        onPreview={() => handlePreviewAttachment(att)}
      />
    ))}
  </div>
</div>
```

**Files to Create**:
- `components/AttachmentCard.tsx` - Display attachment with icon
- `components/PDFPreview.tsx` - Inline PDF viewer
- `backend/routers/gmail.py` - Add attachment endpoints

---

### 3. Advanced Email Formatting ⭐⭐⭐⭐
**Current Gap**: Basic HTML rendering, no CSS support
**Gmail/Outlook Features**:
- Full CSS support (inline & stylesheets)
- Responsive email layouts
- Proper table rendering
- Blockquote styling
- Font support (custom web fonts)
- Dark mode email optimization
- Print-friendly view
- Expand/collapse quoted text

**Implementation**:
```typescript
// EmailContentRenderer.tsx improvements
const sanitizeAndStyleHTML = (html: string): string => {
  // Allow more HTML/CSS but sanitize dangerous stuff
  const allowedTags = ['div', 'p', 'span', 'a', 'img', 'table', 'tr', 'td', 'th',
    'ul', 'ol', 'li', 'blockquote', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
    'strong', 'em', 'u', 'br', 'hr', 'style', 'font', 'center'];
  
  // Remove script tags and event handlers
  let sanitized = html
    .replace(/<script[^>]*>[\s\S]*?<\/script>/gi, '')
    .replace(/on\w+\s*=\s*["'][^"']*["']/gi, '')
    .replace(/javascript:/gi, '');
  
  // Wrap in container with scoped styles
  return `<div class="email-content-html">${sanitized}</div>`;
};

// Add CSS for email rendering
const emailStyles = `
  .email-content-html {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    line-height: 1.6;
  }
  
  .email-content-html blockquote {
    border-left: 4px solid #cbd5e0;
    padding-left: 1rem;
    margin: 1rem 0;
    color: #718096;
  }
  
  .email-content-html table {
    border-collapse: collapse;
    width: 100%;
    margin: 1rem 0;
  }
  
  .email-content-html td, .email-content-html th {
    border: 1px solid #e2e8f0;
    padding: 0.5rem;
  }
  
  .email-content-html img {
    max-width: 100%;
    height: auto;
  }
  
  /* Quoted text collapse */
  .quoted-text {
    max-height: 60px;
    overflow: hidden;
    position: relative;
  }
  
  .quoted-text::after {
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    height: 40px;
    background: linear-gradient(transparent, white);
  }
`;

// Quoted text detection and collapse
const detectQuotedText = (content: string): { original: string, quoted: string } => {
  const quotedRegex = /^[>\|].*$/gm; // Lines starting with > or |
  const gmailQuoteRegex = /<div class="gmail_quote">[\s\S]*?<\/div>/gi;
  
  // Split quoted vs original
  // ...implementation
};
```

**Files to Modify**:
- `EmailContentRenderer.tsx` - Enhance HTML rendering
- `globals.css` - Add email-specific styles

---

### 4. Calendar Event Detection & Integration ⭐⭐⭐⭐
**Current Gap**: No calendar integration
**Gmail/Outlook Features**:
- Detect .ics calendar invites
- Show event details inline (date, time, location, attendees)
- Accept/Decline/Maybe buttons
- Add to calendar
- Show countdown to event
- Extract Zoom/Teams/Meet links
- Show RSVP status

**Implementation**:
```typescript
// types.ts
export interface CalendarEvent {
  title: string;
  start: Date;
  end: Date;
  location?: string;
  organizer: string;
  attendees: string[];
  meetingLink?: string;
  description?: string;
  rsvpStatus?: 'accepted' | 'declined' | 'tentative' | 'pending';
}

// EmailContentRenderer.tsx
const detectCalendarEvent = (content: string, attachments: Attachment[]): CalendarEvent | null => {
  // Check for .ics attachment
  const icsAttachment = attachments.find(a => a.mimeType === 'text/calendar');
  if (icsAttachment) {
    return parseICSFile(icsAttachment.data);
  }
  
  // Check for meeting invite patterns in text
  const meetingPatterns = [
    /meeting|call|conference/i,
    /when:\s*(.+?)\n/i,
    /time:\s*(.+?)\n/i,
    /location:\s*(.+?)\n/i,
    /zoom\.us\/j\/\d+/i,
    /teams\.microsoft\.com\/l\/meetup-join/i,
  ];
  
  // Extract meeting details
  // ...implementation
};

// EventCard.tsx component
const EventCard: React.FC<{ event: CalendarEvent }> = ({ event }) => {
  const [rsvpStatus, setRsvpStatus] = useState(event.rsvpStatus);
  const timeUntil = getTimeUntil(event.start);
  
  return (
    <div className="border-l-4 border-purple-500 bg-purple-50 p-4 rounded-lg mb-4">
      <div className="flex items-start justify-between">
        <div>
          <h3 className="font-semibold text-lg">{event.title}</h3>
          <div className="flex items-center gap-2 mt-2 text-sm text-gray-600">
            <Calendar className="w-4 h-4" />
            <span>{formatDate(event.start)}</span>
          </div>
          <div className="flex items-center gap-2 mt-1 text-sm text-gray-600">
            <Clock className="w-4 h-4" />
            <span>{formatTime(event.start)} - {formatTime(event.end)}</span>
          </div>
          {event.location && (
            <div className="flex items-center gap-2 mt-1 text-sm text-gray-600">
              <MapPin className="w-4 h-4" />
              <span>{event.location}</span>
            </div>
          )}
          {event.meetingLink && (
            <a href={event.meetingLink} className="flex items-center gap-2 mt-2 text-blue-600">
              <Video className="w-4 h-4" />
              Join Meeting
            </a>
          )}
        </div>
        
        {timeUntil && (
          <div className="text-right">
            <div className="text-sm text-gray-500">In</div>
            <div className="text-xl font-bold">{timeUntil}</div>
          </div>
        )}
      </div>
      
      <div className="flex gap-2 mt-4">
        <button 
          onClick={() => handleRSVP('accepted')}
          className={`flex-1 ${rsvpStatus === 'accepted' ? 'bg-green-500' : 'bg-gray-200'}`}
        >
          ✓ Accept
        </button>
        <button 
          onClick={() => handleRSVP('tentative')}
          className={`flex-1 ${rsvpStatus === 'tentative' ? 'bg-yellow-500' : 'bg-gray-200'}`}
        >
          ? Maybe
        </button>
        <button 
          onClick={() => handleRSVP('declined')}
          className={`flex-1 ${rsvpStatus === 'declined' ? 'bg-red-500' : 'bg-gray-200'}`}
        >
          ✗ Decline
        </button>
      </div>
    </div>
  );
};
```

**Files to Create**:
- `components/EventCard.tsx`
- `utils/icsParser.ts`
- `backend/routers/calendar.py`

---

### 5. Smart Reply Chips (Gmail Feature) ⭐⭐⭐⭐
**Current Gap**: Manual reply composition only
**Gmail Feature**: Shows 3-4 contextual quick reply suggestions at bottom of email

**Implementation**:
```typescript
// backend/routers/ai.py
@router.post("/smart-replies")
async def generate_smart_replies(email: EmailRequest):
    """Generate 3-4 quick reply suggestions"""
    prompt = f"""Generate 3-4 short, contextual reply suggestions for this email:
    
From: {email.from_}
Subject: {email.subject}
Body: {email.body[:500]}

Return ONLY a JSON array of 3-4 short replies (max 10 words each):
["reply1", "reply2", "reply3"]

Examples:
- "Thanks! I'll take a look."
- "Got it, will do."
- "Sounds good!"
- "Can we discuss this tomorrow?"
"""
    
    response = ollama_service.generate(prompt)
    # Parse and return suggestions

// EmailDetail.tsx
const [smartReplies, setSmartReplies] = useState<string[]>([]);

const fetchSmartReplies = async () => {
  const res = await fetch(`${API_URL}/ai/smart-replies`, {
    method: 'POST',
    body: JSON.stringify(email)
  });
  const data = await res.json();
  setSmartReplies(data.replies);
};

// Render at bottom of email
<div className="border-t pt-4 mt-4">
  <div className="flex gap-2 flex-wrap">
    {smartReplies.map((reply, i) => (
      <button
        key={i}
        onClick={() => {
          setEditableReply(reply);
          setPanelState('normal');
          setActiveTab('reply');
        }}
        className="px-4 py-2 rounded-full border border-gray-300 hover:bg-gray-100 text-sm"
      >
        {reply}
      </button>
    ))}
  </div>
</div>
```

---

## 🟠 HIGH PRIORITY (Should Have)

### 6. Thread Conversation View ⭐⭐⭐⭐
**Gmail/Outlook Feature**: Group related emails in expandable thread view

**Implementation**:
- Fetch thread messages from Gmail API
- Show collapsed thread with count
- Expand to show all messages
- Highlight unread messages
- Preserve scroll position

**Files**: `EmailThread.tsx`, `backend/routers/gmail.py`

---

### 7. Advanced Search & Filters ⭐⭐⭐⭐
**Gmail/Outlook Feature**: Search with operators (has:attachment, from:, before:, after:)

**Implementation**:
- Search bar with autocomplete
- Filter chips (attachments, starred, unread)
- Save searches
- Search history
- Date range picker

**Files**: `SearchBar.tsx`, `backend/routers/gmail.py`

---

### 8. Contact & People Cards ⭐⭐⭐
**Outlook Feature**: Hover over sender to see profile, recent emails, quick actions

**Files**: `ContactCard.tsx`, `backend/routers/contacts.py`

---

### 9. Package & Shipment Tracking ⭐⭐⭐
**Gmail Feature**: Auto-detect tracking numbers, show delivery status

**Tracking Patterns**:
- UPS: 1Z[A-Z0-9]{16}
- FedEx: \d{12,14}
- USPS: 9[0-9]{21}
- Amazon: TBA\d{12}

**Files**: `TrackingCard.tsx`, `EmailContentRenderer.tsx`

---

### 10. Email Security Indicators ⭐⭐⭐
**Gmail/Outlook Feature**: Show encryption status, phishing warnings, SPF/DKIM

**Implementation**:
- Parse email headers for SPF/DKIM/DMARC
- Detect suspicious patterns
- Show security badges
- External sender warnings

**Files**: `SecurityBadge.tsx`, `backend/routers/gmail.py`

---

## 🟡 MEDIUM PRIORITY (Nice to Have)

### 11. Snooze & Reminder System
- Snooze emails (tomorrow/next week/custom)
- Set reminders
- Follow-up suggestions

### 12. Undo Send & Scheduled Send
- 5-10 second undo window
- Schedule emails for future
- Auto-save drafts

### 13. Email Templates & Canned Responses
- Save reusable templates
- Quick text insertion
- Multiple signatures

### 14. Flight & Reservation Detection
- Parse flight confirmations
- Hotel bookings
- Restaurant reservations
- Show itinerary cards

### 15. Bill & Payment Reminders
- Detect bills and invoices
- Payment due dates
- Track payment status

### 16. Keyboard Shortcuts & Accessibility
- Gmail shortcuts (c, r, a, f, #, e, j/k)
- Screen reader support
- ARIA labels

### 17. Improved Mobile Design
- Swipe gestures
- Bottom navigation
- Compact views
- Touch-friendly

### 18. Offline Support & PWA
- Service workers
- Cache emails
- Queue actions
- Install as app

### 19. Read Receipts & Tracking
- Request read receipts
- Track opens
- Link click tracking

### 20. Focused Inbox & Smart Categories
- Primary/Social/Promotions tabs
- AI-powered prioritization
- Learn from behavior

---

## 📊 Implementation Priority Matrix

| Feature | Impact | Effort | Priority | ETA |
|---------|--------|--------|----------|-----|
| Image Rendering | HIGH | MEDIUM | 1 | 2 days |
| Attachments | HIGH | HIGH | 2 | 3 days |
| Formatting | HIGH | MEDIUM | 3 | 2 days |
| Calendar Events | HIGH | HIGH | 4 | 3 days |
| Smart Replies | HIGH | LOW | 5 | 1 day |
| Thread View | MEDIUM | HIGH | 6 | 4 days |
| Search/Filters | MEDIUM | MEDIUM | 7 | 2 days |
| Contact Cards | MEDIUM | LOW | 8 | 1 day |
| Package Tracking | LOW | LOW | 9 | 1 day |
| Security Badges | MEDIUM | MEDIUM | 10 | 2 days |

**Total for Top 5**: ~11 days
**Total for Top 10**: ~21 days
**Total for All 20**: ~40 days

---

## 🎯 Quick Wins (Can Implement Today)

### A. Smart Replies (1-2 hours)
- Add endpoint to AI router
- Generate 3-4 short suggestions
- Show as chips below email

### B. OTP Auto-Copy on Click (30 mins)
- Already detect OTPs
- Add toast notification
- Auto-copy to clipboard

### C. External Link Warnings (1 hour)
- Already categorize links
- Add confirmation modal
- Show domain preview

### D. Quoted Text Collapse (1 hour)
- Detect quoted text (lines starting with >)
- Add "Show more" button
- Smooth expansion animation

### E. Print View (1 hour)
- Add print CSS
- Hide UI chrome
- Optimize for paper

---

## 🚀 Recommended Phase 1 (Week 1)

Focus on **visual polish and smart features**:
1. ✅ Smart Reply Chips (already have AI)
2. ✅ Enhanced Image Handling (critical UX)
3. ✅ Better HTML Formatting (polish)
4. ✅ Package Tracking Detection (wow factor)
5. ✅ Calendar Event Cards (high utility)

This gives you:
- **AI-powered**: Smart replies
- **Visual**: Images, formatting
- **Utility**: Tracking, calendar
- **Polish**: Professional appearance

---

## 📝 Notes

### Why Gmail/Outlook Are Better (Currently)

**Gmail Strengths**:
- Smart features (replies, categories, nudges)
- Package/flight tracking
- Inline calendar
- Beautiful image rendering
- Search is amazing

**Outlook Strengths**:
- Templates and canned responses
- Calendar integration is seamless
- Better offline support
- Rich formatting tools
- Focused inbox

**NEXUS Strengths** (Keep These!):
- AI analysis (sentiment, urgency, summary)
- AI reply generation with tone
- Action item extraction
- Modern UI with themes
- Fast and lightweight

### Competitive Advantages to Build

1. **Better AI**: Go beyond smart replies - full email understanding
2. **Privacy First**: No tracking, no ads, local-first
3. **Customization**: Themes, layouts, workflows
4. **Speed**: Faster than webmail
5. **Unified**: Email + AI + Calendar + Tasks in one place

---

## 🎨 Design Philosophy

**Gmail**: Minimalist, white space, subtle colors
**Outlook**: Professional, blue accent, ribbon UI
**NEXUS**: Modern, colorful themes, glass morphism, AI-first

Keep the unique NEXUS feel while adding expected features!
