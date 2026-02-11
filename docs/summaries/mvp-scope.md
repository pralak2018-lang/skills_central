# Skills Central - MVP Scope (Revised)

**Document Purpose:** Revised product scope focusing on 8 core features for MVP launch.  
**Last Updated:** February 11, 2026  
**Project Status:** MVP Scope Definition ✅

---

## 1. Project Overview

### What is Skills Central? (MVP)
An enterprise skills management platform focused on core workflows:
- **Employees** to self-assess skills and track progress
- **Managers** to review team assessments and identify gaps
- **Organization** to gain visibility into workforce capabilities
- **All Users** to quickly access skills dashboard and insights

### MVP Feature Set (8 Core Features)
1. **Self-Assessment & Skill Management** - Rating skills, tracking gaps
2. **Manager Review & Feedback** - Review assessments, provide ratings
3. **Dashboard & Analytics** - Employee and manager dashboards
4. **Mobile Experience** - Responsive design, core functionality on mobile
5. **Notifications System** - Alert users to key events
6. **Role-Based Access & Security** - Employee/Manager/HR/Admin roles
7. **Organization Visibility** - Skills catalog, gap reporting
8. **Real-Time Collaboration** - Live presence, comments (SignalR)

### Excluded (Phase 2+)
- AI-Powered Learning Paths (Feature #3)
- Learning Hub & Course Tracking (Feature #4)
- Social & Peer Recognition (Feature #5)
- Gamification & Achievements (Feature #6)

### Target Users (MVP Pilot)
- **5 employees** from Product Engineering team
- **3 managers** (Product Owner, Engineering Lead, QA Lead)
- **1 HR representative** (Talent Manager)
- **Total: 9 users**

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
- **API:** RESTful (REST only, GraphQL deferred)
- **Real-time:** SignalR hubs
- **Auth:** Azure AD B2C (OAuth 2.0 + OIDC)
- **ORM:** Entity Framework Core 8.0

### Database (MVP Schema: 11 Tables)
- **Primary:** Azure SQL Database
- **Schema:** 11 tables (Users, Teams, Roles, Skills, RoleSkills, UserRoles, Assessments, AssessmentSkills, ManagerReviews, ManagerReviewSkills, Notifications, AuditLogs, ActivityFeed)
- **Indexes:** 7 composite indexes for performance
- **Relationships:** Many-to-many (Roles-Skills, Users-Roles), Self-referencing (Manager hierarchy), Soft deletes, audit trails

### Cloud Infrastructure
- **Platform:** Azure (PaaS-first)
- **Compute:** Azure App Service (Web Apps)
- **Database:** Azure SQL Database (Standard S1 tier)
- **Storage:** Azure Blob Storage (future: certificates)
- **Monitoring:** Application Insights

### DevOps
- **CI/CD:** Azure DevOps Pipelines
- **Repo:** Azure Repos (Git)
- **Testing:** xUnit, Jest, Playwright
- **Code Quality:** SonarQube

---

## 3. Database Schema (MVP - 8 Tables)

### Core Tables

**1. Users (Team Members)**
- UserId (PK)
- FirstName, LastName
- Email
- Role (Employee, Manager, HR, Admin)
- TeamId (FK to Teams table)
- DirectManagerId (FK to Users, manager with access to assessments)
- CoManagerId (FK to Users, co-manager with access to assessments)
- Preferences (NotificationSettings, DarkMode)
- CreatedAt, ModifiedAt (audit trail)
- IsDeleted (soft delete)

**1.5. Teams**
- TeamId (PK)
- Name (e.g., "Product Engineering", "DevOps", "QA")
- Description
- CreatedAt, ModifiedAt
- IsDeleted

**2. Roles**
- RoleId (PK)
- Name (e.g., "Engineer", "Senior Engineer", "Architect")
- Description
- CreatedAt, ModifiedAt
- IsDeleted

**2.5. RoleSkills (Many-to-Many: Roles to Skills)**
- RoleSkillId (PK)
- RoleId (FK)
- SkillId (FK)
- TargetLevel (1-10, configurable)
- IsRequired (boolean - is this skill required for this role)
- CreatedAt, ModifiedAt

**3. UserRoles (Many-to-Many: Users to Roles)**
- UserRoleId (PK)
- UserId (FK)
- RoleId (FK)
- AssignedAt
- CreatedAt, ModifiedAt
- IsDeleted

**4. Skills**
- SkillId (PK)
- Name
- Description
- Category (Frontend, Backend, DevOps, etc.)
- IsActive
- RatingScaleMax (default: 5, configurable up to 10)
- CreatedAt, ModifiedAt
- IsDeleted

**5. Assessments**
- AssessmentId (PK)
- UserId (FK)
- RoleId (FK to Roles, indicates which role this assessment is for)
- Status (Draft, Submitted, ManagerReviewPending, ManagerReviewCompleted)
- DueDate
- SubmittedAt
- CreatedAt, ModifiedAt
- IsDeleted

**6. AssessmentSkills**
- AssessmentSkillId (PK)
- AssessmentId (FK)
- SkillId (FK)
- SelfRating (1 to RatingScaleMax, where RatingScaleMax is configurable per skill)
- Confidence (1-5)
- Comments (text)
- CreatedAt, ModifiedAt

**7. ManagerReviews**
- ReviewId (PK)
- AssessmentId (FK)
- ManagerId (FK to Users, direct manager or co-manager conducting the review)
- Status (Draft, Submitted)
- SubmittedAt
- CreatedAt, ModifiedAt
- IsDeleted
- Note: Reviews are per-assessment (not per-skill). Manager reviews all skills in the assessment in one workflow.

**8. ManagerReviewSkills (Manager's ratings per skill within an assessment review)**
- ManagerReviewSkillId (PK)
- ReviewId (FK)
- SkillId (FK)
- ManagerRating (1 to RatingScaleMax, same scale as employee)
- ManagerComments (text)
- CreatedAt, ModifiedAt

**9. Notifications**
- NotificationId (PK)
- UserId (FK)
- Type (AssessmentSubmitted, ReviewRequested, ReviewCompleted)
- Title, Message
- RelatedEntityId (AssessmentId, ReviewId)
- IsRead
- CreatedAt

**10. AuditLogs**
- AuditLogId (PK)
- UserId (FK)
- Action (Create, Update, Delete, Review)
- EntityType (Assessment, ManagerReview, Skill)
- EntityId
- OldValue, NewValue (JSON)
- CreatedAt

**11. ActivityFeed**
- ActivityId (PK)
- UserId (FK)
- Action (AssessmentSubmitted, ReviewCompleted, CommentAdded)
- AssessmentId or ReviewId (FK)
- Message
- CreatedAt

### Indexes
```sql
CREATE INDEX IX_Assessment_UserId_RoleId_Status ON Assessments(UserId, RoleId, Status);
CREATE INDEX IX_AssessmentSkill_AssessmentId ON AssessmentSkills(AssessmentId);
CREATE INDEX IX_ManagerReviewSkill_ReviewId ON ManagerReviewSkills(ReviewId);
CREATE INDEX IX_Notification_UserId_IsRead ON Notifications(UserId, IsRead);
CREATE INDEX IX_AuditLog_CreatedAt ON AuditLogs(CreatedAt);
CREATE INDEX IX_RoleSkills_RoleId_SkillId ON RoleSkills(RoleId, SkillId);
CREATE INDEX IX_UserRoles_UserId_RoleId ON UserRoles(UserId, RoleId);
```

### Foreign Keys & Constraints
- Users.TeamId → Teams.TeamId
- Users.DirectManagerId → Users.UserId (self-referencing)
- Users.CoManagerId → Users.UserId (self-referencing, optional)
- Assessment.UserId → Users.UserId (cascade delete on user soft-delete)
- Assessment.RoleId → Roles.RoleId
- AssessmentSkill.AssessmentId → Assessment.AssessmentId
- AssessmentSkill.SkillId → Skills.SkillId
- ManagerReview.AssessmentId → Assessment.AssessmentId
- ManagerReview.ManagerId → Users.UserId (must be DirectManager or CoManager)
- ManagerReviewSkill.ReviewId → ManagerReview.ReviewId
- ManagerReviewSkill.SkillId → Skills.SkillId
- Check constraints: SelfRating/ManagerRating between 1 and Skill.RatingScaleMax
- Check constraints: Confidence between 1-5

---

## 4. MVP Features Detailed

### Feature 1: Self-Assessment & Skill Management

**Workflow:**
1. Employee creates assessment and selects a role they want to assess themselves against
2. System fetches all skills mapped to that role via RoleSkills table
3. Employee rates themselves on each skill using the configurable rating scale (1 to RatingScaleMax, max 10)
4. Employee provides confidence level (1-5) and optional comments for each skill
5. Employee submits assessment when complete
6. Direct Manager (and optionally Co-Manager) receives notification to review the assessment

**Screens:**
- Skills catalog (read-only, shows roles and their associated skills with target levels)
- Assessment creation (select role to assess against)
- Assessment form (rate each skill by role, 1 to configurable max, confidence slider 1-5, optional comments)
- Assessment summary (progress bar showing skills completed, total skill count, due date)

**API Endpoints:**
```
GET    /api/roles                                 # Get available roles
GET    /api/roles/{roleId}/skills                # Get skills for a specific role
POST   /api/users/{userId}/assessments            # Create assessment for a role
GET    /api/assessments/{id}                      # Get assessment details with all skills
PUT    /api/assessments/{id}/skills/{skillId}     # Update skill rating (1 to RatingScaleMax)
POST   /api/assessments/{id}/submit               # Submit assessment for manager review
GET    /api/users/{userId}/assessments            # List user assessments
```

**Business Logic:**
- Employee can create one assessment per role (or multiple for different roles)
- Once submitted, assessment becomes read-only for employee
- System calculates gap: SelfRating - RoleSkill.TargetLevel
- Assessment status transitions: Draft → Submitted → ManagerReviewPending → ManagerReviewCompleted
- Audit log tracks all rating changes with old/new values
- Rating scale is per-skill and configurable (default 5, can be set up to 10)

### Feature 2: Manager Review & Feedback

**Workflow:**
1. Direct Manager or Co-Manager receives notification that employee has submitted assessment
2. Manager navigates to pending reviews in their dashboard
3. Manager selects an assessment to review
4. Manager sees side-by-side comparison: Employee's self-rating vs Target level for the role
5. For each skill, manager provides:
   - Manager rating (using same configurable scale, 1 to RatingScaleMax)
   - Optional comments on the skill
6. Manager can save as draft and return later, or submit the review
7. Once submitted, assessment status changes to ManagerReviewCompleted
8. Employee receives notification that their review is complete

**Access Control:**
- Only Direct Manager and Co-Manager can access and review an employee's assessments
- Managers can see assessments for their direct reports only

**Screens:**
- Manager dashboard (pending reviews count, team stats)
- Team overview (list of reports with assessment status and due dates)
- Review form (side-by-side comparison: employee self-rating vs target level)
- Review panel (manager rating buttons 1-RatingScaleMax, comments textarea, submit/save draft)

**API Endpoints:**
```
GET    /api/managers/{managerId}/reviews/pending           # Pending reviews for manager
GET    /api/teams/{managerId}                              # Manager's direct reports
GET    /api/assessments/{assessmentId}/review              # Review details with employee ratings
POST   /api/reviews/{reviewId}/skills/{skillId}/rating     # Add/update manager rating
POST   /api/reviews/{reviewId}/submit                      # Submit complete review
GET    /api/reviews/{reviewId}                             # Get review (manager view)
PUT    /api/reviews/{reviewId}/skills/{skillId}/comments   # Add manager comments per skill
```

**Business Logic:**
- Manager sees all skills from the assessment organized by role
- Manager ratings use same configurable scale as employee self-ratings
- Manager can override employee rating with own assessment
- Track manager rating time and SLA (target: <3 business days from submission)
- Once review submitted, assessment becomes read-only for both manager and employee
- Audit log tracks manager ratings and comments with timestamps

### Feature 3: Dashboard & Analytics

**Employee Dashboard:**
- Assessment progress (X/20 skills, % complete)
- Top 3 skill gaps (with visual indicators)
- Recent manager feedback (if review completed)
- Assessment due date countdown
- Quick action buttons (Continue Assessment, View Feedback)

**Manager Dashboard:**
- Team overview (12 reports, 9 completed/75%, 3 pending/25%)
- Top team gaps (skill name, avg gap, employee count)
- Pending reviews (list of employees needing review)
- Review SLA tracking (time since submission)
- Quick actions (View Team, Start Review)

**HR Dashboard:**
- Organization-wide skill gaps (heatmap view: skills × roles)
- Assessment completion rate (%)
- Skills missing across organization
- Training program recommendations (skills with avg gap < -1)
- Export data (CSV of all assessments)

**API Endpoints:**
```
GET    /api/users/{userId}/dashboard       # Employee dashboard data
GET    /api/managers/{managerId}/dashboard # Manager dashboard data
GET    /api/hr/dashboard                   # HR dashboard data
GET    /api/skills/gaps/organization       # Org-wide skill gaps
GET    /api/skills/gaps/team/{managerId}   # Team skill gaps
GET    /api/assessments/analytics          # Overall analytics
```

### Feature 4: Mobile Experience

**Mobile Navigation:**
- Bottom navigation with 5 tabs (Home, Assess, Reviews, Analytics, Settings)
- Hamburger menu (future: more options)
- Floating Action Button (Quick Actions)
- Notification badge (unread count)

**Mobile Screens:**
- **Home:** Assessment progress card, top skill gaps, recent activity
- **Assess:** Assessment form (optimized for touch, large buttons)
- **Reviews:** Manager can review on mobile (smaller side-by-side view)
- **Analytics:** Simplified dashboard (key metrics only)
- **Settings:** Profile, notification preferences, logout

**Responsive Design:**
- Touch targets: 48px minimum (iOS 44pt, Android 48dp)
- 1-column layout for mobile (<768px)
- 2-column layout for tablet (768px-1024px)
- 3+ column layout for desktop (>1024px)

### Feature 5: Notifications System

**Notification Types (3 for MVP):**
1. **AssessmentSubmitted** - "Your assessment is ready for review"
2. **ReviewRequested** - "A manager needs to review team assessments"
3. **ReviewCompleted** - "Your assessment feedback is ready"

**Notification Panel:**
- List of notifications (unread at top)
- Mark as read (removes notification highlight)
- Click to navigate to related entity
- Clear all option

**Email Notifications:**
- Async: sent via background job (not real-time)
- Configurable per user (opt-in/out)
- Daily digest option (batched)

**API Endpoints:**
```
GET    /api/notifications                  # Get user notifications
PUT    /api/notifications/{id}/read        # Mark as read
DELETE /api/notifications/{id}             # Dismiss notification
PUT    /api/users/{userId}/preferences     # Update notification settings
```

### Feature 6: Role-Based Access & Security

**Roles & Permissions:**

| Action | Employee | Manager | HR | Admin |
|--------|----------|---------|-----|-------|
| View own assessment | ✅ | ✅ | ✅ | ✅ |
| Edit own assessment | ✅ | ❌ | ❌ | ✅ |
| Submit assessment | ✅ | ❌ | ❌ | ✅ |
| View team assessments | ❌ | ✅ | ✅ | ✅ |
| Review team assessments | ❌ | ✅ | ❌ | ✅ |
| Export all data | ❌ | ❌ | ✅ | ✅ |
| Manage skills catalog | ❌ | ❌ | ✅ | ✅ |
| Manage users | ❌ | ❌ | ❌ | ✅ |

**Authentication:**
- Azure AD B2C (OAuth 2.0 + OIDC)
- SSO via corporate credentials
- JWT token stored in httpOnly cookie
- Token refresh every 1 hour

**Authorization:**
- Role check on every API endpoint
- Claim-based authorization (userId, role)
- API enforces: manager can only see team members' data

**Data Protection:**
- Encryption at rest (Azure SQL TDE)
- Encryption in transit (TLS 1.2+)
- Audit log all CRUD operations
- Soft deletes (never hard delete)

### Feature 7: Organization Visibility

**Skills Catalog:**
- Centralized list of skills (read-only for most users)
- Target levels by role (e.g., "Senior Engineer: Level 5")
- Skill categories (Frontend, Backend, DevOps, etc.)
- Active/Inactive flag (HR controls)

**Skill Gap Reporting:**
- Org-wide gaps (heatmap: skills × roles)
- Team gaps (manager view: skills ranked by avg gap)
- Individual gaps (employee view: skills below target)
- Gap severity (color-coded: -2, -1, 0, +1, +2)

**HR Analytics:**
- Assessment completion rate (% of team completed)
- Skills distribution (how many employees at each level)
- Training program priorities (skills with highest negative gaps)
- Compliance tracking (GDPR: who accessed what, when)

**API Endpoints:**
```
GET    /api/skills                         # Get skills catalog
GET    /api/skills/{id}                    # Get skill details
GET    /api/skills/gaps/organization       # Org skill gaps
GET    /api/skills/gaps/team/{managerId}   # Team skill gaps
POST   /api/skills (HR only)                # Create skill
PUT    /api/skills/{id} (HR only)           # Update skill
GET    /api/hr/export                      # Export assessments (CSV)
```

### Feature 8: Real-Time Collaboration

**Real-Time Features:**
- **Live Presence:** Green dot shows when manager is reviewing assessment
- **Typing Indicator:** "Alice is adding comments..." (5s delay before showing)
- **Comment Notifications:** New comments appear without refresh
- **Status Updates:** Assessment status changes (Draft → Submitted → Reviewed)

**SignalR Hubs (2 for MVP):**

**1. AssessmentHub**
```csharp
// Server-side methods
public async Task JoinAssessment(string assessmentId, string userId)
public async Task LeaveAssessment(string assessmentId)
public async Task SendComment(string assessmentId, string skillId, string comment)
public async Task NotifyTyping(string assessmentId, string skillId)
public async Task UpdateSkillRating(string assessmentId, string skillId, int rating)

// Client-side events
ReceiveUserJoined(userId, userName, role)
ReceiveUserLeft(userId)
ReceiveComment(comment)
ReceiveTypingIndicator(userId, userName)
ReceiveRatingUpdate(skillId, rating)
```

**2. NotificationHub**
```csharp
// Server-side methods
public async Task SubscribeToNotifications(string userId)

// Client-side events
ReceiveNotification(notification)
ReceiveAssessmentStatusUpdate(assessmentId, status)
```

**Implementation Notes:**
- SignalR uses sticky sessions (sticky routing on app service)
- Reconnect automatically on disconnect
- Send presence ping every 30 seconds (keep connection alive)
- Max 100 concurrent users for MVP

**API Endpoints (None - all via SignalR)**

---

## 5. MVP Architecture

### System Components

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend (React)                      │
├─────────────────────────────────────────────────────────────┤
│  Dashboard  │  Assessment  │  Manager Review  │  Mobile       │
│  (Employee) │   (Employee) │  (Manager)       │  (All)        │
└──────────────────────────┬──────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
   REST API        SignalR Real-Time      Auth (Azure AD B2C)
        │                  │                  │
┌───────▼──────────────────▼──────────────────▼───────────────┐
│                 Backend (ASP.NET Core 8.0)                    │
├─────────────────────────────────────────────────────────────┤
│  Controllers  │  Hubs  │  Services  │  Repositories  │  Auth  │
└──────────────────────────┬──────────────────────────────────┘
                           │
                ┌──────────┴──────────┐
                │                     │
        ┌───────▼──────────┐  ┌──────▼──────────┐
        │ Azure SQL DB     │  │ Application     │
        │ (8 tables)       │  │ Insights        │
        │ - Assessments    │  │ (Monitoring)    │
        │ - Users          │  │                 │
        │ - Skills         │  │                 │
        └──────────────────┘  └─────────────────┘
```

### Data Flow

**Assessment Submission:**
```
Employee → Assessment Form → PUT /api/assessments/{id}/skills/{skillId}
         → Calculate Gap → Save to DB → Notification Hub → Manager Notified
         → Activity Feed Updated → Manager Dashboard Refreshed
```

**Manager Review:**
```
Manager → Manager Dashboard → Click Review → Assessment Details
        → Side-by-Side View → POST /api/reviews/{reviewId}/skills/{skillId}
        → SignalR.AssessmentHub → Employee Sees Live Update
        → Submit Review → POST /api/reviews/{reviewId}/submit
        → Notification → Employee Receives Feedback Ready Notification
```

---

## 6. MVP API Specification

### Authentication
```
POST /api/auth/login
  Input: { email, password }
  Output: { accessToken, refreshToken, user: { id, role, name } }
  
POST /api/auth/logout
  Input: { }
  Output: { success: true }
```

### Skills & Roles
```
GET /api/roles
  Output: { roles: [{ id, name, description }] }

GET /api/roles/{roleId}/skills
  Output: { 
    roleId, roleName,
    skills: [{ 
      skillId, 
      skillName, 
      ratingScaleMax, 
      targetLevel,
      isRequired 
    }]
  }

GET /api/skills
  Output: { skills: [{ id, name, category, ratingScaleMax, description }] }
  
GET /api/skills/{id}
  Output: { id, name, description, ratingScaleMax, category }
```

### Assessments (Employee)
```
POST /api/users/{userId}/assessments
  Input: { roleId }
  Output: { assessmentId, roleId, status: 'Draft', createdAt, skillCount }
  
GET /api/users/{userId}/assessments
  Output: { 
    assessments: [{ 
      id, 
      roleId, 
      roleName,
      status, 
      progress: { completed: 16, total: 20 },
      dueDate 
    }] 
  }
  
GET /api/assessments/{id}
  Output: { 
    id, 
    roleId, 
    roleName,
    status, 
    skills: [{ 
      skillId, 
      skillName,
      ratingScaleMax,
      targetLevel,
      selfRating, 
      confidence, 
      comments,
      gap: -1
    }] 
  }
  
PUT /api/assessments/{id}/skills/{skillId}
  Input: { selfRating: 1-RatingScaleMax, confidence: 1-5, comments: string }
  Output: { success: true, updatedAt }
  
POST /api/assessments/{id}/submit
  Input: { }
  Output: { success: true, status: 'ManagerReviewPending' }
```

### Manager Reviews (Manager)
```
GET /api/managers/{managerId}/reviews/pending
  Output: { 
    reviews: [{
      reviewId,
      assessmentId, 
      employeeName,
      roleId,
      roleName,
      status: 'Pending',
      skillCount,
      submittedAt,
      daysUntilDue
    }]
  }
  
GET /api/assessments/{assessmentId}/review
  Output: {
    reviewId,
    assessmentId,
    employeeName,
    employeeRole,
    roleId,
    skills: [{
      skillId,
      skillName,
      ratingScaleMax,
      selfRating,
      targetLevel,
      gap,
      confidence,
      employeeComments,
      managerRating,
      managerComments
    }]
  }
  
POST /api/reviews/{reviewId}/skills/{skillId}/rating
  Input: { managerRating: 1-RatingScaleMax }
  Output: { success: true, updatedAt }
  
PUT /api/reviews/{reviewId}/skills/{skillId}/comments
  Input: { managerComments: string }
  Output: { success: true, updatedAt }
  
POST /api/reviews/{reviewId}/submit
  Input: { }
  Output: { success: true, status: 'ManagerReviewCompleted', completedAt }
```

### Dashboards
```
GET /api/users/{userId}/dashboard
  Output: {
    assessmentProgress: { completed: 16, total: 20, percent: 80 },
    topGaps: [{ skillName, gap, targetLevel }],
    dueDate,
    recentFeedback
  }
  
GET /api/managers/{managerId}/dashboard
  Output: {
    teamStats: { total: 12, completed: 9, percent: 75 },
    pendingReviews: 3,
    topTeamGaps: [{ skillName, avgGap, employeeCount }],
    slaDays: 2
  }
  
GET /api/hr/dashboard
  Output: {
    orgStats: { employees: 50, completionRate: 75%, avgGap: -0.5 },
    skillGaps: { skill: 'C#', avgGap: -1.2, affectedCount: 6 },
    trainingNeeds: []
  }
```

### Notifications
```
GET /api/notifications
  Output: {
    notifications: [{
      id, type, title, message, isRead, createdAt, relatedEntityId
    }]
  }
  
PUT /api/notifications/{id}/read
  Output: { success: true }
  
DELETE /api/notifications/{id}
  Output: { success: true }
```

### Response Format
```json
{
  "success": true,
  "data": { /* response data */ },
  "meta": {
    "timestamp": "2026-02-11T10:30:00Z",
    "version": "1.0"
  }
}
```

---

## 7. MVP Wireframes (5 Screens)

### 1. Employee Dashboard
- Assessment progress (80% bar, 16/20 skills)
- Top 3 skill gaps (C# -1, Azure -0.8, Kubernetes -1.2)
- Due date countdown (3 days remaining)
- Recent manager feedback (green "On Target" badge)
- "Continue Assessment" button

### 2. Assessment Form
- Skill name, rating buttons (Beginner → Master)
- Confidence slider (1-5 stars, clickable)
- Comments textarea
- Manager target level (read-only, "Advanced")
- Gap indicator (green/yellow/red)
- Auto-save indicator (💾 Saving... → Saved 2 min ago)
- Progress bar (80% complete)

### 3. Manager Dashboard
- Team overview (12 reports, 9 completed/75%, 3 pending)
- Top team gaps (C# -1.2, Azure -0.8)
- Pending reviews list (4 employees)
- Review SLA tracking (days since submission)
- "View Team" button

### 4. Manager Review
- Employee name, role
- Side-by-side comparison (Employee Rating | Target | Manager Rating)
- Rating buttons (1-5)
- Comment textarea
- Navigation (Previous Skill / Next Skill)
- "Save Draft" and "Submit Review" buttons

### 5. Mobile Dashboard
- Welcome card (80% assessment, 3 gaps, #2 rank)
- Quick actions (Continue Assessment, View Feedback)
- Recent activity (Manager reviewed, Assessment submitted)
- Bottom navigation (Home, Assess, Reviews, Analytics, Settings)

---

## 8. Development Roadmap (MVP - 6 Weeks)

### Week 1-2: Foundation
- ✅ Create Azure resources (App Service, SQL, Storage)
- ✅ Initialize React + ASP.NET projects
- ✅ Implement database schema (8 tables)
- ✅ Configure Azure AD B2C
- ✅ Set up CI/CD pipelines

**Deliverable:** Login flow works, empty dashboard loads

### Week 3: Core Features
- ✅ Build assessment form (rate skills, confidence)
- ✅ Implement API endpoints (create, update, submit)
- ✅ Auto-save functionality
- ✅ Skill gap calculation

**Deliverable:** Employees can start and submit assessments

### Week 4: Manager Review
- ✅ Build manager dashboard (pending reviews)
- ✅ Implement review form (side-by-side view)
- ✅ Manager rating submission
- ✅ Send notifications

**Deliverable:** Managers can review and approve assessments

### Week 5: Polish & Real-Time
- ✅ Add SignalR (presence, comments)
- ✅ Implement notifications
- ✅ Mobile responsive design
- ✅ Error handling & validation

**Deliverable:** Real-time features working, mobile optimized

### Week 6: Testing & Launch
- ✅ E2E tests (Playwright)
- ✅ Load tests (50 concurrent users)
- ✅ Fix critical bugs
- ✅ UAT with 9 pilot users

**Deliverable:** Production ready, pilot launch

---

## 9. Success Metrics (MVP)

### Primary KPIs
1. **Assessment Completion Rate:** >90% (target: 9/9 users complete)
2. **Manager Review Turnaround:** <3 business days average
3. **System Uptime:** 99% (max 7.2 hours downtime in 30 days)
4. **User Satisfaction:** >4.0/5 average rating (post-pilot survey)
5. **API Performance:** p95 <500ms response time

### Go/No-Go Decision Criteria
**GO to Phase 2 if:**
- ≥4 of 5 primary KPIs met
- User satisfaction ≥4.0/5
- 0 critical P0 bugs
- Product Owner approval

---

## 10. Cost Estimation (MVP - 6 Week Pilot)

| Resource | Cost | Notes |
|----------|------|-------|
| Azure App Service (2×S1) | $140 | Frontend + Backend, auto-scaling |
| Azure SQL Database (S1) | $30 | 20 DTU, 250GB |
| Azure Blob Storage | $5 | ~10GB estimated |
| Application Insights | $10 | Monitoring, 90-day retention |
| Azure DevOps | $0 | Free for <6 users |
| **Total Monthly** | **~$185** | |
| **6-Week Cost** | **~$265** | Prorated for pilot |

**Excluded (Phase 2):**
- Azure OpenAI Service ($18-100/month)
- Advanced monitoring ($50+/month)
- Extra storage ($100+/month at scale)

---

## 11. Comparison: Full vs MVP Scope

| Feature | Full | MVP | Status |
|---------|------|-----|--------|
| 1. Self-Assessment | ✅ | ✅ | In Scope |
| 2. Manager Review | ✅ | ✅ | In Scope |
| 3. AI Learning Paths | ✅ | ❌ | Phase 2 |
| 4. Learning Hub | ✅ | ❌ | Phase 2 |
| 5. Social & Endorsements | ✅ | ❌ | Phase 2 |
| 6. Gamification | ✅ | ❌ | Phase 2 |
| 7. Real-Time Collab | ✅ | ✅ | In Scope |
| 8. Notifications | ✅ | ✅ | In Scope |
| 9. Mobile | ✅ | ✅ | In Scope |
| 10. Dashboards | ✅ | ✅ | In Scope |
| 11. Role-Based Auth | ✅ | ✅ | In Scope |
| 12. Organization View | ✅ | ✅ | In Scope |
| **GraphQL** | ✅ | ❌ | Phase 2 (use REST only) |
| **AI Services** | ✅ | ❌ | Phase 2 |
| **Social Features** | ✅ | ❌ | Phase 2 |
| **Gamification** | ✅ | ❌ | Phase 2 |
| **Total Development** | 8 weeks | 6 weeks | 2 weeks faster |

---

## 12. MVP Constraints & Trade-offs

### What We're Doing (MVP)
- ✅ Simple, reliable assessment workflow
- ✅ Manager review process
- ✅ Real-time collaboration (SignalR)
- ✅ Mobile-responsive design
- ✅ Notifications for key events
- ✅ Role-based access control
- ✅ Audit logging & compliance

### What We're Deferring (Phase 2)
- ❌ AI learning path recommendations
- ❌ External course integrations
- ❌ Gamification & badges
- ❌ Social endorsements
- ❌ GraphQL API
- ❌ Advanced analytics (heatmaps)
- ❌ Mentoring marketplace

### Rationale
- **Faster MVP:** 6 weeks instead of 8
- **Lower cost:** No Azure OpenAI ($18-100/month)
- **Simpler code:** REST-only, fewer tables (8 vs 15)
- **Reduced scope creep:** Focus on core workflows
- **Easier testing:** Smaller attack surface
- **Faster time to learning:** Get real user feedback sooner

---

## 13. Phase 2 Roadmap (Post-MVP)

**If MVP meets success criteria (≥4/5 KPIs + >4.0 satisfaction):**

### Phase 2A: Social & Engagement (Weeks 7-8)
- Endorsement system
- Activity feed
- Badge/achievement system
- Leaderboard (opt-out)

### Phase 2B: AI & Learning (Weeks 9-10)
- Azure OpenAI integration
- Learning path generation
- Course recommendations
- External API integrations (LinkedIn, Pluralsight)

### Phase 2C: Advanced Features (Weeks 11+)
- GraphQL API
- Mentoring marketplace
- Advanced analytics (heatmaps)
- Custom reporting

---

## 14. Critical File Locations

### Architecture Documents
```
/skill-central/
├── agents.md (THIS FILE - MVP scope)
├── 01_System_Architecture_Enhanced.md (reference only)
├── 02_Database_Schema_Enhanced.md (MVP: use 8-table schema)
├── 03_API_Specification_Enhanced.md (MVP: REST only)
├── 04_UI_UX_Wireframes_Enhanced.md (MVP: 5 screens)
```

### Future Development Structure
```
/skill-central/
├── frontend/
│   ├── src/pages/
│   │   ├── Dashboard.tsx (Employee)
│   │   ├── Assessment.tsx (Employee)
│   │   ├── ManagerDashboard.tsx (Manager)
│   │   ├── Review.tsx (Manager)
│   │   └── Mobile.tsx (All)
│   ├── src/components/
│   │   ├── SkillRating.tsx
│   │   ├── ConfidenceSlider.tsx
│   │   ├── GapIndicator.tsx
│   │   └── SignalRPresence.tsx
│   └── src/services/signalr.ts
├── backend/
│   ├── SkillsCentral.API/Controllers/
│   │   ├── AssessmentsController.cs
│   │   ├── ReviewsController.cs
│   │   ├── DashboardController.cs
│   │   └── NotificationsController.cs
│   ├── SkillsCentral.API/Hubs/
│   │   ├── AssessmentHub.cs
│   │   └── NotificationHub.cs
│   └── SkillsCentral.Infrastructure/Data/SkillsCentralDbContext.cs
```

---

## 15. Quick Start Commands

### Frontend
```bash
cd frontend
npm install
npm run dev              # http://localhost:5173
npm run test -- --coverage
npm run build
```

### Backend
```bash
cd backend
dotnet restore
dotnet run --project SkillsCentral.API  # https://localhost:7001
dotnet test
dotnet ef migrations add MVP_InitialSchema
dotnet ef database update
```

### Azure Deployment
```bash
az login
az group create --name rg-skills-central-mvp --location westus2
az appservice plan create --name plan-skills-central-mvp --sku S1 --resource-group rg-skills-central-mvp
az webapp create --name app-skills-central-mvp --plan plan-skills-central-mvp --resource-group rg-skills-central-mvp
```

---

## 16. Key Design Changes (Entity Relationships & Assessment Flow)

### Overview
This section documents significant changes to the MVP scope to support more granular role-based skill assessments and flexible rating scales.

### 1. Configurable Rating Scale (Maximum 10)

**Change:** Rating scale is now configurable per skill, with a maximum value of 10 (default: 5)

**Implementation:**
- Added `RatingScaleMax` field to Skills table (default: 5, configurable up to 10)
- AssessmentSkills.SelfRating now validates against Skill.RatingScaleMax (not fixed 1-5)
- ManagerReviewSkills.ManagerRating also uses Skill.RatingScaleMax
- Frontend forms will dynamically generate rating buttons based on RatingScaleMax

**Benefits:**
- Allows organizations to use finer-grained rating scales (e.g., 1-10 for detailed assessment)
- Can be configured per-skill (some skills use 5-point, others use 10-point scale)
- Backward compatible (skills default to 5-point scale if not specified)

### 2. Enhanced Entity Relationships

**Previous Model:**
- Users → Assessments → Skills (flat structure)
- Target levels hardcoded in Skills table as JSON

**New Model:**
```
Teams (organization teams)
  ├── Users (team members)
  │   ├── DirectManagerId (FK to Users - who reviews assessments)
  │   ├── CoManagerId (FK to Users - optional co-reviewer)
  │   └── UserRoles (M2M junction to Roles)
  │
Skills (skill catalog)
  └── RoleSkills (M2M junction to Roles with target levels)
      └── Roles (job roles/positions)
          └── UserRoles (M2M junction back to Users)
```

**New Tables:**
- **Teams:** Organization teams (Product Engineering, DevOps, QA, etc.)
- **Roles:** Job roles/positions (Engineer, Senior Engineer, Architect, etc.)
- **RoleSkills:** Many-to-many relationship between Roles and Skills with target levels per role
- **UserRoles:** Many-to-many relationship between Users and Roles (employee can have multiple roles)
- **ManagerReviewSkills:** Split from ManagerReviews to store per-skill manager ratings (new)

**Benefits:**
- Users can hold multiple roles (e.g., Engineer + Tech Lead)
- Skills are mapped to roles (not to users directly)
- Target levels are role-specific (not hardcoded in Skills)
- Cleaner separation of concerns (skills, roles, assessments are independent)
- Supports future role promotions/changes

### 3. Manager Hierarchy & Access Control

**New Attributes on Users Table:**
- `TeamId` - Which team the employee belongs to
- `DirectManagerId` - Primary manager who reviews assessments (FK to Users)
- `CoManagerId` - Optional co-manager who also has access to assessments (FK to Users)

**Access Control Rules:**
- Only DirectManager and CoManager can view an employee's assessments
- Only DirectManager or CoManager can submit reviews
- Prevents unauthorized access across organizational boundaries

**Benefits:**
- Supports matrix organizations (employee → multiple managers)
- Clear permission boundaries
- Audit trail of who reviewed what

### 4. Assessment Workflow (Skill by Role)

**Step 1: Employee Creates Assessment**
- Employee selects a **role** they want to assess themselves for
- System fetches all RoleSkills mapped to that role
- Assessment is created with Assessment.RoleId = selected role

**Step 2: Employee Rates Skills for Role**
- For each skill in the role, employee:
  - Rates themselves (1 to RatingScaleMax)
  - Provides confidence level (1-5)
  - Optional: adds comments
- System calculates gap: SelfRating - RoleSkill.TargetLevel

**Step 3: Employee Submits Assessment**
- Assessment.Status changes to "Submitted"
- DirectManager and CoManager receive notifications

**Step 4: Manager Reviews Assessment**
- Manager views side-by-side:
  - Employee's self-rating
  - Role's target level for skill
  - Gap indicator
  - Employee's confidence and comments
- Manager provides:
  - Manager rating (1 to RatingScaleMax)
  - Optional comments per skill
- Manager can save as draft or submit review

**Step 5: Review Complete**
- Assessment.Status changes to "ManagerReviewCompleted"
- Employee receives notification with feedback
- Both employee and manager can view the assessment (read-only)

**Benefits:**
- Focuses assessment on specific roles (not just general skills)
- Clear target levels for each role
- Manager has context when reviewing
- Supports skill progression tracking across roles

### 5. Database Schema Changes Summary

| Existing Table | Changes |
|---|---|
| **Users** | Added: TeamId, DirectManagerId, CoManagerId |
| **Skills** | Changed: Removed TargetLevelByRole JSON. Added: RatingScaleMax. Moved targets to RoleSkills. |
| **Assessments** | Added: RoleId (required). Changed Status values: Draft, Submitted, ManagerReviewPending, ManagerReviewCompleted |
| **AssessmentSkills** | Changed: SelfRating now 1-RatingScaleMax (not fixed 1-5) |
| **ManagerReviews** | Simplified: Removed SkillId. Now stores review-level metadata. |

| New Tables | Purpose |
|---|---|
| **Teams** | Organizational team structure |
| **Roles** | Job roles and positions |
| **RoleSkills** | M2M mapping of Roles to Skills with target levels |
| **UserRoles** | M2M mapping of Users to Roles |
| **ManagerReviewSkills** | Stores manager's per-skill ratings within a review |

### 6. API Changes

**Endpoints Added:**
- `GET /api/roles` - List available roles
- `GET /api/roles/{roleId}/skills` - Get skills for a role with targets

**Endpoints Modified:**
- `POST /api/users/{userId}/assessments` - Now requires `{ roleId }`
- `PUT /api/assessments/{id}/skills/{skillId}` - SelfRating range now 1-RatingScaleMax
- `GET /api/assessments/{id}` - Response now includes roleId, roleName, ratingScaleMax per skill
- `GET /api/assessments/{assessmentId}/review` - Includes ratingScaleMax for manager reference
- `POST /api/reviews/{reviewId}/skills/{skillId}/rating` - Input ManagerRating range now 1-RatingScaleMax

**Endpoints Removed:**
- `/api/reviews/{reviewId}/skills/{skillId}` (combined endpoint) - Now split into separate rating and comments endpoints

### 7. Frontend UI Changes

**Assessment Form:**
- Now shows: "Assessing for role: [Senior Engineer]"
- Rating buttons generated dynamically (1 to RatingScaleMax)
- Confidence slider remains 1-5
- Target level displayed: "Target for this role: Level 4"
- Gap indicator: "Gap: -1 level" (color-coded)

**Manager Review:**
- Shows: "Employee: [John], Role: [Senior Engineer]"
- Manager rating buttons match employee scale (1-RatingScaleMax)
- Side-by-side: Self-rating vs Target vs Manager rating
- Displays: Confidence, employee comments, space for manager comments

### 8. Backward Compatibility

- All new fields have defaults
- Existing REST API responses are extended (not breaking)
- Skills table: RatingScaleMax defaults to 5 if not specified
- Teams table: Optional during migration (users can be assigned to default team)

### 9. Migration Path

For existing deployments:
1. Create Teams, Roles, RoleSkills tables
2. Create default team and migrate existing users
3. Create roles based on current user roles
4. Populate RoleSkills with targets from existing Skills.TargetLevelByRole JSON
5. Add new columns to Users table (DirectManagerId, CoManagerId, TeamId)
6. Create ManagerReviewSkills table and migrate data from ManagerReviews

---

**END OF MVP SCOPE DOCUMENT**

This document defines the minimum viable product for Skills Central MVP launch. It focuses on the 8 core features needed to deliver value in 6 weeks, with enhanced entity relationships and configurable rating scales for flexible skill assessments.

**Last Updated:** February 11, 2026 (Updated with configurable rating scales and entity relationships)
**Owner:** Product & Engineering Team  
**Review Frequency:** Weekly during development

