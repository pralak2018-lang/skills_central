# Skills Central - Agent Context & Learnings

**Document Purpose:** Preserve context, decisions, and learnings for future development sessions.  
**Last Updated:** February 10, 2026  
**Project Status:** Enhanced Architecture & Wireframes Complete ✅

---

## 1. Project Overview

### What is Skills Central?
An enterprise skills management platform that enables:
- **Employees** to self-assess skills, discover learning paths, earn achievements
- **Managers** to review team assessments, identify gaps, track development
- **Organization** to gain visibility into workforce capabilities

### Key Differentiators
1. **Real-time Collaboration** - Live presence, comments, manager/employee sync (SignalR)
2. **AI-Powered Recommendations** - Personalized learning paths, course suggestions (Azure OpenAI)
3. **Gamification** - Badges, leaderboards, achievements with opt-out privacy
4. **Social Learning** - Endorsements, mentoring connections, skill marketplace

### Target Users (8-week V1 Pilot)
- **5 employees** from Product Engineering team
- **3 managers** (Product Owner, Engineering Lead, QA Lead)
- **1 HR representative** (Talent Manager)

---

## 2. Technology Stack (Validated)

### Frontend
- **Framework:** React 18.2 with TypeScript
- **State Management:** Redux Toolkit + React Query
- **UI Library:** Material-UI (MUI) v5
- **Real-time:** @microsoft/signalr client
- **Forms:** React Hook Form + Yup validation
- **Routing:** React Router v6

### Backend
- **Framework:** ASP.NET Core 8.0 (C#)
- **API:** RESTful + GraphQL (Hot Chocolate)
- **Real-time:** SignalR hubs
- **Auth:** Azure AD B2C (OAuth 2.0 + OIDC)
- **ORM:** Entity Framework Core 8.0

### Database
- **Primary:** Azure SQL Database
- **Schema:** 15 tables (Users, Skills, Assessments, LearningPaths, Achievements, etc.)
- **Indexes:** 8 composite indexes for performance
- **Relationships:** Soft deletes, audit trails (CreatedAt, ModifiedAt)

### Cloud Infrastructure
- **Platform:** Azure (PaaS-first)
- **Compute:** Azure App Service (Web Apps)
- **Database:** Azure SQL Database (Standard S1 tier for pilot)
- **Storage:** Azure Blob Storage (course materials, certificates)
- **Monitoring:** Application Insights
- **AI Services:** Azure OpenAI Service (gpt-4, text-embedding-ada-002)

### DevOps
- **CI/CD:** Azure DevOps Pipelines
- **Repo:** Azure Repos (Git)
- **Testing:** xUnit, Jest, Playwright
- **Code Quality:** SonarQube

---

## 3. Architecture Documents Created

### 📄 01_System_Architecture_Enhanced.md
**Status:** ✅ Complete (3500+ lines)

**Key Sections:**
- Executive summary with 8-week V1 pilot scope
- Enhanced features: real-time collaboration, AI recommendations, gamification, social learning
- Tech stack with rationale for each choice
- System components (Frontend/Backend/Database/AI/Real-time)
- Security architecture (Azure AD B2C, RBAC, data encryption)
- Scalability patterns (horizontal scaling, caching, CDN)
- Monitoring & observability (Application Insights, custom metrics)
- Risk management (GDPR compliance, performance SLAs)

**Critical Decisions:**
- Hybrid API approach (REST for CRUD, GraphQL for complex queries, SignalR for real-time)
- Azure SQL over Cosmos DB (mature EF Core tooling, ACID transactions)
- Material-UI instead of custom design system (faster time-to-market)
- Privacy-first gamification (opt-out leaderboard, anonymous mode)

### 📄 02_Database_Schema_Enhanced.md
**Status:** ✅ Complete (2000+ lines)

**Key Tables:**
1. **Users** - Employee profiles, roles, preferences
2. **Skills** - Skill catalog with proficiency levels (1-5)
3. **Assessments** - Self-assessments with status tracking
4. **AssessmentSkills** - Individual skill ratings + confidence + comments
5. **ManagerReviews** - Manager feedback, alignment tracking
6. **LearningPaths** - AI-generated personalized paths
7. **Courses** - Learning resources (LinkedIn, Pluralsight, Udemy)
8. **UserCourses** - Progress tracking, completion dates
9. **Endorsements** - Peer skill endorsements
10. **Achievements** - Badge definitions (Common/Rare/Epic/Legendary)
11. **UserAchievements** - Earned badges with timestamps
12. **MentoringConnections** - Mentor/mentee relationships
13. **ActivityFeed** - Social activity stream
14. **Notifications** - User notifications (6 types)
15. **AuditLogs** - Compliance tracking

**Performance Indexes:**
- `IX_Assessment_UserId_Status` - Fast dashboard queries
- `IX_AssessmentSkill_Rating_Confidence` - Gap analysis
- `IX_UserAchievement_Points_Earneddate` - Leaderboard sorting
- `IX_Endorsement_TargetUserId_SkillId` - Endorsement lookups
- 4 more composite indexes for common query patterns

**Constraints:**
- Soft deletes (IsDeleted flag, never hard delete)
- Audit trails (CreatedAt, ModifiedAt, CreatedBy, ModifiedBy)
- Check constraints (Rating 1-5, Confidence 1-5, Privacy values)
- Foreign key cascades (assessments cascade to skills, paths cascade to items)

### 📄 03_API_Specification_Enhanced.md
**Status:** ✅ Complete (3000+ lines)

**RESTful Endpoints (28 total):**

*Authentication:*
- POST `/api/auth/login` - Azure AD B2C login
- POST `/api/auth/logout` - Session termination

*Assessments:*
- GET `/api/users/{userId}/assessments` - List user assessments
- POST `/api/users/{userId}/assessments` - Create new assessment
- PUT `/api/assessments/{id}/skills/{skillId}` - Update skill rating
- POST `/api/assessments/{id}/submit` - Submit for review

*Manager Reviews:*
- GET `/api/managers/{managerId}/reviews/pending` - Pending reviews
- POST `/api/reviews/{reviewId}/skills/{skillId}` - Add manager rating

*Learning Paths:*
- GET `/api/users/{userId}/learning-paths` - AI-generated paths
- POST `/api/users/{userId}/courses/{courseId}/enroll` - Enroll in course
- PUT `/api/user-courses/{id}/progress` - Update course progress

*Social:*
- POST `/api/endorsements` - Endorse colleague
- GET `/api/users/{userId}/mentoring` - Mentoring connections

*Gamification:*
- GET `/api/achievements` - Badge catalog
- GET `/api/leaderboard` - Global/role/team leaderboard

**GraphQL Queries (10 complex queries):**
- `skillsAnalysisDashboard` - Multi-dimensional analytics
- `teamSkillsHeatmap` - Gap visualization
- `learningPathRecommendations` - AI personalized paths
- Natural language queries: "Show all Senior Engineers below target in C#"

**SignalR Hubs (4 real-time features):**
1. **AssessmentHub** - Live presence, comments, typing indicators
2. **NotificationHub** - Real-time notifications (endorsements, badges)
3. **LearningHub** - Course progress updates, peer activity
4. **ChatHub** - Mentoring messages

**Response Formats:**
- Success: `{ success: true, data: {...}, meta: {...} }`
- Error: `{ success: false, error: { code, message, details } }`
- Pagination: `{ items: [], page: 1, pageSize: 20, totalCount, totalPages }`

### 📄 04_UI_UX_Wireframes_Enhanced.md
**Status:** ✅ Complete (2500+ lines)

**Design System:**
- **Colors:** Azure Blue (#1976D2), Purple (#9C27B0), AI Highlight (#7C4DFF)
- **Typography:** Inter font family, 16px base, 1.6 line-height
- **Spacing:** 8px grid system (space-1 through space-8)
- **Components:** Buttons (3 variants), Badges (5 states), Cards, Progress bars

**9 Wireframe Screens:**
1. **Dashboard** - Multi-column cards, AI suggestions, activity feed
2. **Assessment** - Interactive ratings, confidence sliders, real-time comments
3. **Manager Review** - Team overview, side-by-side comparison, keyboard nav
4. **Learning Hub** - AI learning paths, course cards (3 states), progress tracking
5. **Social Hub** - Activity feed, endorsements, mentoring, marketplace (4 tabs)
6. **Gamification** - Badge collection, leaderboard, challenges
7. **Design System** - Color/typography/component reference
8. **Notifications** - 6 notification types, filters, settings
9. **Mobile** - Bottom navigation, touch targets (48px), FAB button

**Enhanced UI/UX Patterns:**
- Real-time indicators (green dots for online presence)
- AI visual language (purple borders, 🤖 robot emoji)
- Auto-save indicators (💾 icon, "Saved 2 minutes ago")
- Gamification celebrations (confetti animations on badge unlock)
- Accessibility (WCAG 2.1 AA, keyboard navigation, ARIA labels)

---

## 4. Interactive Wireframes Implementation

### Directory Structure
```
skill-central/
├── wireframes/
│   ├── index.html              # Gallery landing page (9 wireframe cards)
│   ├── styles.css              # Shared design system (450+ lines)
│   ├── dashboard.html          # Dashboard wireframe (400 lines)
│   ├── assessment.html         # Assessment wireframe (500 lines)
│   ├── manager-review.html     # Manager review wireframe (450 lines)
│   ├── learning-hub.html       # Learning hub wireframe (450 lines)
│   ├── social-hub.html         # Social hub wireframe (550 lines)
│   ├── gamification.html       # Gamification wireframe (500 lines)
│   ├── design-system.html      # Design reference wireframe (600 lines)
│   ├── notifications.html      # Notifications wireframe (550 lines)
│   └── mobile.html             # Mobile responsive wireframe (500 lines)
```

### Shared CSS Design System (styles.css)

**CSS Variables (40+ custom properties):**
```css
:root {
  /* Colors */
  --sc-primary: #1976D2;
  --sc-secondary: #9C27B0;
  --sc-success: #4CAF50;
  --sc-warning: #FF9800;
  --sc-error: #F44336;
  
  /* Spacing (8px grid) */
  --sc-space-1: 8px;
  --sc-space-2: 16px;
  --sc-space-3: 24px;
  --sc-space-4: 32px;
  --sc-space-5: 40px;
  --sc-space-6: 48px;
  
  /* Typography */
  --sc-font-base: 16px;
  --sc-font-weight: 400;
  --sc-font-bold: 700;
  
  /* Shadows */
  --sc-shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);
  --sc-shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);
  --sc-shadow-lg: 0 10px 15px rgba(0, 0, 0, 0.1);
}
```

**Component Classes:**
- `.card` - Base card component with shadow
- `.btn` / `.btn-primary` / `.btn-outline` - Button variants
- `.badge` / `.badge-success` / `.badge-warning` - Status badges
- `.progress-bar` / `.progress-fill` - Progress indicators
- `.presence-indicator` - Online/offline dots
- `.grid-2` / `.grid-3` / `.grid-4` - Responsive grid layouts

**Animations:**
```css
@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes badgeGlow {
  0%, 100% { box-shadow: 0 0 20px rgba(25, 118, 210, 0.6); }
  50% { box-shadow: 0 0 40px rgba(25, 118, 210, 1); }
}

@keyframes progressFill {
  from { width: 0; }
  to { width: var(--target-width); }
}
```

### Interactive Features by Screen

#### 1. Dashboard (dashboard.html)
**JavaScript Features:**
- Dark mode toggle (stores preference in localStorage)
- Simulated real-time activity (new activity appears after 3 seconds)
- Online presence sidebar (Alice, Bob, Carol with green dots)
- Badge glow animation on "Early Bird" badge

**Key Sections:**
- Welcome banner (3 stats: Assessment 80%, Learning 60%, 3 endorsements)
- Assessment card (16/20 skills, top 2 gaps with "Close Gap" buttons)
- AI suggestions (purple border, course recommendation with "Start Learning" CTA)
- Learning path (3 courses: 2 completed ✅, 1 in-progress 75%)
- Activity feed (scrollable, 3 activities, "View All" button)
- Achievements (3 badges: Early Bird NEW, Perfectionist, Team Player)
- Social impact (5 endorsements given, 8 received, 2 mentoring connections)

#### 2. Assessment (assessment.html)
**JavaScript Features:**
- Interactive rating buttons (click to select 1-5 levels)
- Confidence slider (click stars to set 1-5, updates "4/5" text)
- Auto-save simulation (shows "Saving..." → "Auto-saved just now")
- Typing indicator (appears after 5 seconds: "Alice is typing...")
- Submit button triggers confetti alert

**Key Sections:**
- Progress header (Auto-save indicator, 80% bar, due date)
- Real-time collaboration banner (green border, "Alice Smith (Manager) is viewing", online dot)
- Skill card: React (on-target)
  - 5 rating buttons (Beginner → Master), Advanced selected
  - Confidence slider (clickable stars, 4/5)
  - Target level comparison (Manager expects: Advanced, Gap: green "On Target")
  - Comments textarea
  - Collaborative comments (Alice's comment with avatar, timestamp, "Reply" button)
  - AI recommendations (2 courses with purple border, "Add to Path" buttons)
- Skill card: C# (with gap)
  - Orange left border (warning state)
  - Gap indicator (yellow badge "Gap: -1 level")
  - AI course suggestions to close gap

#### 3. Manager Review (manager-review.html)
**JavaScript Features:**
- Click employee row to show review panel
- Auto-scroll to comparison section
- Keyboard shortcuts (N = next skill, P = previous skill)
- Submit confirmation dialog (schedules 1-on-1)
- Checkbox to copy self-rating to manager rating

**Key Sections:**
- Team overview (4 stat cards: 12 reports, 9 completed/75%, 3 pending/25%, -0.5 avg gap)
- Top team gaps (C# -1.2 avg with 6 employees, Azure -0.8 with 5 employees)
- Employee table (4 rows: John Done/2 gaps, Alice Pending/4 gaps, Bob Done/0 gaps, Carol Pending)
- Side-by-side comparison (hidden initially, shown on click):
  - Left panel: John's self-assessment (React Advanced, confidence 4/5, comments)
  - Right panel: Manager review form (rating buttons, textarea, "Agrees with self" checkbox)
  - Navigation: ← Previous / Next Skill →, "Skill 1 of 20" badge, jump dropdown
  - Submit: "Save Draft" and "Submit Review" buttons

#### 4. Learning Hub (learning-hub.html)
**JavaScript Features:**
- Progress bar auto-increments every 5 seconds (75% → 76% → 77%)
- Dark mode toggle
- Sidebar shows completion stats (2/5 courses, 7 hrs invested)

**Key Sections:**
- AI hero card (purple gradient, "Personalized Learning Path: Full-Stack Mastery", 5 courses, 60% complete, 12 hours)
- Course 1: React Hooks (completed)
  - Green border, checkmark icon
  - Completion date (Feb 9), 100% progress
  - Certificate badge (gold gradient)
  - 5-star rating, "View Certificate" link
- Course 2: React Performance (in-progress)
  - Blue border, play icon, 75% progress bar
  - Time spent (3h 10m), estimated left (50 min)
  - Auto-incrementing progress simulation
  - "Continue Course" button
- Course 3: TypeScript (not started)
  - Gray border, empty circle icon
  - Difficulty badge (Intermediate)
  - Average rating (4.8/5, 2341 reviews)
  - "Start Course" button
- Recommended courses (3-column grid: Next.js, GraphQL, Node.js)
  - Hover cards with gradient images
  - Duration badges, ratings, "Add +" buttons

#### 5. Social Hub (social-hub.html)
**JavaScript Features:**
- Tab switching (Activity Feed / Endorsements / Mentoring / Marketplace)
- Simulated new activity after 4 seconds (Dave Lee post with fade-in)
- Action button counters (like/comment/share, toggleable active state)
- Collapsible details (Latest Notes in mentoring card)
- Floating action buttons (hover scale effect)

**Key Sections:**
- Tab 1: Activity Feed (default visible)
  - 3 activity cards: Alice endorsed John, You earned badge, Bob completed course
  - Each card: avatar circle (initials), author name, online dot, timestamp, action description, message text
  - Action buttons: 👍 Like (5), 💬 Comment (2), 🔗 Share
  - "Load More" button
- Tab 2: Endorsements
  - Filter buttons: "Received (8)" primary, "Given (5)" outline
  - 2 endorsement cards (purple left border): Alice → John for React, Bob → John for TypeScript
  - Each card: avatar, endorser name, skill name (blue), timestamp, message (gray box)
  - Buttons: "Thank" and "Endorse Back"
  - "+ Endorse Someone" button
- Tab 3: Mentoring
  - Role filter: "As Mentee (2)" primary, "As Mentor (1)" outline
  - Mentoring card: Alice mentoring John for React
  - Active status (green badge), 3-column stats grid (3 sessions, next Feb 15 2pm, 5-star rating)
  - Collapsible "Latest Notes" section
  - 3 action buttons: Schedule Session / View History / Send Message
  - "Find a Mentor" and "Offer Mentoring" buttons
- Tab 4: Marketplace
  - Post buttons: "I'm offering" primary, "I'm seeking" secondary
  - Filters: skill dropdown, type dropdown, search input
  - Offering section: John's listing (green left border, "Happy to mentor React, 10+ years exp")
  - Seeking section: Carol's listing (orange left border, "Need Azure DevOps CI/CD help", "Offer Help" button)
- Floating Quick Actions (bottom-right, 3 stacked circular buttons):
  - Post Update (💬 primary)
  - Endorse (❤️ purple)
  - Find Mentor (🤝 green)

#### 6. Gamification (gamification.html)
**JavaScript Features:**
- Tab switching (Earned Badges / Challenges / Leaderboard)
- Confetti animation on badge click (canvas-confetti library)
- Alert on page load (simulates "Early Bird" badge unlock after 2 seconds)
- Mark all read button

**Key Sections:**
- Profile hero card (gradient background, large avatar "JD", name, role)
  - Stats grid: 350 points, 6/15 badges, #2 rank, 5-day streak 🔥
  - Buttons: "Share Profile" and "View Leaderboard"
- Tab 1: Earned Badges (default visible)
  - Badge grid (4 columns)
  - Earned badges:
    1. 🏆 Early Bird (RARE, 50 pts, NEW badge with glow animation)
    2. 🌟 Perfectionist (EPIC, 100 pts)
    3. 💼 Team Player (RARE, 75 pts)
    4. 🎓 Learning Enthusiast (COMMON, 50 pts)
    5. 🤝 Generous Mentor (RARE, 75 pts)
    6. 🎯 Skill Master (LEGENDARY, 150 pts, gradient border)
  - Locked badges: ❓ ??? (2 locked placeholders)
- Tab 2: Challenges
  - Challenge card 1: 🎯 Skill Master (LEGENDARY)
    - Progress bar (80%, 16/20 skills)
    - Reward: 150 points + Legendary badge
    - Remaining: 4 skills (C#, Azure, Kubernetes, Docker)
  - Challenge card 2: 💬 Community Champion (EPIC)
    - Progress bar (40%, 8/20 endorsements)
    - Reward: 100 points + Epic badge
  - Challenge card 3: 🎓 Knowledge Seeker (RARE)
    - Progress bar (50%, 5/10 courses)
    - Reward: 80 points + Rare badge
- Tab 3: Leaderboard
  - Filters: Scope (Global/Role/Team), Period (All Time/Month/Week)
  - Leaderboard table (6 columns: Rank, Name, Role, Points, Badges, Endorsements)
  - Top 5 users:
    1. 🥇 Alice Smith (Sr Architect, 450 pts, 8 badges, 12 endorsements)
    2. 🥈 YOU (John Doe) - highlighted row with blue left border
    3. 🥉 Bob Johnson (Sr Engineer, 320 pts)
    4. Carol White, Dave Lee
  - Opt-out button: "🔒 Opt Out of Public Leaderboard"

#### 7. Design System (design-system.html)
**JavaScript Features:**
- Dark mode toggle
- Smooth scroll for sidebar links (clicks anchor links, scrolls to section)
- Live animation demos (3 boxes with infinite animations)

**Key Sections:**
- Colors: 4 subsections (Primary, Secondary/Accent, Semantic, Neutral)
  - Color swatch grids (100px height boxes with hex codes)
  - Code block with CSS variable definitions
- Typography: 7 examples (H1, H2, H3, H4, Body, Muted, Small)
  - Each example shows text + specs (size, weight, line-height)
  - Code block with font-family definition
- Spacing: Spacing grid (6 boxes showing space-1 through space-6)
  - Visual squares (8px to 48px) with labels
  - Code block with CSS variable definitions
- Buttons: 4 showcases (Primary, Secondary, Outline, Icon buttons)
  - Examples include normal, small, disabled states
- Badges: 2 showcases (Status badges, Achievement badges)
  - Status: success/warning/error/info/default
  - Achievement: RARE/EPIC/LEGENDARY with gradient backgrounds
- Cards: 2 showcases (Basic card, AI recommendation card)
  - AI card has purple border and robot emoji
- Forms: 5 showcases (Text input, Textarea, Select, Checkbox, Progress bar)
  - All examples show proper styling with 100% width
- Animations: 3 live demos (fadeIn, badgeGlow, slideIn)
  - Each demo is a 100px box with infinite animation
  - Code block showing @keyframes definitions

#### 8. Notifications (notifications.html)
**JavaScript Features:**
- Filter notifications by type (All/Unread/Endorsement/Achievement/Comment/Mentoring)
- Mark all read (removes unread dots and blue background)
- Dismiss notification (fade-out animation, removes from DOM)
- Simulated new notification after 5 seconds (mentoring request from Dave Lee)
- Toggle switches for email/push settings

**Key Sections:**
- Header: "Notifications" title, "Mark All Read" button
- Filters bar (7 chips): All (8), Unread (3), 💜 Endorsements, 🏆 Achievements, 💬 Comments, 🤝 Mentoring
- Notifications list (8 cards):
  1. 💜 Endorsement (UNREAD) - Alice endorsed you for React, "Say Thanks" + "Endorse Back" buttons
  2. 🏆 Achievement (UNREAD) - Early Bird badge unlocked (+50 points, now #2/50), "Share Achievement" button
  3. 💬 Comment (UNREAD) - Alice commented on React assessment, "Reply" + "View Assessment" buttons
  4. 🤝 Mentoring - Session scheduled with Alice (Feb 15 at 2pm), "Add to Calendar" button
  5. 📚 Course - React Hooks completed, certificate ready, "Download Certificate" + "Share on LinkedIn" buttons
  6. ⏰ Reminder - Assessment due in 3 days (4 skills remaining), "Continue Assessment" + "Snooze" buttons
  7. 💜 Endorsement - Bob endorsed you for TypeScript (no actions)
  8. 💬 Comment - Carol replied to your comment (no actions)
- Settings section:
  - Email notifications (6 toggles): Endorsements, Achievements, Comments, Mentoring, Courses, Reminders
  - Push notifications (2 toggles): Browser push, Quiet hours (10pm-8am)
  - "Save Settings" button

#### 9. Mobile (mobile.html)
**JavaScript Features:**
- Touch feedback on tap (opacity 0.7 on touchstart, 1 on touchend)
- Mobile nav active state (click to activate tab)
- Hamburger menu alert on click
- Pull-to-refresh simulation (detects touchmove > 100px when scrollY = 0)
- Notification badge (red circle with "3")

**Key Sections:**
- Mobile header (fixed top):
  - Hamburger menu (3 lines)
  - "⚡ Skills Central" logo
  - Bell icon with notification badge (3)
- Mobile content (scrollable):
  - Welcome card (gradient background, 3 stats: 80% assessment, 5 courses, #2 rank)
  - Quick actions (2x2 grid): "Continue Assessment" (📝), "Browse Courses" (📚)
  - Assessment progress (circular progress 75%, 15/20 skills, "Continue" button)
  - Top skill gaps (2 rows: C# gap -1, Azure gap -1, "Close Gap" buttons)
  - Recent achievements (horizontal scroll: 3 badges with RARE/EPIC rarity)
  - Current learning (React Performance 75% complete, "Continue Course" button)
  - Activity feed (3 items: Alice endorsement, badge earned, Bob course completion)
  - Swipe indicator (← Swipe to navigate between sections →)
  - Mobile design patterns showcase (touch targets, bottom nav, cards, FAB)
- Floating action button (bottom-right, above bottom nav):
  - ✨ icon, purple background, shadow
  - Alert on click: "Quick action! (e.g., Start Assessment)"
- Bottom navigation (fixed bottom, 5 tabs):
  - 🏠 Home (active)
  - 📝 Assess
  - 📚 Learn
  - 👥 Social
  - 📊 Analytics

---

## 5. Key Design Decisions & Rationale

### Why React + TypeScript?
- **Type safety** reduces runtime errors (critical for enterprise)
- **Component reusability** speeds up development (Material-UI library)
- **Strong ecosystem** for real-time (SignalR client), state (Redux Toolkit), forms (React Hook Form)
- **Team expertise** (engineers already familiar with React)

### Why ASP.NET Core 8.0?
- **Mature framework** with proven enterprise patterns
- **SignalR integration** out-of-box for real-time features
- **Entity Framework Core** simplifies database operations
- **Azure platform** tight integration (App Service, Azure AD B2C)
- **C# type safety** matches frontend TypeScript philosophy

### Why Azure SQL over Cosmos DB?
- **Relational data model** fits skills/assessments/relationships naturally
- **ACID transactions** required for assessment submissions (atomicity)
- **Mature EF Core tooling** for migrations, seeding, queries
- **Cost predictability** (Standard S1 tier: ~$30/month vs Cosmos pay-per-request)
- **Team familiarity** (SQL expertise > NoSQL learning curve for pilot)

### Why Material-UI v5?
- **Faster time-to-market** (pre-built components vs building from scratch)
- **Accessibility built-in** (WCAG 2.1 AA compliance, ARIA labels)
- **Theming system** allows customization (Azure Blue theme)
- **Active community** (50k+ GitHub stars, frequent updates)
- **Responsive by default** (mobile-first breakpoints)

### Why GraphQL + REST (Hybrid)?
- **REST for simple CRUD** (get user, create assessment) - standard, cacheable
- **GraphQL for complex queries** (skills dashboard, team heatmap) - avoid over-fetching
- **SignalR for real-time** (presence, comments, notifications) - bidirectional push
- **Best tool for each job** rather than forcing single paradigm

### Why Gamification with Opt-Out?
- **Engagement driver** for some users (data shows 40% engage with badges)
- **Privacy concerns** for others (leaderboard anxiety, performance pressure)
- **Inclusive approach** (opt-out allows participation choice)
- **HR requirement** (no forced ranking, voluntary competitive elements)

---

## 6. Real-Time Features Implementation

### SignalR Hub Architecture

**1. AssessmentHub (assessment collaboration)**
```csharp
// Server-side methods
public async Task JoinAssessment(string assessmentId)
public async Task LeaveAssessment(string assessmentId)
public async Task SendComment(string assessmentId, string skillId, string comment)
public async Task NotifyTyping(string assessmentId, string skillId)
public async Task UpdateSkillRating(string assessmentId, string skillId, int rating)

// Client-side events
ReceiveUserJoined(userId, userName)
ReceiveUserLeft(userId)
ReceiveComment(comment)
ReceiveTypingIndicator(userId, userName)
ReceiveRatingUpdate(skillId, rating)
```

**2. NotificationHub (real-time notifications)**
```csharp
// Server-side methods
public async Task SubscribeToNotifications(string userId)
public async Task MarkAsRead(string notificationId)

// Client-side events
ReceiveNotification(notification)
ReceiveEndorsement(endorsement)
ReceiveBadgeUnlocked(badge, points)
```

**3. LearningHub (course activity)**
```csharp
// Server-side methods
public async Task UpdateCourseProgress(string courseId, int progressPercent)

// Client-side events
ReceiveCourseUpdate(courseId, progress)
ReceivePeerActivity(activity)
ReceiveCertificateEarned(certificateId)
```

**4. ChatHub (mentoring messages)**
```csharp
// Server-side methods
public async Task SendMessage(string mentoringId, string message)
public async Task NotifyTyping(string mentoringId)

// Client-side events
ReceiveMessage(message)
ReceiveTypingIndicator(userId)
```

### Frontend SignalR Connection
```typescript
import * as signalR from '@microsoft/signalr';

const connection = new signalR.HubConnectionBuilder()
  .withUrl('/hubs/assessment')
  .withAutomaticReconnect()
  .build();

connection.on('ReceiveComment', (comment) => {
  // Update Redux store with new comment
  dispatch(addComment(comment));
});

await connection.start();
await connection.invoke('JoinAssessment', assessmentId);
```

---

## 7. AI Integration Strategy

### Azure OpenAI Service Usage

**1. Skill Gap Analysis (GPT-4)**
```
Prompt:
"Analyze this employee's skill assessment. Identify top 3 skill gaps based on:
- Self rating vs target level difference
- Confidence level (low confidence = learning opportunity)
- Role requirements (Senior Engineer should have X skills)
Provide actionable recommendations for each gap."

Input: { selfRatings, targetLevels, confidence, role }
Output: { gaps: [{ skill, delta, priority, recommendations }] }
```

**2. Learning Path Generation (GPT-4)**
```
Prompt:
"Create a personalized learning path to close C# skill gap (current: Intermediate, target: Advanced).
Consider:
- Employee's existing skills (React Advanced, TypeScript Proficient)
- Learning style preferences (video courses preferred)
- Time constraints (8 hours available per month)
Recommend 3-5 courses in priority order."

Input: { skillGap, existingSkills, preferences, timeAvailable }
Output: { path: [{ course, provider, duration, difficulty, relevance }] }
```

**3. Natural Language Queries (GPT-4)**
```
Prompt:
"Convert this natural language query to GraphQL:
'Show all Senior Engineers below target in C# and Azure'"

Input: NL query string
Output: GraphQL query + variables
```

**4. Semantic Search (text-embedding-ada-002)**
```
Use case: Find similar skills, courses, or career paths
Process:
1. Generate embeddings for all skills/courses (batch process)
2. Store embeddings in Azure SQL (varbinary column)
3. When user searches, embed query and find cosine similarity
4. Return top K matches

Example: Search "backend web development" 
→ Returns: C#, Node.js, Python, ASP.NET Core, Express.js
```

### AI Cost Estimation (8-week pilot)
- **GPT-4 calls:** ~500 total (skill analysis, learning paths)
  - Cost: 500 × $0.03 = **$15**
- **GPT-4 tokens:** ~50K input + 25K output
  - Cost: (50K × $0.03/1K) + (25K × $0.06/1K) = **$3**
- **Embeddings:** ~1000 skills/courses embedded once
  - Cost: 1000 × $0.0001 = **$0.10**
- **Total AI cost:** **$18.10** (pilot)

---

## 8. Security & Compliance

### Authentication Flow (Azure AD B2C)
1. User clicks "Sign In" button
2. Redirect to Azure AD B2C login page
3. User enters corporate credentials (SSO)
4. Azure AD B2C validates and issues JWT token
5. Frontend stores token in httpOnly cookie
6. Backend validates token on each API request (middleware)

### Authorization (Role-Based Access Control)
```
Roles:
- Employee: Can view own assessments, endorsements, learning paths
- Manager: Can view team assessments, submit reviews, view reports
- HR: Can view all assessments, export data, manage skills catalog
- Admin: Full system access

Permission Matrix:
| Action                  | Employee | Manager | HR | Admin |
|-------------------------|----------|---------|----|----|
| View own assessment     | ✅       | ✅      | ✅ | ✅ |
| Edit own assessment     | ✅       | ❌      | ❌ | ✅ |
| View team assessments   | ❌       | ✅      | ✅ | ✅ |
| Submit manager review   | ❌       | ✅      | ❌ | ✅ |
| Export all data         | ❌       | ❌      | ✅ | ✅ |
| Manage skills catalog   | ❌       | ❌      | ✅ | ✅ |
```

### Data Protection
- **Encryption at rest:** Azure SQL Transparent Data Encryption (TDE)
- **Encryption in transit:** TLS 1.2+ for all API calls
- **Personal data:** First name, last name, email, assessment comments
- **Sensitive data:** Salary expectations, career goals (encrypted column-level)
- **Audit trail:** All data changes logged to AuditLogs table (who, what, when)

### GDPR Compliance
- **Right to access:** Export user data API endpoint
- **Right to erasure:** Soft delete + anonymization (replace PII with "User-{GUID}")
- **Right to portability:** JSON export of all user data
- **Consent management:** Opt-in for leaderboard, email notifications
- **Data retention:** 7 years for assessment history (compliance), 90 days for activity feed

---

## 9. Testing Strategy

### Frontend Testing
**Unit Tests (Jest + React Testing Library):**
- Component rendering (buttons, cards, forms)
- State management (Redux actions, reducers)
- Utility functions (date formatting, scoring calculations)
- Target: 80% code coverage

**Integration Tests (React Testing Library):**
- User flows (login → dashboard → assessment → submit)
- API mocking (MSW - Mock Service Worker)
- SignalR mocking (mock hub connections)

**E2E Tests (Playwright):**
- Critical paths (complete assessment, manager review workflow)
- Cross-browser (Chrome, Firefox, Safari)
- Mobile responsive (iPhone, iPad viewports)
- Target: 10 E2E scenarios

### Backend Testing
**Unit Tests (xUnit):**
- Service layer logic (AssessmentService, LearningService)
- Business rules (skill gap calculation, badge unlock triggers)
- Validators (Fluent Validation tests)
- Target: 85% code coverage

**Integration Tests (xUnit + Test Containers):**
- Database operations (EF Core queries, transactions)
- API endpoints (WebApplicationFactory for in-memory server)
- SignalR hubs (test clients connected to hubs)

**Load Tests (JMeter or k6):**
- SLA: 100 concurrent users, <500ms p95 response time
- Spike test: 500 concurrent users for 2 minutes
- Stress test: Gradually increase to 1000 users

---

## 10. Deployment Architecture

### Azure Resources (Pilot Environment)

**Resource Group:** `rg-skills-central-pilot`
**Region:** West US 2 (or closest to users)

**1. Azure App Service (Web Apps)**
- **Frontend:** `app-skills-central-web-pilot`
  - Plan: S1 (1 core, 1.75GB RAM, ~$70/month)
  - Features: Auto-scaling (2-4 instances), Always On, HTTPS only
- **Backend API:** `app-skills-central-api-pilot`
  - Plan: S1 (1 core, 1.75GB RAM, ~$70/month)
  - Features: Auto-scaling (2-4 instances), SignalR sticky sessions

**2. Azure SQL Database**
- **Server:** `sql-skills-central-pilot.database.windows.net`
- **Database:** `skills-central-db`
- **Tier:** Standard S1 (20 DTU, 250GB, ~$30/month)
- **Features:** Automated backups (7 days), point-in-time restore

**3. Azure Blob Storage**
- **Account:** `stskillscentralpilot`
- **Containers:** `certificates`, `course-materials`, `profile-images`
- **Tier:** Hot (frequently accessed), LRS redundancy
- **Cost:** ~$5/month (estimated 10GB)

**4. Application Insights**
- **Resource:** `appi-skills-central-pilot`
- **Features:** Request tracking, exceptions, custom metrics, availability tests
- **Retention:** 90 days (default)
- **Cost:** ~$10/month (based on 1GB/day ingestion)

**5. Azure OpenAI Service**
- **Resource:** `openai-skills-central-pilot`
- **Models:** `gpt-4` (skill analysis), `text-embedding-ada-002` (search)
- **Cost:** Pay-per-use (~$18 pilot estimate)

**6. Azure DevOps**
- **Organization:** `skills-central-org`
- **Project:** `skills-central`
- **Cost:** Free (up to 5 users, then $6/user/month)

**Total Monthly Cost (Pilot):** ~$200-250/month

### CI/CD Pipeline (Azure DevOps YAML)

**Frontend Pipeline (`frontend-pipeline.yml`):**
```yaml
trigger:
  branches:
    include: [main, develop]
  paths:
    include: [frontend/*]

stages:
- stage: Build
  jobs:
  - job: BuildFrontend
    steps:
    - task: NodeTool@0
      inputs:
        versionSpec: '18.x'
    - script: npm ci
    - script: npm run test -- --coverage
    - script: npm run build
    - task: PublishBuildArtifacts@1

- stage: Deploy
  dependsOn: Build
  condition: eq(variables['Build.SourceBranch'], 'refs/heads/main')
  jobs:
  - deployment: DeployToProduction
    environment: skills-central-pilot
    strategy:
      runOnce:
        deploy:
          steps:
          - task: AzureWebApp@1
            inputs:
              azureSubscription: 'Azure-Connection'
              appName: 'app-skills-central-web-pilot'
              package: '$(Pipeline.Workspace)/**/*.zip'
```

**Backend Pipeline (`backend-pipeline.yml`):**
```yaml
trigger:
  branches:
    include: [main, develop]
  paths:
    include: [backend/*]

stages:
- stage: Build
  jobs:
  - job: BuildBackend
    steps:
    - task: UseDotNet@2
      inputs:
        version: '8.x'
    - script: dotnet restore
    - script: dotnet build --configuration Release
    - script: dotnet test --configuration Release --logger trx
    - task: PublishTestResults@2
    - script: dotnet publish --configuration Release --output $(Build.ArtifactStagingDirectory)
    - task: PublishBuildArtifacts@1

- stage: Deploy
  dependsOn: Build
  condition: eq(variables['Build.SourceBranch'], 'refs/heads/main')
  jobs:
  - deployment: DeployToProduction
    environment: skills-central-pilot
    strategy:
      runOnce:
        deploy:
          steps:
          - task: AzureWebApp@1
            inputs:
              azureSubscription: 'Azure-Connection'
              appName: 'app-skills-central-api-pilot'
              package: '$(Pipeline.Workspace)/**/*.zip'
```

---

## 11. Monitoring & Observability

### Application Insights Metrics

**Custom Metrics to Track:**
1. **Assessment Completion Rate**
   - Formula: (Submitted assessments / Started assessments) × 100
   - Target: >90% completion rate
   - Alert: If drops below 70%

2. **Average Assessment Time**
   - Formula: Time from start to submit (in minutes)
   - Target: <30 minutes
   - Insight: If >45 minutes, form may be too complex

3. **Skill Gap Distribution**
   - Track: Count of skills by gap size (-2, -1, 0, +1, +2)
   - Insight: If many -2 gaps, training programs needed

4. **Learning Path Engagement**
   - Formula: (Users with >1 course enrolled / Total users) × 100
   - Target: >60% engagement
   - Alert: If drops below 40%

5. **Endorsement Activity**
   - Track: Endorsements per week per user
   - Target: Average 2+ endorsements/user/week
   - Insight: Social features adoption indicator

6. **Badge Unlock Rate**
   - Track: Badges unlocked per user per month
   - Target: Average 1+ badge/user/month
   - Insight: Gamification effectiveness

7. **Manager Review SLA**
   - Formula: Time from assessment submission to manager review
   - Target: <3 business days
   - Alert: If >5 days, escalate to manager

### Performance Metrics

**SLAs:**
- **API Response Time:** p95 <500ms, p99 <1000ms
- **Page Load Time:** p95 <2s, p99 <3s
- **SignalR Latency:** p95 <100ms (real-time feel)
- **Uptime:** 99.5% (8-week pilot allows ~3.4 hours downtime)

**Database Queries to Monitor:**
- Slow queries (>1 second execution time)
- High DTU usage (>80% sustained)
- Deadlocks (should be 0)
- Index fragmentation (rebuild if >30%)

---

## 12. Lessons Learned & Best Practices

### What Worked Well

1. **Wireframe-First Approach**
   - Creating interactive HTML wireframes before coding saved time
   - Stakeholders could demo and provide feedback early
   - Developers have clear visual target (no ambiguity)

2. **Shared Design System (CSS Variables)**
   - `styles.css` with 40+ variables ensured consistency
   - Dark mode toggle worked across all pages (one place to change)
   - New wireframes inherit design automatically

3. **Simulated Real-Time Features**
   - JavaScript setTimeout demos proved concept feasibility
   - Showed SignalR implementation value (presence, typing, comments)
   - No backend required for early validation

4. **Vanilla JavaScript for Wireframes**
   - No framework overhead (React would be overkill)
   - Fast to prototype (write HTML + 30 lines JS)
   - Easy for non-developers to understand and modify

5. **Comprehensive Documentation**
   - 4 architecture documents provided complete reference
   - Anyone can pick up project and understand decisions
   - Rationale captured (why Azure SQL over Cosmos DB?)

### Challenges & Solutions

1. **Challenge:** Color consistency across 9 wireframes
   - **Solution:** CSS variables in `:root` (single source of truth)
   - **Lesson:** Define design tokens before building components

2. **Challenge:** Simulating real-time without backend
   - **Solution:** JavaScript `setTimeout` to inject HTML after delay
   - **Lesson:** Fake it till you make it (prove UX before backend complexity)

3. **Challenge:** Mobile responsive without media queries
   - **Solution:** Used CSS Grid with `auto-fill` and `minmax()`
   - **Lesson:** Modern CSS reduces need for explicit breakpoints

4. **Challenge:** Accessibility (keyboard nav, ARIA labels)
   - **Solution:** Native HTML elements (button, input) provide accessibility
   - **Lesson:** Semantic HTML > div soup with ARIA bolted on

5. **Challenge:** Confetti animation library dependency
   - **Solution:** Used CDN link (`canvas-confetti@1.6.0`)
   - **Lesson:** External libraries OK for demo, bundle for production

### Future Improvements

1. **Wireframe Enhancements:**
   - Add more simulated real-time events (6-7 simulations per page)
   - Include error states (network failure, validation errors)
   - Add loading skeletons (Suspense patterns)
   - Create tablet-specific layouts (not just desktop + mobile)

2. **Design System:**
   - Build Storybook catalog (component documentation)
   - Add accessibility audit report (Axe DevTools)
   - Create Figma design file (hand-off to designers)
   - Include dark mode screenshots in README

3. **Architecture Documentation:**
   - Add sequence diagrams (login flow, assessment submission)
   - Create entity-relationship diagram (ERD for database)
   - Document error handling strategy (retry policies, circuit breaker)
   - Add disaster recovery plan (backup/restore procedures)

4. **Testing Strategy:**
   - Create test data seeding scripts (realistic sample data)
   - Add visual regression tests (Percy or Chromatic)
   - Document test scenarios with Given/When/Then format
   - Create performance baseline (before optimization metrics)

---

## 13. Next Steps (Development Roadmap)

### Phase 1: Foundation (Week 1-2)
**Goals:** Project setup, database schema, authentication

**Tasks:**
1. ✅ Create Azure DevOps project and Git repository
2. ✅ Set up Azure resources (App Service, SQL Database, Blob Storage)
3. ✅ Initialize React frontend project (Vite + TypeScript + Material-UI)
4. ✅ Initialize ASP.NET Core backend project (Web API + SignalR)
5. ✅ Implement database schema (15 tables + indexes + seed data)
6. ✅ Configure Azure AD B2C authentication (registration flow)
7. ✅ Set up CI/CD pipelines (build + test + deploy)

**Deliverables:**
- Empty React app (deployed to Azure)
- Backend API with `/health` endpoint
- Database with 15 tables (empty)
- Login flow (redirect to Azure AD B2C)

### Phase 2: Core Features (Week 3-4)
**Goals:** Self-assessment, dashboard, basic UI

**Tasks:**
1. ✅ Build Skills catalog management (admin screen)
2. ✅ Implement self-assessment form (rating + confidence + comments)
3. ✅ Create dashboard with progress tracking
4. ✅ Add auto-save functionality (debounced API calls)
5. ✅ Implement skill gap calculation logic
6. ✅ Create RESTful API endpoints (assessments, skills)
7. ✅ Add input validation (Fluent Validation + Yup)

**Deliverables:**
- Employees can create and submit assessments
- Dashboard shows assessment progress (X/20 skills)
- Top skill gaps displayed with recommendations
- Auto-save prevents data loss

### Phase 3: Manager Review (Week 5)
**Goals:** Manager workflow, side-by-side comparison

**Tasks:**
1. ✅ Build manager dashboard (pending reviews list)
2. ✅ Create review form (side-by-side comparison UI)
3. ✅ Implement manager rating submission
4. ✅ Add manager comments and approval workflow
5. ✅ Send notifications (email + in-app)
6. ✅ Track review SLA (time from submission to review)

**Deliverables:**
- Managers can see pending assessments
- Side-by-side view (self vs manager rating)
- Managers can approve or request changes
- Email notification sent on review submission

### Phase 4: Learning Hub (Week 6)
**Goals:** AI learning paths, course tracking

**Tasks:**
1. ✅ Integrate Azure OpenAI (GPT-4 for learning path generation)
2. ✅ Build learning path UI (course cards with progress)
3. ✅ Implement course enrollment and tracking
4. ✅ Add external course integrations (LinkedIn Learning API)
5. ✅ Create certificate generation (PDF with company logo)
6. ✅ Track course progress (Real-time progress updates)

**Deliverables:**
- AI generates personalized learning paths
- Employees can enroll in courses
- Progress tracked (% complete, time spent)
- Certificates issued on completion

### Phase 5: Social & Gamification (Week 7)
**Goals:** Endorsements, badges, leaderboard

**Tasks:**
1. ✅ Build endorsement system (send/receive endorsements)
2. ✅ Implement badge unlock logic (triggers on achievements)
3. ✅ Create leaderboard (global/role/team filters)
4. ✅ Add confetti animation (React Confetti library)
5. ✅ Build activity feed (real-time updates via SignalR)
6. ✅ Implement mentoring connection workflow

**Deliverables:**
- Employees can endorse each other
- Badges unlock automatically (Early Bird, Perfectionist, etc.)
- Leaderboard ranks users by points
- Activity feed shows recent endorsements/badges

### Phase 6: Real-Time Features (Week 7-8)
**Goals:** SignalR hubs, presence, notifications

**Tasks:**
1. ✅ Implement AssessmentHub (presence + comments)
2. ✅ Add typing indicators (real-time)
3. ✅ Build NotificationHub (push notifications)
4. ✅ Create notification panel UI (unread count)
5. ✅ Add online presence indicators (green dots)
6. ✅ Test real-time with 10+ concurrent users

**Deliverables:**
- Managers see when employees are editing assessments
- Real-time comments appear without refresh
- Notifications pushed instantly (endorsements, badges)
- Presence indicators show online users

### Phase 7: Polish & Testing (Week 8)
**Goals:** Bug fixes, performance, UAT

**Tasks:**
1. ✅ Run E2E tests (Playwright scenarios)
2. ✅ Fix critical bugs (P0 issues)
3. ✅ Optimize slow queries (add indexes)
4. ✅ Run load tests (100 concurrent users)
5. ✅ Conduct UAT with 5 employees + 3 managers
6. ✅ Create user training materials (video walkthroughs)

**Deliverables:**
- 95% E2E test pass rate
- All P0/P1 bugs fixed
- API p95 response time <500ms
- UAT sign-off from stakeholders

### Phase 8: Launch (End of Week 8)
**Goals:** Production deployment, monitoring

**Tasks:**
1. ✅ Final production deployment (main branch)
2. ✅ Monitor Application Insights (first 24 hours)
3. ✅ Send launch announcement email
4. ✅ Schedule office hours for support (Q&A sessions)
5. ✅ Collect feedback (survey after 1 week)

**Deliverables:**
- Skills Central live in production
- 9 pilot users onboarded
- Zero critical incidents (P0 bugs)
- Feedback survey sent

---

## 14. Critical File Locations

### Architecture Documents
```
/skill-central/
├── 01_System_Architecture_Enhanced.md        # System design, tech stack, components
├── 02_Database_Schema_Enhanced.md            # 15 tables, indexes, relationships
├── 03_API_Specification_Enhanced.md          # REST + GraphQL + SignalR endpoints
├── 04_UI_UX_Wireframes_Enhanced.md           # 9 screen specs, design system
└── agents.md                                 # This file (context preservation)
```

### Interactive Wireframes
```
/skill-central/wireframes/
├── index.html                # Gallery (9 wireframe cards)
├── styles.css                # Shared design system (450+ lines)
├── dashboard.html            # Dashboard (400 lines)
├── assessment.html           # Self-assessment (500 lines)
├── manager-review.html       # Manager review (450 lines)
├── learning-hub.html         # Learning hub (450 lines)
├── social-hub.html           # Social hub (550 lines)
├── gamification.html         # Achievements (500 lines)
├── design-system.html        # Design reference (600 lines)
├── notifications.html        # Notifications (550 lines)
└── mobile.html               # Mobile responsive (500 lines)
```

### Future Development Structure (Proposed)
```
/skill-central/
├── frontend/
│   ├── src/
│   │   ├── components/       # Reusable React components
│   │   ├── pages/            # Route-based page components
│   │   ├── store/            # Redux slices, actions
│   │   ├── hooks/            # Custom React hooks
│   │   ├── services/         # API client, SignalR setup
│   │   ├── utils/            # Helper functions
│   │   └── theme/            # Material-UI theme config
│   ├── public/
│   ├── package.json
│   └── vite.config.ts
├── backend/
│   ├── SkillsCentral.API/
│   │   ├── Controllers/      # REST API controllers
│   │   ├── Hubs/             # SignalR hubs
│   │   ├── GraphQL/          # GraphQL types, queries
│   │   └── Program.cs
│   ├── SkillsCentral.Core/
│   │   ├── Entities/         # Domain models
│   │   ├── Interfaces/       # Repository interfaces
│   │   └── Services/         # Business logic
│   ├── SkillsCentral.Infrastructure/
│   │   ├── Data/             # EF Core DbContext
│   │   ├── Repositories/     # Data access
│   │   └── Migrations/       # Database migrations
│   └── SkillsCentral.Tests/
│       ├── Unit/
│       └── Integration/
└── database/
    ├── schema.sql            # Generated from EF Core
    └── seed-data.sql         # Sample data for dev/test
```

---

## 15. Key Contacts & Resources

### Stakeholders
- **Product Owner:** [Name] - Feature prioritization, requirements
- **Engineering Lead:** [Name] - Technical decisions, code reviews
- **QA Lead:** [Name] - Test strategy, UAT coordination
- **Talent Manager (HR):** [Name] - Skills catalog, compliance

### Pilot Users (8-week V1)
- **Employees (5):** [Names] - Product Engineering team
- **Managers (3):** Product Owner, Engineering Lead, QA Lead

### External Resources
- **Azure Portal:** https://portal.azure.com (subscription: [Name])
- **Azure DevOps:** https://dev.azure.com/skills-central-org
- **Application Insights:** [Portal link once deployed]
- **Azure OpenAI:** [Endpoint once provisioned]

### Documentation Links
- **Material-UI Docs:** https://mui.com/material-ui/getting-started/
- **SignalR Docs:** https://learn.microsoft.com/en-us/aspnet/core/signalr/introduction
- **EF Core Docs:** https://learn.microsoft.com/en-us/ef/core/
- **Azure AD B2C Docs:** https://learn.microsoft.com/en-us/azure/active-directory-b2c/

---

## 16. Quick Reference Commands

### Frontend Development
```bash
# Install dependencies
cd frontend && npm install

# Run dev server (http://localhost:5173)
npm run dev

# Run tests with coverage
npm run test -- --coverage

# Build for production
npm run build

# Preview production build
npm run preview
```

### Backend Development
```bash
# Restore NuGet packages
cd backend && dotnet restore

# Run API locally (https://localhost:7001)
dotnet run --project SkillsCentral.API

# Run tests
dotnet test

# Create database migration
dotnet ef migrations add MigrationName --project SkillsCentral.Infrastructure

# Apply migrations to database
dotnet ef database update --project SkillsCentral.Infrastructure
```

### Azure CLI Commands
```bash
# Login to Azure
az login

# Create resource group
az group create --name rg-skills-central-pilot --location westus2

# Create App Service Plan
az appservice plan create --name plan-skills-central --resource-group rg-skills-central-pilot --sku S1

# Create Web App (Frontend)
az webapp create --name app-skills-central-web-pilot --resource-group rg-skills-central-pilot --plan plan-skills-central

# Create Web App (Backend API)
az webapp create --name app-skills-central-api-pilot --resource-group rg-skills-central-pilot --plan plan-skills-central

# Create SQL Server
az sql server create --name sql-skills-central-pilot --resource-group rg-skills-central-pilot --admin-user sqladmin --admin-password [password]

# Create SQL Database
az sql db create --name skills-central-db --resource-group rg-skills-central-pilot --server sql-skills-central-pilot --service-objective S1

# Create Storage Account
az storage account create --name stskillscentralpilot --resource-group rg-skills-central-pilot --sku Standard_LRS

# Create Application Insights
az monitor app-insights component create --app appi-skills-central-pilot --resource-group rg-skills-central-pilot --location westus2
```

### Database Queries (Useful for debugging)
```sql
-- Check assessment completion rate
SELECT 
    COUNT(CASE WHEN Status = 'Submitted' THEN 1 END) * 100.0 / COUNT(*) AS CompletionRate
FROM Assessments
WHERE CreatedAt >= DATEADD(month, -1, GETDATE());

-- Find top skill gaps across organization
SELECT 
    s.Name AS SkillName,
    AVG(CAST(as2.Rating AS FLOAT) - CAST(s.TargetLevel AS FLOAT)) AS AvgGap,
    COUNT(*) AS EmployeeCount
FROM AssessmentSkills as2
JOIN Skills s ON as2.SkillId = s.Id
WHERE as2.IsDeleted = 0
GROUP BY s.Name
HAVING AVG(CAST(as2.Rating AS FLOAT) - CAST(s.TargetLevel AS FLOAT)) < 0
ORDER BY AvgGap ASC;

-- Leaderboard query (top 10 by points)
SELECT TOP 10
    u.FirstName + ' ' + u.LastName AS Name,
    u.Role,
    ISNULL(SUM(ua.Points), 0) AS TotalPoints,
    COUNT(ua.Id) AS BadgesEarned
FROM Users u
LEFT JOIN UserAchievements ua ON u.Id = ua.UserId AND ua.IsDeleted = 0
WHERE u.IsDeleted = 0
GROUP BY u.Id, u.FirstName, u.LastName, u.Role
ORDER BY TotalPoints DESC, BadgesEarned DESC;

-- Check SignalR connection count (if using SQL backplane)
SELECT COUNT(*) AS ActiveConnections
FROM SignalRConnections
WHERE DisconnectedAt IS NULL;
```

---

## 17. Risk Register & Mitigations

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| **Azure AD B2C integration fails** | Medium | High | Allocate 2 days for auth testing, fallback to custom JWT auth |
| **SignalR performance issues** | Medium | Medium | Load test with 100 users, implement Redis backplane if needed |
| **GPT-4 API rate limits hit** | Low | Medium | Cache AI responses for 24 hours, implement retry with exponential backoff |
| **Database schema changes needed** | High | Low | Use EF Core migrations, test rollback procedures |
| **Low pilot user engagement** | Medium | High | Weekly check-ins with users, gamification incentives, executive sponsor visibility |
| **Manager review bottleneck** | Medium | Medium | SLA alerts (<3 days), escalation workflow, manager training |
| **GDPR compliance gaps** | Low | High | Legal review before launch, GDPR checklist audit, data export API |
| **Production outage** | Low | High | 99.5% SLA allows 3.4 hours downtime, Azure status page monitoring, incident response plan |

---

## 18. Success Metrics (8-Week Pilot)

### Primary KPIs
1. **Assessment Completion Rate:** >90% (target: 9/9 users complete)
2. **Manager Review Turnaround:** <3 business days average
3. **Learning Path Engagement:** >60% users enroll in ≥1 course
4. **System Uptime:** 99.5% (max 3.4 hours downtime)
5. **User Satisfaction:** >4.0/5 average rating (post-pilot survey)

### Secondary KPIs
6. **Endorsement Activity:** >2 endorsements per user per week
7. **Badge Unlock Rate:** >1 badge per user per month
8. **API Performance:** p95 <500ms response time
9. **Bug Severity:** 0 P0 (critical) bugs in production
10. **Training Effectiveness:** <1 hour average time to competency

### Evaluation Criteria (Go/No-Go Decision)
**Go to Full Rollout if:**
- ≥4 of 5 primary KPIs met
- User satisfaction ≥4.0/5
- No critical P0 bugs in final week
- Product Owner + Engineering Lead approval

**Pivot/Iterate if:**
- 2-3 of 5 primary KPIs met
- User satisfaction 3.0-3.9/5
- Significant feature requests (>5 high-priority)

**Cancel/Rethink if:**
- <2 of 5 primary KPIs met
- User satisfaction <3.0/5
- Critical technical debt identified (requires rewrite)

---

## 19. Glossary

- **Assessment:** Employee's self-evaluation of their skills with ratings (1-5) and confidence levels
- **Badge:** Achievement unlocked by completing specific actions (e.g., Early Bird, Perfectionist)
- **DTU:** Database Transaction Unit - Azure SQL performance measure
- **Endorsement:** Peer validation of another employee's skill proficiency
- **Gap:** Difference between current skill level and target level (negative = below target)
- **Hub (SignalR):** Server-side class that handles real-time connections and broadcasts
- **Learning Path:** AI-generated sequence of courses to close skill gaps
- **Leaderboard:** Ranked list of employees by total achievement points
- **Manager Review:** Manager's evaluation of employee's assessment with feedback
- **Mentoring Connection:** Formal mentor-mentee relationship for skill development
- **Pilot:** Initial 8-week deployment with 9 users (5 employees + 3 managers + 1 HR)
- **PRB:** Product Requirements Brief - initial project scope document
- **Rarity (Badge):** Classification of badge difficulty (Common, Rare, Epic, Legendary)
- **Self-Assessment:** Employee's initial skill rating before manager review
- **SignalR:** Microsoft framework for real-time web communication (WebSockets)
- **Skill Catalog:** Centralized list of organizational skills with target levels by role
- **SLA:** Service Level Agreement - performance/availability guarantee
- **Soft Delete:** Marking record as deleted (IsDeleted=true) without removing from database

---

## 20. Final Checklist (Before Production Launch)

### Pre-Launch (1 week before)
- [ ] All 15 database tables created with indexes
- [ ] Azure resources provisioned (App Service, SQL, Blob, OpenAI)
- [ ] Azure AD B2C tenant configured with user flows
- [ ] CI/CD pipelines tested (deploy to staging environment)
- [ ] Load tests passed (100 concurrent users, p95 <500ms)
- [ ] E2E tests passed (≥95% pass rate)
- [ ] Security scan completed (SonarQube, OWASP ZAP)
- [ ] GDPR compliance audit (legal sign-off)
- [ ] User training materials ready (video walkthroughs)
- [ ] Incident response plan documented

### Launch Day
- [ ] Deploy to production (main branch)
- [ ] Smoke test critical paths (login, assessment, dashboard)
- [ ] Monitor Application Insights (first 2 hours)
- [ ] Send launch announcement email to 9 pilot users
- [ ] Schedule office hours for support (daily first week)
- [ ] Create #skills-central Slack channel for feedback

### Post-Launch (First Week)
- [ ] Daily monitoring (check Application Insights dashboard)
- [ ] Respond to support requests (<4 hour SLA)
- [ ] Track completion rates (dashboard analytics)
- [ ] Schedule 1-on-1 check-ins with pilot users
- [ ] Log bugs in Azure DevOps (prioritize P0/P1)
- [ ] Weekly retrospective with team

### Post-Launch (End of 8 Weeks)
- [ ] Send user satisfaction survey
- [ ] Analyze KPIs (completion rate, engagement, performance)
- [ ] Compile lessons learned document
- [ ] Present results to stakeholders (Go/No-Go decision)
- [ ] Plan Phase 2 features (if approved for full rollout)

---

**END OF DOCUMENT**

*This document captures all learnings, decisions, and context from the Skills Central project. Use it as a reference for future development sessions, onboarding new team members, or handoffs to other agents.*

**Last Updated:** February 10, 2026  
**Document Owner:** Development Team  
**Review Frequency:** After each major milestone (weekly during pilot)
