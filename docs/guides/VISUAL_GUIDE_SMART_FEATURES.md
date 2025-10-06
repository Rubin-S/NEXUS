# 📸 Visual Guide: NEXUS Smart Features

## Before & After Comparison

### 📧 Email Detail View

#### BEFORE (Basic Rendering)
```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ From: tracking@amazon.com                    ┃
┃ Subject: Your package has shipped            ┃
┃━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┃
┃                                              ┃
┃ Your order has shipped!                      ┃
┃ Tracking: TBA123456789012                    ┃
┃                                              ┃
┃ Estimated delivery: Dec 15                   ┃
┃                                              ┃
┃ [AI Summary] [Generate Reply] [Extract Tasks]┃
┃                                              ┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

#### AFTER (Smart Features Enabled)
```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ From: tracking@amazon.com                    ┃
┃ Subject: Your package has shipped            ┃
┃━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┃
┃  📦 Package Tracking Detected                ┃
┃  ╭─────────────────────────────────────────╮ ┃
┃  │ 🚚 Amazon              [📋 Copy] [🔗]  │ ┃
┃  │    TBA123456789012                      │ ┃
┃  ╰─────────────────────────────────────────╯ ┃
┃━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┃
┃                                              ┃
┃ Your order has shipped!                      ┃
┃ Estimated delivery: Dec 15                   ┃
┃                                              ┃
┃━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┃
┃  ✨ Quick replies                            ┃
┃  [Thanks for the update!]                    ┃
┃  [Got it, thanks!]                           ┃
┃  [When will it arrive?]                      ┃
┃━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┃
┃ [AI Summary] [Generate Reply] [Extract Tasks]┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

---

## Feature Highlights

### 1. Smart Reply Chips (Gmail-style)

```
┌────────────────────────────────────────────┐
│ ✨ Quick replies                           │
│                                            │
│  ┌─────────────────────┐                  │
│  │ Thanks, I'll review │  ← Click to use  │
│  │   this today.       │                  │
│  └─────────────────────┘                  │
│                                            │
│  ┌─────────────────────┐                  │
│  │ Got it, will follow │                  │
│  │    up soon.         │                  │
│  └─────────────────────┘                  │
│                                            │
│  ┌─────────────────────┐                  │
│  │ Can we discuss this │                  │
│  │   tomorrow?         │                  │
│  └─────────────────────┘                  │
└────────────────────────────────────────────┘

Features:
✓ 3-4 contextual suggestions
✓ AI-powered using Ollama
✓ One-click to populate reply
✓ Auto-focus reply textarea
✓ Works with all email types
```

---

### 2. Package Tracking Detection

#### UPS Tracking
```
┌─────────────────────────────────────────────┐
│ 📦 Package Tracking Detected                │
├─────────────────────────────────────────────┤
│                                             │
│  ╭────────────────────────────────────────╮│
│  │ 🚚 UPS                      [📋] [🔗] ││
│  │                                        ││
│  │    1Z999AA10123456784                 ││
│  │                                        ││
│  ╰────────────────────────────────────────╯│
│                                             │
└─────────────────────────────────────────────┘

Actions:
[📋] Copy tracking number to clipboard
[🔗] Open UPS tracking page in new tab
```

#### Multiple Carriers
```
┌─────────────────────────────────────────────┐
│ 📦 Package Tracking Detected (2 packages)   │
├─────────────────────────────────────────────┤
│                                             │
│  ╭────────────────────────────────────────╮│
│  │ 🚚 UPS                      [📋] [🔗] ││
│  │    1Z999AA10123456784                 ││
│  ╰────────────────────────────────────────╯│
│                                             │
│  ╭────────────────────────────────────────╮│
│  │ 🚚 FedEx                    [📋] [🔗] ││
│  │    123456789012                       ││
│  ╰────────────────────────────────────────╯│
│                                             │
└─────────────────────────────────────────────┘
```

---

### 3. Complete Email View with All Features

```
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ From: support@service.com                            ┃
┃ Subject: Your verification code and shipping update  ┃
┃━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┃
┃                                                      ┃
┃  🔑 OTP / Verification Code Detected                ┃
┃  ╭──────────────────────────────────────────────╮   ┃
┃  │  ┌──────────┐                                │   ┃
┃  │  │ 123456 ✓ │ ← Click to copy                │   ┃
┃  │  └──────────┘                                │   ┃
┃  ╰──────────────────────────────────────────────╯   ┃
┃                                                      ┃
┃  📦 Package Tracking Detected                       ┃
┃  ╭──────────────────────────────────────────────╮   ┃
┃  │ 🚚 UPS                        [📋] [🔗]      │   ┃
┃  │    1Z999AA10123456784                        │   ┃
┃  ╰──────────────────────────────────────────────╯   ┃
┃                                                      ┃
┃  🎁 Special Offers Detected                         ┃
┃  ╭──────────────────────────────────────────────╮   ┃
┃  │  • 50% off your next order                   │   ┃
┃  │  • Free shipping on orders over $50          │   ┃
┃  │  • Limited time: Expires in 24 hours         │   ┃
┃  ╰──────────────────────────────────────────────╯   ┃
┃                                                      ┃
┃━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┃
┃                                                      ┃
┃  Your verification code is: 123456                   ┃
┃  Please use this code to verify your account.        ┃
┃                                                      ┃
┃  Your order has shipped! Tracking: 1Z999AA10123456784┃
┃                                                      ┃
┃  SPECIAL OFFER: 50% off your next order!             ┃
┃                                                      ┃
┃━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┃
┃  ✨ Quick replies                                    ┃
┃  [Thanks for the code!] [Got it, will verify now.]   ┃
┃  [When will the package arrive?]                     ┃
┃━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┃
┃ [🧠 AI Summary] [✉️ Generate Reply] [✓ Extract Tasks]┃
┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛
```

---

## User Interaction Flow

### Smart Replies Flow
```
1. User Opens Email
   ↓
2. AI Analyzes Content (2-4 seconds, background)
   ↓
3. Smart Reply Chips Appear Below Email
   ╭──────────────────────────────────╮
   │ [Thanks!] [Got it!] [Let's chat] │
   ╰──────────────────────────────────╯
   ↓
4. User Clicks a Chip
   ↓
5. Reply Box Opens with Text Pre-filled
   ┌──────────────────────────────────┐
   │ Thanks! I'll review this today.  │
   │                                  │
   │ [Edit if needed]                 │
   │                                  │
   │         [Send]  [Cancel]         │
   └──────────────────────────────────┘
   ↓
6. User Sends (or edits first)
   ↓
7. ✓ Reply Sent!
```

### Package Tracking Flow
```
1. Email Arrives with Tracking Number
   ↓
2. Content Parser Detects Pattern
   UPS: 1Z[A-Z0-9]{16}
   FedEx: \d{12,14}
   USPS: 9\d{21,23}
   Amazon: TBA\d{12}
   ↓
3. Orange Banner Appears Automatically
   ╭────────────────────────────╮
   │ 📦 Package Tracking        │
   │ 🚚 UPS    [📋] [🔗]        │
   │    1Z999AA10123456784      │
   ╰────────────────────────────╯
   ↓
4. User Clicks [📋] Copy Button
   ↓
5. ✓ Number Copied to Clipboard
   OR
6. User Clicks [🔗] Track Button
   ↓
7. Opens Carrier Website in New Tab
   https://www.ups.com/track?tracknum=...
```

---

## Color-Coded Features

```
┌─────────────────────────────────────────────────────┐
│ Email Detail with Theme Colors                      │
├─────────────────────────────────────────────────────┤
│                                                     │
│  🔵 BLUE = OTP Detection                           │
│  ╭───────────────────────────────────────────────╮ │
│  │ 🔑 OTP Detected: [123456]                     │ │
│  ╰───────────────────────────────────────────────╯ │
│                                                     │
│  🟠 ORANGE = Package Tracking                      │
│  ╭───────────────────────────────────────────────╮ │
│  │ 📦 Tracking: 1Z999... [Track]                 │ │
│  ╰───────────────────────────────────────────────╯ │
│                                                     │
│  🟡 AMBER = Special Offers                         │
│  ╭───────────────────────────────────────────────╮ │
│  │ 🎁 50% off today!                             │ │
│  ╰───────────────────────────────────────────────╯ │
│                                                     │
│  🟣 PURPLE = Smart Replies                         │
│  ╭───────────────────────────────────────────────╮ │
│  │ ✨ [Thanks!] [Got it!] [Later?]               │ │
│  ╰───────────────────────────────────────────────╯ │
│                                                     │
└─────────────────────────────────────────────────────┘
```

---

## Mobile View (Responsive)

```
┏━━━━━━━━━━━━━━━━━━━━━┓
┃ 📦 Package Tracking ┃
┣━━━━━━━━━━━━━━━━━━━━━┫
┃                     ┃
┃  ╭────────────────╮ ┃
┃  │ 🚚 UPS         │ ┃
┃  │ 1Z999AA10...   │ ┃
┃  │                │ ┃
┃  │ [📋] [🔗]      │ ┃
┃  ╰────────────────╯ ┃
┃                     ┃
┣━━━━━━━━━━━━━━━━━━━━━┫
┃ ✨ Quick replies    ┃
┣━━━━━━━━━━━━━━━━━━━━━┫
┃                     ┃
┃  [Thanks!]          ┃
┃                     ┃
┃  [Got it!]          ┃
┃                     ┃
┃  [Let's chat]       ┃
┃                     ┃
┗━━━━━━━━━━━━━━━━━━━━━┛
```

---

## Animation Examples

### Smart Reply Chip Hover
```
Normal State:
┌──────────────────┐
│ Thanks, got it!  │
└──────────────────┘

Hover State (transforms up + shadow):
  ┌──────────────────┐
  │ Thanks, got it!  │ ← Slight lift
  └──────────────────┘
     └─ Shadow ─┘
```

### Loading State
```
┌─────────────────────────────────┐
│ ✨ Quick replies                │
│                                 │
│  ⟳ Generating quick replies...  │
│                                 │
└─────────────────────────────────┘

After 2-4 seconds:
┌─────────────────────────────────┐
│ ✨ Quick replies                │
│                                 │
│  [Thanks!] [Got it!] [Later?]   │
│                                 │
└─────────────────────────────────┘
```

---

## Icon Legend

| Icon | Meaning | Color |
|------|---------|-------|
| 🔑 | OTP/Verification Code | Blue |
| 📦 | Package Tracking | Orange |
| 🚚 | Carrier/Shipping | Orange |
| 🎁 | Offers/Promotions | Amber |
| ✨ | Smart/AI Features | Purple |
| 📋 | Copy to Clipboard | Gray |
| 🔗 | External Link | Blue |
| ✓ | Success/Checkmark | Green |
| ⟳ | Loading/Processing | Gray |

---

## Accessibility Features

```
┌─────────────────────────────────────────┐
│ Screen Reader Friendly                  │
├─────────────────────────────────────────┤
│                                         │
│ • "Package tracking detected for UPS"   │
│ • "Click to copy tracking number"       │
│ • "Click to open tracking page"         │
│ • "Quick reply: Thanks, got it"         │
│ • "Click to use this reply"             │
│                                         │
└─────────────────────────────────────────┘

Keyboard Navigation:
Tab       → Focus next chip
Enter     → Activate chip
Escape    → Close modal/panel
Arrow Keys → Navigate options
```

---

## Performance Indicators

```
Smart Replies Loading:
┌──────────────────────────────────────┐
│ ✨ Quick replies                     │
│ ⟳ Generating... (~3 seconds left)    │
│ ████████░░░░░░░░ 50%                 │
└──────────────────────────────────────┘

Tracking Detection:
┌──────────────────────────────────────┐
│ ✓ Instant detection (<50ms)          │
│ ✓ No network calls required          │
│ ✓ Works offline                      │
└──────────────────────────────────────┘
```

---

## Error States

### Smart Replies Error
```
┌─────────────────────────────────────────┐
│ ✨ Quick replies                        │
│ ⚠️ AI unavailable - using defaults      │
│                                         │
│  [Thanks!] [Got it!] [Let me know]      │
│                                         │
└─────────────────────────────────────────┘
```

### No Tracking Found
```
(No banner shown if no tracking numbers detected)
```

---

## Coming Soon Preview

### Image Rendering
```
┌──────────────────────────────────────────┐
│ 🖼️ Images blocked for privacy           │
│ [Load Images] [Always load from sender] │
└──────────────────────────────────────────┘

After clicking:
┌──────────────────────────────────────────┐
│ ╭────────────────────────────────────╮   │
│ │ [Image: Product photo]             │   │
│ │ 🔍 Click to zoom                   │   │
│ ╰────────────────────────────────────╯   │
└──────────────────────────────────────────┘
```

### Calendar Events
```
┌──────────────────────────────────────────┐
│ 📅 Meeting Invite Detected               │
├──────────────────────────────────────────┤
│ Team Sync                                │
│ 📍 Conference Room A                     │
│ ⏰ Dec 15, 2024 - 10:00 AM              │
│ 🎥 Join Zoom: [Click here]              │
│                                          │
│ [✓ Accept] [? Maybe] [✗ Decline]        │
└──────────────────────────────────────────┘
```

---

**Visual Guide v2.0 - Built for NEXUS 🚀**
