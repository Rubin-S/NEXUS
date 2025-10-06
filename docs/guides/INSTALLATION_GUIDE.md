# 🚀 NEXUS v2.0 Installation & Quick Start

## Prerequisites

- Node.js 18+ installed
- Python 3.9+ installed  
- Conda environment "mail" configured
- Ollama installed with gemma3 model

---

## Installation

### **Step 1: Install Frontend Dependencies**

```bash
cd frontend
npm install framer-motion@12.23.22
npm install lucide-react@0.544.0
npm install
```

### **Step 2: Verify Backend**

```bash
cd backend
conda activate mail
pip install -r requirements.txt
```

### **Step 3: Start the Application**

#### **Option A: Windows (Recommended)**
```bash
# From project root
start.bat
```

#### **Option B: Manual Start**
```bash
# Terminal 1 - Backend
cd backend
conda activate mail
python main.py

# Terminal 2 - Frontend
cd frontend
npm run dev
```

---

## First-Time Setup

### **1. Authenticate with Gmail**
1. Open `http://localhost:3000`
2. Click "Connect Gmail Account"
3. Grant permissions
4. Wait for email sync

### **2. Open Customization Panel**
1. Click the **Customize** button (bottom-right floating button)
2. Explore the 4 tabs:
   - **Layout** - Choose preset or manual adjust
   - **Appearance** - Select theme and font size
   - **Productivity** - Enable Pomodoro, set limits
   - **Accessibility** - Keyboard shortcuts

### **3. Choose Your Theme**
- **Light themes** for daytime work:
  - Material Light
  - iOS Light
  - Office Professional
  - Minimal Clean
  
- **Dark themes** for evening:
  - Material You Dark (default)
  - iOS Dark
  - AMOLED Black
  - Sunset Professional
  - Ocean Focus

### **4. Select Layout Preset**
- **Focus** - Single email view (75% detail panel)
- **Balanced** - Standard 3-column (default)
- **Wide-view** - 4-column with productivity tools
- **Compact** - Space-efficient for small screens

### **5. Enable Productivity Features**
1. Go to Productivity tab
2. Enable **Pomodoro Timer**
3. Set **Daily Email Limit** (e.g., 50)
4. Enable **Break Reminders**
5. Quick Actions panel appears in layout

---

## Key Features to Try

### **Resize Panels**
1. Hover over any panel edge
2. See resize handle (vertical grip icon)
3. Drag to adjust width
4. Changes auto-save

### **Collapse Panels**
1. Click minimize icon in panel header
2. Panel collapses to save space
3. Click maximize to restore

### **Use Pomodoro Timer**
1. Enable in Productivity tab
2. See timer in Quick Actions panel
3. Click **Start** for 25-min work session
4. Timer auto-switches to 5-min break
5. Track completed sessions

### **Set Email Limits**
1. Productivity tab → Daily Email Limit
2. Enter number (e.g., 50)
3. Progress bar shows in Quick Actions panel
4. Colors: Green → Yellow → Red as limit approaches

### **Export Your Config**
1. Layout tab → Export Config
2. Downloads `nexus-config.json`
3. Share with team
4. Import on other machines

---

## Keyboard Shortcuts

Enable in Accessibility tab, then use:

- `j` / `k` - Next/previous email
- `Enter` - Open selected email
- `c` - Compose new
- `r` - Reply
- `/` - Search
- `Esc` - Close modals

---

## Troubleshooting

### **Panels not resizing**
- Make sure you're hovering over the edge (resize handle appears)
- Try clicking and dragging slowly
- Check that animations are enabled

### **Theme not changing**
- Refresh the page
- Check localStorage isn't full (clear if needed)
- Try a different browser

### **Pomodoro not starting**
- Verify it's enabled in Productivity tab
- Check Quick Actions panel is visible
- Try Wide-view preset

### **Config import fails**
- Verify JSON file is valid
- Check file isn't corrupted
- Try resetting layout first

---

## File Structure

```
frontend/src/components/
├── LayoutContext.tsx          ← Layout state management
├── ResizablePanel.tsx         ← Draggable panel component
├── CustomizationPanel.tsx     ← Settings UI (4 tabs)
├── ProductivityPanel.tsx      ← Pomodoro + actions
├── designSystem.ts            ← 9 themes + tokens
├── ThemeContext.tsx           ← Theme state
├── MaterialComponents.tsx     ← UI components
├── NexusDashboard.tsx         ← Main app (updated)
├── Sidebar.tsx                ← Existing
├── EmailList.tsx              ← Existing
├── EmailDetail.tsx            ← Existing
├── types.ts                   ← Existing
└── config.ts                  ← Existing
```

---

## localStorage Keys

All settings auto-save to:
- `nexus-layout` - Panel configuration
- `nexus-productivity` - Pomodoro, limits, breaks
- `nexus-theme` - Current theme
- `nexus-fontSize` - Small/medium/large
- `nexus-compactMode` - Layout density
- `nexus-animations` - Motion enabled
- `nexus-glassEffect` - Blur effects
- `nexus-email-date` - Daily limit reset tracker
- `nexus-email-count` - Emails processed today

---

## Performance Tips

### **For Smooth Animations**
- Keep animations enabled (default)
- Use GPU-accelerated browser
- Close other heavy tabs

### **For Best Productivity**
1. Morning: Focus preset + Pomodoro
2. Midday: Balanced preset
3. Evening: AMOLED Black theme

### **For Team Consistency**
1. Create ideal config
2. Export JSON
3. Share with team
4. Import on all machines

---

## What's Next

### **Planned Enhancements**
- Auto theme switching (light at day, dark at night)
- Custom accent color picker
- More layout presets (2-column, full-screen)
- Drag-to-reorder panels
- Panel floating windows
- Advanced keyboard shortcuts config

---

## Support

### **Common Issues**
1. **Can't see new themes**: Refresh browser, clear cache
2. **Layout not saving**: Check localStorage isn't disabled
3. **Pomodoro not visible**: Enable in Productivity tab + use Wide-view preset
4. **Resize handle not showing**: Hover directly over panel edge

### **Reset Everything**
```javascript
// In browser console:
localStorage.clear();
location.reload();
```

---

## Success Criteria

You'll know it's working when you can:
✅ See 9 themes in Customization Panel
✅ Resize any panel by dragging edges
✅ Switch between 4 layout presets
✅ See Pomodoro timer in Quick Actions panel
✅ Export and import your configuration
✅ Use keyboard shortcuts (j/k navigation)

---

## Screenshots Walkthrough

### **1. Login Screen**
- Animated gradient background
- Glassmorphism card
- Rotating brain icon

### **2. Dashboard**
- Resizable 3-column layout (default)
- Theme-aware colors
- Animated header with blur

### **3. Customization Panel**
- 4 tabs (Layout/Appearance/Productivity/Accessibility)
- Visual theme previews
- Live configuration

### **4. Wide-view Layout**
- 4 panels including Quick Actions
- Pomodoro timer visible
- Daily email limit progress bar

---

## Pro Workflow

### **Deep Focus Session**
1. Select **Focus** preset
2. Enable **Pomodoro Timer**
3. Use **AMOLED Black** theme
4. Disable **Glass Effect** for performance
5. Set **Daily Limit** to 30 emails
6. Work in 25-minute bursts

### **Team Email Processing**
1. Use **Balanced** preset
2. **Office Professional** theme
3. **Medium** font size
4. Export config → share with team
5. Consistent experience across org

---

**You're ready to experience the most professional, productive, and customizable email client ever built!** 🚀

---

*NEXUS v2.0 - Where productivity meets perfection*
