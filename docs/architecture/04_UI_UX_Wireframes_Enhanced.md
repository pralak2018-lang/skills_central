# UI/UX Wireframes (MVP)
## Skills Central - Skills Assessment Platform

**Initiative:** SKILL-CENTRAL-001  
**Version:** 2.0 (MVP)  
**Date:** February 11, 2026  
**Design System:** Material-UI v5 with Azure Blue theme

---

## 1. Design System (MVP)

### 1.1 Color Palette

**Primary Colors:**
- `--sc-primary: #1976D2` (Azure Blue, primary actions)
- `--sc-primary-dark: #115293` (Hover states)
- `--sc-primary-light: #E3F2FD` (Backgrounds)

**Semantic Colors:**
- `--sc-success: #4CAF50` (On target, positive)
- `--sc-warning: #FF9800` (Below target, caution)
- `--sc-error: #F44336` (Errors, critical)
- `--sc-info: #2196F3` (Information)

**Neutral:**
- `--sc-white: #FFFFFF` (Backgrounds)
- `--sc-gray-50: #F5F5F5` (Light backgrounds)
- `--sc-gray-100: #E0E0E0` (Borders, dividers)
- `--sc-gray-500: #9E9E9E` (Secondary text)
- `--sc-gray-900: #212121` (Primary text)

**Gap Indicators:**
- Green (#4CAF50): Gap ≥ 0 (on target or exceeds)
- Yellow (#FF9800): Gap -1 (slightly below)
- Red (#F44336): Gap ≤ -2 (significantly below)

### 1.2 Typography

**Font Family:** Inter (web-safe fallback: -apple-system, BlinkMacSystemFont, Segoe UI)

**Scale:**
- H1: 2.5rem, 700 weight (Page titles)
- H2: 2rem, 700 weight (Section headers)
- H3: 1.5rem, 600 weight (Card titles, dialog titles)
- Body: 1rem, 400 weight (Main text)
- Small: 0.875rem, 400 weight (Labels, captions, timestamps)

**Line Height:** 1.6 (body), 1.4 (headings)

### 1.3 Spacing Grid (8px Base)

```
--sc-space-1: 8px     (Small gaps)
--sc-space-2: 16px    (Padding, margins)
--sc-space-3: 24px    (Section spacing)
--sc-space-4: 32px    (Large sections)
--sc-space-5: 40px    (Hero sections)
--sc-space-6: 48px    (Page margins)
```

### 1.4 Shadows & Elevation

- **sm:** `0 1px 2px rgba(0,0,0,0.05)` (Subtle, inputs)
- **md:** `0 4px 6px rgba(0,0,0,0.1)` (Cards, buttons)
- **lg:** `0 10px 15px rgba(0,0,0,0.1)` (Modals, elevated panels)

### 1.5 Component Tokens

**Buttons (Primary):**
- Background: `--sc-primary` (#1976D2)
- Text: White
- Padding: 12px 24px
- Border Radius: 4px
- Hover: Darken by 10%, add shadow-md
- Disabled: Opacity 0.6, no pointer events

**Input Fields:**
- Background: `--sc-white`
- Border: 1px solid `--sc-gray-100`
- Padding: 12px 16px
- Border Radius: 4px
- Focus: Border color `--sc-primary`, shadow-sm

**Cards:**
- Background: `--sc-white`
- Border Radius: 8px
- Padding: 24px
- Shadow: shadow-md
- Gap indicator: Left border 4px (color varies)

**Badges:**
- Gap indicator (small circle, top-right of skill card):
  - Green: ≥0
  - Yellow: -1
  - Red: ≤-2

### 1.6 Responsive Breakpoints

- **Mobile:** <640px (vertical stacking)
- **Tablet:** 640px-1024px (2-column layout)
- **Desktop:** >1024px (3+ column layout)

---

## 2. MVP Screens (5 Core Screens)

### 2.1 Employee Dashboard

**Purpose:** Overview of current assessment, gaps, progress.

**Layout:**
```
┌─────────────────────────────────────────────────────┐
│ 🏠 Skills Central        [Notifications] [User Menu] │
├─────────────────────────────────────────────────────┤
│                                                     │
│ Welcome back, John Doe!                             │
│ Senior Engineer · Product Engineering Team          │
│                                                     │
│ ┌─────────────────────────────────────────────────┐ │
│ │ Current Assessment: Senior Engineer              │ │
│ │ Completion: ████████░░ 80%                        │ │
│ │ 16 of 20 skills completed                         │ │
│ │ Due: Feb 28, 2026                                 │ │
│ │ [Continue Assessment →]                           │ │
│ └─────────────────────────────────────────────────┘ │
│                                                     │
│ ┌──────────────────────┐ ┌──────────────────────┐ │
│ │ Top Gaps             │ │ Assessment Status    │ │
│ │                      │ │                      │ │
│ │ 🔴 C# Gap -1         │ │ ✅ Draft             │ │
│ │    Target 4/5        │ │ ⏳ Review pending    │ │
│ │    Your rating 3/5   │ │                      │ │
│ │                      │ │ Manager: Alice Smith │ │
│ │ 🟡 Azure Gap -2      │ │                      │ │
│ │    Target 4/5        │ │                      │ │
│ │    Your rating 2/5   │ │                      │ │
│ │                      │ │                      │ │
│ │ [Close Gap →]        │ │ [Submit for Review] │ │
│ └──────────────────────┘ └──────────────────────┘ │
│                                                     │
│ Recent Activity                                     │
│ ────────────────────────────────────────────────── │
│ Feb 11: You rated C# as 3/5                        │
│ Feb 10: Assessment created for Senior Engineer     │
│                                                     │
└─────────────────────────────────────────────────────┘
```

**Sections:**
1. **Header:** User greeting, role/team info, notifications, profile menu
2. **Current Assessment Card:** Shows progress bar, completion %, due date, CTA
3. **Two-Column Grid:**
   - Left: Top skill gaps (2-3 highest gaps with colored badges)
   - Right: Assessment status (current state, manager, CTA)
4. **Activity Feed:** Recent actions (past 7 days, 3-5 items)

**Interactions:**
- Click assessment card → Navigate to assessment form
- Click gap skill → Open skill detail panel (side-by-side with target/self/confidence)
- Click "Submit for Review" → Confirmation dialog, then submit

---

### 2.2 Assessment Form (with Role Selection)

**Purpose:** Rate skills for a specific role.

**Layout:**
```
┌─────────────────────────────────────────────────────┐
│ ← Senior Engineer Assessment                        │
├─────────────────────────────────────────────────────┤
│                                                     │
│ ┌──────────────────────────────────────────────┐   │
│ │ STEP 1: Select Your Role                     │   │
│ │ You are assessing as: [Senior Engineer ▼]    │   │
│ │                                              │   │
│ │ (Can't change after submitting)              │   │
│ └──────────────────────────────────────────────┘   │
│                                                     │
│ ┌──────────────────────────────────────────────┐   │
│ │ STEP 2: Rate Your Skills (16/20 complete)    │   │
│ │ Progress: ████████░░ 80%                      │   │
│ │                                              │   │
│ │ ──────────────────────────────────────────── │   │
│ │                                              │   │
│ │ C# (Backend) | Target: 4/5                   │   │
│ │ ┌──────────────────────────────────────────┐ │   │
│ │ │ 1  2  3  4  5                             │ │   │
│ │ │ ○  ○  ●  ○  ○  ← Your rating: 3/5         │ │   │
│ │ │                                           │ │   │
│ │ │ Confidence: ★★★★☆ (4/5)                  │ │   │
│ │ │                                           │ │   │
│ │ │ Comments: [___________________________]   │ │   │
│ │ │ "Need to improve async/await patterns"   │ │   │
│ │ │                                           │ │   │
│ │ │ Gap: 🟡 -1 level (slightly below target)  │ │   │
│ │ └──────────────────────────────────────────┘ │   │
│ │                                              │   │
│ │ ──────────────────────────────────────────── │   │
│ │                                              │   │
│ │ React (Frontend) | Target: 4/5               │   │
│ │ ┌──────────────────────────────────────────┐ │   │
│ │ │ 1  2  3  4  5                             │ │   │
│ │ │ ○  ○  ○  ○  ●  ← Your rating: 5/5         │ │   │
│ │ │                                           │ │   │
│ │ │ Confidence: ★★★★★ (5/5)                  │ │   │
│ │ │                                           │ │   │
│ │ │ Comments: [___________________________]   │ │   │
│ │ │ "Comfortable with hooks and state mgmt"  │ │   │
│ │ │                                           │ │   │
│ │ │ Gap: 🟢 +1 level (exceeds target)        │ │   │
│ │ └──────────────────────────────────────────┘ │   │
│ │                                              │   │
│ │ [Scroll for more skills...]                 │   │
│ │                                              │   │
│ │ [← Prev Skill] [Next Skill →] [Jump to: ▼] │   │
│ └──────────────────────────────────────────────┘   │
│                                                     │
│ [Save Draft] [Submit for Manager Review →]         │
│                                                     │
│ 💾 Auto-saved 2 minutes ago                        │
│                                                     │
└─────────────────────────────────────────────────────┘
```

**Key Sections:**
1. **Header:** Back button, title, role context
2. **Step 1 - Role Selection:** Dropdown to select role (required, can't change after submit)
3. **Step 2 - Skill Cards:**
   - Skill name + category + target level
   - Rating buttons (1-5, dynamic based on RatingScaleMax)
   - Confidence slider (1-5 stars, optional)
   - Comments textarea
   - Gap indicator badge (colored)
4. **Navigation:** Prev/Next buttons, Jump dropdown, progress counter
5. **Footer:** Save draft, submit button, auto-save indicator

**Interactions:**
- Rate skill: Click button → Updates immediately, triggers auto-save (500ms debounce)
- Confidence: Click stars to set 1-5, updates text label
- Comments: Type freely, word count shown (max 500 chars)
- Navigation: Keyboard shortcuts (→ next, ← prev) + button clicks
- Submit: Confirmation dialog, then mark as "Submitted"

**Real-Time Features (SignalR):**
- Typing indicator: "Alice Smith is viewing this assessment" (green border)
- Comments: Manager's feedback appears real-time if reviewing simultaneously

---

### 2.3 Manager Review (Side-by-Side)

**Purpose:** Compare self-ratings with target levels, provide manager feedback.

**Layout:**
```
┌─────────────────────────────────────────────────────┐
│ Manager Reviews        [Your role: Manager]         │
├─────────────────────────────────────────────────────┤
│                                                     │
│ Pending Reviews (3)                                 │
│ ┌────────────────────────────────────────────────┐ │
│ │ John Doe • Senior Engineer • Product Eng       │ │
│ │ Submitted: 2 hours ago                         │ │
│ │ Skills: 20/20 complete                         │ │
│ │ [Open for Review →]                            │ │
│ └────────────────────────────────────────────────┘ │
│                                                     │
│ [Open detailed review panel below...]               │
│                                                     │
│ ┌─────────────────────────────────────────────────┐│
│ │ John Doe • Senior Engineer Assessment Review  ││
│ ├─────────────────────────────────────────────────┤│
│ │                                                 ││
│ │ TARGET LEVELS FOR ROLE (from RoleSkills)       ││
│ │ C#: 4/5 | React: 4/5 | Azure: 4/5 | Lead: 3/5 ││
│ │                                                 ││
│ │ C# (Backend) | Skill 1 of 4                    ││
│ │ ┌──────────────────┐ ┌──────────────────────┐ ││
│ │ │ EMPLOYEE         │ │ MANAGER REVIEW       │ ││
│ │ │                  │ │                      │ ││
│ │ │ Rating: 3/5 ●    │ │ Rating: [4 ○ ●]      │ ││
│ │ │ Target: 4/5      │ │ Target: 4/5          │ ││
│ │ │ Gap: 🟡 -1       │ │ Gap: 🟢 0             │ ││
│ │ │                  │ │                      │ ││
│ │ │ Confidence: 4/5  │ │ Comments:             │ ││
│ │ │ "Need async/await"│ │ [_________________] │ ││
│ │ │                  │ │ "Good progress on     │ ││
│ │ │                  │ │ async/await. Keep up" │ ││
│ │ │                  │ │                      │ ││
│ │ │ Agree? ☑ Copy    │ │ [Save] [Next Skill →]│ ││
│ │ └──────────────────┘ └──────────────────────┘ ││
│ │                                                 ││
│ │ React (Frontend) | Skill 2 of 4                ││
│ │ [Similar layout for remaining skills...]       ││
│ │                                                 ││
│ │ ────────────────────────────────────────────── ││
│ │ [← Prev Skill] | Skill 2 of 4 | [Next Skill →]││
│ │                                                 ││
│ │ [Save Draft] [Submit Review] [Schedule 1:1]   ││
│ └─────────────────────────────────────────────────┘│
│                                                     │
└─────────────────────────────────────────────────────┘
```

**Key Sections:**
1. **Header:** Title, manager role confirmation
2. **Pending Reviews List:** Cards for each pending assessment (employee name, role, submitted date, skill count)
3. **Review Panel (opened on click):**
   - **Role context:** Target levels from RoleSkills displayed at top
   - **Side-by-Side Comparison:**
     - Left: Employee's self-rating, target, gap, confidence, comments
     - Right: Manager rating input, comment textarea
   - **Copy Agreement:** Checkbox "☑ Copy rating to agree" (pre-fills manager rating = self rating)
   - **Navigation:** Prev/Next skill buttons, progress "1 of 4"
   - **Actions:** Save draft, submit review, schedule 1:1

**Interactions:**
- Select employee → Panel opens, auto-loads first skill for review
- Rate skill: Click button → Updates manager rating, recalculates gap
- Type comments: Text appears in right panel
- Copy agreement: Checked → Manager rating = Self rating (can override)
- Next/Prev: Navigate between skills, saves draft automatically
- Submit: Confirmation dialog, marks assessment as "ManagerReviewCompleted"

---

### 2.4 Dashboard - Mobile (Responsive)

**Purpose:** Core workflows on mobile (phone & tablet).

**Mobile Layout (< 640px):**
```
┌─────────────────────────────┐
│ ☰ Skills Central            │ ← Hamburger menu
├─────────────────────────────┤
│                             │
│ Welcome, John Doe!          │
│ Senior Engineer             │
│                             │
│ ┌───────────────────────┐   │
│ │ Assessment Progress   │   │
│ │ ████████░░ 80%        │   │
│ │ 16/20 skills          │   │
│ │                       │   │
│ │ [Continue →]          │   │
│ └───────────────────────┘   │
│                             │
│ Top Gaps                    │
│ ┌───────────────────────┐   │
│ │ 🔴 C# Gap -1          │   │
│ │    Target 4  You 3    │   │
│ │ [Close Gap]           │   │
│ └───────────────────────┘   │
│                             │
│ ┌───────────────────────┐   │
│ │ 🟡 Azure Gap -2       │   │
│ │    Target 4  You 2    │   │
│ │ [Close Gap]           │   │
│ └───────────────────────┘   │
│                             │
│ Status: Awaiting Review     │
│ Manager: Alice Smith        │
│                             │
│ ✨ Quick Actions             │
│ [Continue] [View All]       │
│                             │
├─────────────────────────────┤
│ 🏠 📝 📊 👥                  │ ← Bottom navigation
└─────────────────────────────┘
```

**Tablet Layout (640-1024px):**
```
┌───────────────────────────────────────┐
│ Skills Central        [Menu]          │
├───────────────────────────────────────┤
│                                       │
│ ┌─────────────────────┐ ┌───────────┐│
│ │ Assessment Progress │ │ Top Gaps  ││
│ │ ████████░░ 80%      │ │ C# -1     ││
│ │ 16/20 skills        │ │ Azure -2  ││
│ │                     │ │           ││
│ │ [Continue →]        │ │ [Close] │ ││
│ └─────────────────────┘ └───────────┘│
│                                       │
│ ┌──────────────────────────────────┐ │
│ │ Status & Recent Activity         │ │
│ │ [Status] [Activity Feed]         │ │
│ └──────────────────────────────────┘ │
│                                       │
└───────────────────────────────────────┘
```

**Key Features for Mobile:**
- Single-column layout (cards stack vertically)
- Large touch targets (buttons 48px min height)
- Bottom navigation bar (Home, Assess, Dashboard, etc.)
- Hamburger menu for secondary options
- Swipe gestures for skill carousel (optional, for power users)

---

### 2.5 HR Dashboard

**Purpose:** Organization-wide visibility, compliance tracking.

**Layout:**
```
┌─────────────────────────────────────────────────────┐
│ HR Dashboard         [Export] [Settings] [User]     │
├─────────────────────────────────────────────────────┤
│                                                     │
│ Assessment Campaign: Senior Engineer Review (FY2026)│
│                                                     │
│ ┌────────────────┐ ┌────────────────┐              │
│ │ Total Users: 9 │ │ Completion: 67%│              │
│ │                │ │ 6/9 submitted  │              │
│ │ In Progress: 2 │ │ Due: Feb 28    │              │
│ │ Draft: 1       │ └────────────────┘              │
│ └────────────────┘                                 │
│                                                     │
│ Top Organizational Gaps                             │
│ ┌──────────────────────────────────────────────┐   │
│ │ Skill          | Avg Gap | Employees Below   │   │
│ │ ──────────────────────────────────────────── │   │
│ │ 🔴 C#          | -0.8    | 5 employees       │   │
│ │ 🟡 Azure       | -1.2    | 6 employees       │   │
│ │ 🟢 React       | +0.3    | 1 employee        │   │
│ │ 🟡 Leadership  | -0.5    | 3 employees       │   │
│ └──────────────────────────────────────────────┘   │
│                                                     │
│ Skills Catalog                                      │
│ ┌────────────────┐ ┌────────────────┐              │
│ │ Total: 4       │ │ Active: 4      │              │
│ │ Avg Rating Max:│ │ with RoleSkills│              │
│ │ 5 levels       │ │ mapped: 4      │              │
│ └────────────────┘ └────────────────┘              │
│                                                     │
│ ┌──────────────────────────────────────────────┐   │
│ │ Managers Needing Support                     │   │
│ │ ────────────────────────────────────────────│   │
│ │ Bob Johnson: 1 review pending (2 days)       │   │
│ │ Carol White: 2 reviews pending (1 day)       │   │
│ └──────────────────────────────────────────────┘   │
│                                                     │
│ [Export to CSV] [Download Report] [Refresh]        │
│                                                     │
└─────────────────────────────────────────────────────┘
```

**Key Sections:**
1. **Header:** Campaign info, deadline
2. **Summary Cards:** Total users, completion rate, in-progress/draft counts
3. **Organizational Gaps Table:** Top skills needing improvement, gap delta, affected employee count
4. **Skills Catalog Summary:** Total count, active status, RoleSkills coverage
5. **Manager Support:** Managers with pending reviews, days overdue
6. **Export Options:** CSV download, full report

**Interactions:**
- Click skill gap row → Drill-down to see which employees are below target
- Click manager name → View their pending reviews and completion status
- Export button → Generate CSV with full assessment data
- Refresh → Poll latest assessment status from backend

---

## 3. Form & Interaction Patterns

### 3.1 Skill Card Pattern

Used in assessment form and manager review:

```
┌────────────────────────────────────────┐
│ 🔴 Skill Name (Category) | Target 4/5 │ ← Gap badge (color-coded)
├────────────────────────────────────────┤
│                                        │
│ Your Rating:  1  2  3  ●  5 (4/5)      │ ← Selected button highlighted
│              └──── Current ─────┘       │
│                                        │
│ Confidence:  ★ ★ ★ ☆ ☆ (3/5)         │ ← Click stars to rate
│                                        │
│ Comments:                              │
│ [________________________________]    │ ← Max 500 chars
│ "Need to improve error handling"      │
│                                        │
│ Gap: 🟡 -1 level (Below target)       │ ← Auto-calculated
│                                        │
└────────────────────────────────────────┘
```

**States:**
- **Draft:** Light gray background, optional field styling
- **Submitted:** Locked appearance, gray background, disabled inputs
- **Under Review:** Highlighted border (e.g., blue), show manager feedback in tooltips

### 3.2 Gap Indicator Badges

```
🟢 Gap ≥ 0    (On target or exceeds)  | Green
🟡 Gap -1     (Slightly below)        | Amber/Orange
🔴 Gap ≤ -2   (Significantly below)   | Red
```

Shown as:
- Circular dot (top-right of card)
- Text label below skill name
- List item icon in "Top Gaps" sections

### 3.3 Auto-Save Indicator

```
💾 Saving...
↓ (after 2 sec)
✓ Auto-saved 2 minutes ago (timestamp updates every minute)
```

Positioned bottom-right of form. No explicit save button needed for drafts.

### 3.4 Role Selection Pattern

```
STEP 1: Select Your Role

You are assessing as: [Senior Engineer ▼]

(Available: Engineer, Senior Engineer, QA Engineer)
(Can't change after submitting)
```

Appears as first step in assessment form. Dropdown populated from UserRoles for current user.

---

## 4. Accessibility & Keyboard Navigation

### 4.1 Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `→` | Next skill (assessment form) |
| `←` | Previous skill (assessment form) |
| `Tab` | Navigate between form fields |
| `Shift+Tab` | Reverse tab order |
| `Enter` | Submit form |
| `Esc` | Close dialog |
| `1-5` | Rate current skill (number keys) |

### 4.2 Color Contrast

- Text on primary background: WCAG AA (4.5:1 minimum)
- Icons + labels for color-blind users (e.g., gap indicator: color + emoji)
- Dark mode support (toggle in user preferences)

### 4.3 Screen Reader Support

- Semantic HTML: `<button>`, `<input>`, `<form>`
- ARIA labels: `aria-label="Submit assessment"`, `aria-current="page"`
- Form validation: `aria-invalid="true"` + error message in `aria-describedby`
- Icon-only buttons: Always have text alternative (e.g., `title` attribute)

---

## 5. Animation & Micro-Interactions

### 5.1 Transition Timing

- Button hover: 150ms (opacity + shadow)
- Card expand: 300ms (max-height + opacity)
- Modal open: 300ms (fade-in + slide-up)
- Real-time updates: Instant with 150ms fade-in

### 5.2 Examples

**Rating Button Click:**
```css
.rating-button {
  transition: all 150ms cubic-bezier(0.4, 0, 0.2, 1);
}
.rating-button:hover {
  transform: scale(1.1);
  box-shadow: var(--sc-shadow-md);
}
.rating-button.selected {
  background: var(--sc-primary);
  color: white;
}
```

**Auto-Save Indicator:**
```
[1. Initial] → "Saving..." (gray, 200ms)
[2. Success] → "✓ Auto-saved just now" (green, 1s)
[3. Fade] → "✓ Auto-saved 2 minutes ago" (gray, fade-in as time passes)
```

**Comment Notification:**
```
[Real-time] Alice's comment appears in panel
[Animation] Fade-in 150ms + slide-down 200ms
[Sound] Optional: Subtle notification sound (respect user preferences)
```

---

## 6. Summary: MVP vs. Enhanced

| Aspect | MVP (5 Screens) | Enhanced (9+ Screens) |
|--------|--------|---------|
| **Screens** | Dashboard, Assessment, Manager Review, Mobile, HR | + Learning Hub, Social, Gamification, Notifications, Design System |
| **Interactions** | Core workflows (assess, review, export) | + Endorsements, badges, leaderboards, mentoring |
| **Real-Time** | Presence + comments | + Course progress, activity feed, notifications |
| **Animations** | Basic (auto-save, transitions) | + Confetti, badge celebrations, animations |
| **Mobile** | Responsive (5 breakpoints) | Native-app-like interactions |
| **Design System** | Core tokens (colors, spacing, typography) | + Component library, Storybook, Figma export |

---

**This UI is optimized for the 6-week MVP pilot.**  
**Phase 2 will add learning, social, and gamification screens.**
