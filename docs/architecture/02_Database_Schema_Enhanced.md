# Database Schema (MVP)
## Skills Central - Skills Assessment Platform

**Initiative:** SKILL-CENTRAL-001  
**Version:** 2.0 (MVP)  
**Date:** February 11, 2026  
**Status:** MVP DESIGN - 8-Week Pilot Focused

---

## 1. Schema Overview (MVP)

**Database:** Azure SQL Database  
**Approach:** Core assessment workflow with role-based skill mapping  
**MVP Focus:**
- Self-assessment and manager review workflow
- Role-based skill assessments with configurable rating scales
- Manager hierarchy with clear access boundaries
- Notifications for key events
- Real-time collaboration (presence, comments, typing)
- Audit trails for compliance

**Bounded Context:**
- **Assessment Context:** Core assessment workflow (self + manager reviews)
  - Role-based assessments (employee selects role to assess against)
  - Skill gap calculation (self-rating vs target level from RoleSkills table)
  - Manager review with per-skill ratings

*Phase 2+ Features (Deferred):*
- Learning Context (AI-powered learning paths, course tracking)
- Social Context (endorsements, mentoring, skill marketplace)
- Gamification Context (achievements, badges, leaderboards)
- Analytics Context (aggregated metrics, predictions)

---

## 2. MVP Entity Relationship Diagram

```
┌────────────────────────────────────────────────────────────────────┐
│                   ASSESSMENT CONTEXT (MVP)                         │
│                                                                    │
│  Teams                Users ──▶ DirectManager (self-ref)          │
│   │                    │  ▲          │                             │
│   │                    │  │          └─▶ CoManager (self-ref)      │
│   └────────────────────┘  │                                        │
│                            │                                        │
│                    Roles ──┴──▶ RoleSkills ◀── Skills             │
│                             (M2M with targets)                     │
│                            │                                        │
│                            ▼                                        │
│                       Assessments                                  │
│                            │                                        │
│                            ▼                                        │
│                   AssessmentSkills                                 │
│                  (self-ratings 1-RatingScaleMax)                  │
│                            │                                        │
│                            ▼                                        │
│                      ManagerReviews                                │
│                       (metadata only)                              │
│                            │                                        │
│                            ▼                                        │
│                   ManagerReviewSkills                              │
│                (per-skill ratings 1-RatingScaleMax)              │
│                                                                    │
│                       Notifications                               │
│                                                                    │
│                       AuditLogs                                   │
└────────────────────────────────────────────────────────────────────┘
```

**Key Design Decisions:**
1. **Configurable Rating Scales:** `Skills.RatingScaleMax` (default 5, max 10)
   - Used in: `AssessmentSkills.SelfRating` and `ManagerReviewSkills.ManagerRating`
   - Validation: 1 to RatingScaleMax
   - Frontend generates dynamic rating buttons based on this value

2. **Role-Based Target Levels:** `RoleSkills` junction table replaces hardcoded targets
   - Structure: RoleId → SkillId → TargetLevel (1-10)
   - Assessment workflow: Employee selects Role → System loads RoleSkills → Shows target level
   - Gap calculation: Self Rating - RoleSkill.TargetLevel

3. **Manager Hierarchy:** Clear DirectManager + CoManager access model
   - `Users.DirectManagerId` and `Users.CoManagerId` (both FK to Users)
   - Only these two users can view/review the employee's assessments
   - Permission boundaries: Can't see across org, only direct reports

4. **Separate Review Metadata:** `ManagerReviews` (assessment-level metadata only)
   - Tracks: ReviewId, AssessmentId, ManagerId, Status, SubmittedAt
   - `ManagerReviewSkills` contains per-skill ratings and comments (split from reviews)
   - Rationale: One manager review per assessment, but multiple skill ratings within that review

---

## 3. Core Tables (MVP - 8 Tables)

### 3.1 Teams

```sql
CREATE TABLE Teams (
    TeamId INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(255) NOT NULL UNIQUE,
    Description NVARCHAR(1000) NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    IsDeleted BIT NOT NULL DEFAULT 0,
    
    CONSTRAINT CHK_Teams_NotDeleted CHECK (IsDeleted = 0 OR IsDeleted = 1)
);

CREATE INDEX IX_Teams_Name ON Teams(Name);
CREATE INDEX IX_Teams_IsDeleted ON Teams(IsDeleted) WHERE IsDeleted = 0;
```

### 3.2 Users (MVP)

```sql
CREATE TABLE Users (
    UserId INT IDENTITY(1,1) PRIMARY KEY,
    FirstName NVARCHAR(100) NOT NULL,
    LastName NVARCHAR(100) NOT NULL,
    Email NVARCHAR(255) NOT NULL UNIQUE,
    UserRole NVARCHAR(50) NOT NULL,  -- 'Employee', 'Manager', 'HR', 'Admin'
    TeamId INT NULL,  -- FK to Teams
    DirectManagerId INT NULL,  -- FK to Users (primary manager with review access)
    CoManagerId INT NULL,  -- FK to Users (optional co-manager with review access)
    NotificationSettings NVARCHAR(500) NULL,  -- JSON: email, push, digest preferences
    DarkModeEnabled BIT NOT NULL DEFAULT 0,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    CreatedBy INT NULL,  -- FK to Users (audit trail)
    ModifiedBy INT NULL,  -- FK to Users (audit trail)
    IsDeleted BIT NOT NULL DEFAULT 0,
    
    CONSTRAINT FK_Users_Team FOREIGN KEY (TeamId) REFERENCES Teams(TeamId) ON DELETE SET NULL,
    CONSTRAINT FK_Users_DirectManager FOREIGN KEY (DirectManagerId) REFERENCES Users(UserId) ON DELETE SET NULL,
    CONSTRAINT FK_Users_CoManager FOREIGN KEY (CoManagerId) REFERENCES Users(UserId) ON DELETE SET NULL,
    CONSTRAINT FK_Users_CreatedBy FOREIGN KEY (CreatedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_Users_ModifiedBy FOREIGN KEY (ModifiedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT CHK_Users_Role CHECK (UserRole IN ('Employee', 'Manager', 'HR', 'Admin')),
    CONSTRAINT CHK_Users_NotDeleted CHECK (IsDeleted = 0 OR IsDeleted = 1)
);

CREATE INDEX IX_Users_Email ON Users(Email);
CREATE INDEX IX_Users_TeamId ON Users(TeamId);
CREATE INDEX IX_Users_DirectManagerId ON Users(DirectManagerId);
CREATE INDEX IX_Users_UserRole ON Users(UserRole);
CREATE INDEX IX_Users_IsDeleted ON Users(IsDeleted) WHERE IsDeleted = 0;
```

### 3.3 Roles

```sql
CREATE TABLE Roles (
    RoleId INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(255) NOT NULL UNIQUE,  -- e.g., 'Engineer', 'Senior Engineer', 'Architect'
    Description NVARCHAR(1000) NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    IsDeleted BIT NOT NULL DEFAULT 0,
    
    CONSTRAINT CHK_Roles_NotDeleted CHECK (IsDeleted = 0 OR IsDeleted = 1)
);

CREATE INDEX IX_Roles_Name ON Roles(Name);
CREATE INDEX IX_Roles_IsDeleted ON Roles(IsDeleted) WHERE IsDeleted = 0;
```

### 3.4 Skills

```sql
CREATE TABLE Skills (
    SkillId INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(255) NOT NULL UNIQUE,
    Description NVARCHAR(1000) NULL,
    Category NVARCHAR(100) NOT NULL,  -- e.g., 'Frontend', 'Backend', 'DevOps', 'Leadership'
    RatingScaleMax INT NOT NULL DEFAULT 5,  -- Configurable: 1-10 (default 5)
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    IsDeleted BIT NOT NULL DEFAULT 0,
    
    CONSTRAINT CHK_Skills_RatingScaleMax CHECK (RatingScaleMax BETWEEN 1 AND 10),
    CONSTRAINT CHK_Skills_NotDeleted CHECK (IsDeleted = 0 OR IsDeleted = 1)
);

CREATE INDEX IX_Skills_Name ON Skills(Name);
CREATE INDEX IX_Skills_Category ON Skills(Category);
CREATE INDEX IX_Skills_IsActive ON Skills(IsActive) WHERE IsActive = 1;
CREATE INDEX IX_Skills_IsDeleted ON Skills(IsDeleted) WHERE IsDeleted = 0;
```

### 3.5 RoleSkills (M2M: Roles ↔ Skills with Target Levels)

```sql
CREATE TABLE RoleSkills (
    RoleSkillId INT IDENTITY(1,1) PRIMARY KEY,
    RoleId INT NOT NULL,
    SkillId INT NOT NULL,
    TargetLevel INT NOT NULL,  -- 1-10: Expected proficiency for this role
    IsRequired BIT NOT NULL DEFAULT 1,  -- Is this skill required for the role?
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    
    CONSTRAINT FK_RoleSkills_Role FOREIGN KEY (RoleId) REFERENCES Roles(RoleId) ON DELETE CASCADE,
    CONSTRAINT FK_RoleSkills_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT UQ_RoleSkills UNIQUE (RoleId, SkillId),
    CONSTRAINT CHK_RoleSkills_TargetLevel CHECK (TargetLevel BETWEEN 1 AND 10)
);

CREATE INDEX IX_RoleSkills_RoleId ON RoleSkills(RoleId);
CREATE INDEX IX_RoleSkills_SkillId ON RoleSkills(SkillId);
```

**Purpose:** Maps each role to skills with target proficiency levels. When an employee selects a role for assessment, the system loads all RoleSkills for that role to show target levels.

### 3.6 UserRoles (M2M: Users ↔ Roles)

```sql
CREATE TABLE UserRoles (
    UserRoleId INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,
    RoleId INT NOT NULL,
    AssignedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    IsDeleted BIT NOT NULL DEFAULT 0,
    
    CONSTRAINT FK_UserRoles_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_UserRoles_Role FOREIGN KEY (RoleId) REFERENCES Roles(RoleId) ON DELETE CASCADE,
    CONSTRAINT UQ_UserRoles UNIQUE (UserId, RoleId),
    CONSTRAINT CHK_UserRoles_NotDeleted CHECK (IsDeleted = 0 OR IsDeleted = 1)
);

CREATE INDEX IX_UserRoles_UserId ON UserRoles(UserId);
CREATE INDEX IX_UserRoles_RoleId ON UserRoles(RoleId);
CREATE INDEX IX_UserRoles_IsDeleted ON UserRoles(IsDeleted) WHERE IsDeleted = 0;
```

**Purpose:** Tracks which roles are assigned to each user. Employee can assess against any assigned role.

### 3.7 Assessments

```sql
CREATE TABLE Assessments (
    AssessmentId INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,
    RoleId INT NOT NULL,  -- Which role is this assessment for?
    Status NVARCHAR(50) NOT NULL DEFAULT 'Draft',  -- 'Draft', 'Submitted', 'ManagerReviewPending', 'ManagerReviewCompleted'
    DueDate DATETIME2 NULL,
    SubmittedAt DATETIME2 NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    IsDeleted BIT NOT NULL DEFAULT 0,
    
    CONSTRAINT FK_Assessments_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_Assessments_Role FOREIGN KEY (RoleId) REFERENCES Roles(RoleId) ON DELETE NO ACTION,
    CONSTRAINT CHK_Assessments_Status CHECK (Status IN ('Draft', 'Submitted', 'ManagerReviewPending', 'ManagerReviewCompleted')),
    CONSTRAINT CHK_Assessments_NotDeleted CHECK (IsDeleted = 0 OR IsDeleted = 1)
);

CREATE INDEX IX_Assessments_UserId ON Assessments(UserId);
CREATE INDEX IX_Assessments_RoleId ON Assessments(RoleId);
CREATE INDEX IX_Assessments_Status ON Assessments(Status);
CREATE INDEX IX_Assessments_IsDeleted ON Assessments(IsDeleted) WHERE IsDeleted = 0;
```

**Purpose:** Tracks assessments by user and role. Each assessment is for a specific role (e.g., "John's Senior Engineer Assessment").

### 3.8 AssessmentSkills

```sql
CREATE TABLE AssessmentSkills (
    AssessmentSkillId INT IDENTITY(1,1) PRIMARY KEY,
    AssessmentId INT NOT NULL,
    SkillId INT NOT NULL,
    SelfRating INT NOT NULL,  -- 1 to Skill.RatingScaleMax (validated in check constraint)
    Confidence INT NULL,  -- 1-5: How confident in this rating? Optional.
    Comments NVARCHAR(500) NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    
    CONSTRAINT FK_AssessmentSkills_Assessment FOREIGN KEY (AssessmentId) REFERENCES Assessments(AssessmentId) ON DELETE CASCADE,
    CONSTRAINT FK_AssessmentSkills_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE NO ACTION,
    CONSTRAINT UQ_AssessmentSkills UNIQUE (AssessmentId, SkillId),
    CONSTRAINT CHK_AssessmentSkills_Confidence CHECK (Confidence IS NULL OR Confidence BETWEEN 1 AND 5)
    -- NOTE: SelfRating range check validated in application layer (depends on Skill.RatingScaleMax)
);

CREATE INDEX IX_AssessmentSkills_AssessmentId ON AssessmentSkills(AssessmentId);
CREATE INDEX IX_AssessmentSkills_SkillId ON AssessmentSkills(SkillId);
```

**Purpose:** Individual skill ratings within an assessment. SelfRating is dynamic (1 to Skill.RatingScaleMax).

### 3.9 ManagerReviews

```sql
CREATE TABLE ManagerReviews (
    ReviewId INT IDENTITY(1,1) PRIMARY KEY,
    AssessmentId INT NOT NULL,
    ManagerId INT NOT NULL,  -- FK to Users (DirectManager or CoManager)
    Status NVARCHAR(50) NOT NULL DEFAULT 'Draft',  -- 'Draft', 'Submitted'
    SubmittedAt DATETIME2 NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    IsDeleted BIT NOT NULL DEFAULT 0,
    
    CONSTRAINT FK_ManagerReviews_Assessment FOREIGN KEY (AssessmentId) REFERENCES Assessments(AssessmentId) ON DELETE CASCADE,
    CONSTRAINT FK_ManagerReviews_Manager FOREIGN KEY (ManagerId) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT UQ_ManagerReviews UNIQUE (AssessmentId, ManagerId),  -- One review per manager per assessment
    CONSTRAINT CHK_ManagerReviews_Status CHECK (Status IN ('Draft', 'Submitted')),
    CONSTRAINT CHK_ManagerReviews_NotDeleted CHECK (IsDeleted = 0 OR IsDeleted = 1)
);

CREATE INDEX IX_ManagerReviews_AssessmentId ON ManagerReviews(AssessmentId);
CREATE INDEX IX_ManagerReviews_ManagerId ON ManagerReviews(ManagerId);
CREATE INDEX IX_ManagerReviews_Status ON ManagerReviews(Status);
CREATE INDEX IX_ManagerReviews_IsDeleted ON ManagerReviews(IsDeleted) WHERE IsDeleted = 0;
```

**Purpose:** Metadata for manager reviews. One review per manager per assessment. Skill-specific ratings are in ManagerReviewSkills.

### 3.10 ManagerReviewSkills

```sql
CREATE TABLE ManagerReviewSkills (
    ManagerReviewSkillId INT IDENTITY(1,1) PRIMARY KEY,
    ReviewId INT NOT NULL,
    SkillId INT NOT NULL,
    ManagerRating INT NOT NULL,  -- 1 to Skill.RatingScaleMax (same scale as self-rating)
    ManagerComments NVARCHAR(500) NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    
    CONSTRAINT FK_ManagerReviewSkills_Review FOREIGN KEY (ReviewId) REFERENCES ManagerReviews(ReviewId) ON DELETE CASCADE,
    CONSTRAINT FK_ManagerReviewSkills_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE NO ACTION,
    CONSTRAINT UQ_ManagerReviewSkills UNIQUE (ReviewId, SkillId)
    -- NOTE: ManagerRating range check validated in application layer (depends on Skill.RatingScaleMax)
);

CREATE INDEX IX_ManagerReviewSkills_ReviewId ON ManagerReviewSkills(ReviewId);
CREATE INDEX IX_ManagerReviewSkills_SkillId ON ManagerReviewSkills(SkillId);
```

**Purpose:** Per-skill manager ratings within a review. Allows separate ratings and comments for each skill.

### 3.11 Notifications

```sql
CREATE TABLE Notifications (
    NotificationId INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,
    Type NVARCHAR(50) NOT NULL,  -- 'AssessmentSubmitted', 'ReviewRequested', 'ReviewCompleted'
    Title NVARCHAR(255) NOT NULL,
    Message NVARCHAR(500) NOT NULL,
    RelatedEntityId INT NULL,  -- AssessmentId or ReviewId (polymorphic)
    RelatedEntityType NVARCHAR(50) NULL,  -- 'Assessment' or 'ManagerReview'
    IsRead BIT NOT NULL DEFAULT 0,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    
    CONSTRAINT FK_Notifications_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT CHK_Notifications_Type CHECK (Type IN ('AssessmentSubmitted', 'ReviewRequested', 'ReviewCompleted', 'AssessmentDue', 'ReviewDue'))
);

CREATE INDEX IX_Notifications_UserId ON Notifications(UserId);
CREATE INDEX IX_Notifications_IsRead ON Notifications(IsRead) WHERE IsRead = 0;
CREATE INDEX IX_Notifications_CreatedAt ON Notifications(CreatedAt DESC);
```

**Purpose:** User notifications for key events. Sent via SignalR (real-time) and email.

### 3.12 AuditLogs

```sql
CREATE TABLE AuditLogs (
    AuditLogId INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,
    Action NVARCHAR(50) NOT NULL,  -- 'Create', 'Update', 'Delete', 'Submit', 'Approve'
    EntityType NVARCHAR(50) NOT NULL,  -- 'Assessment', 'ManagerReview', 'Skill'
    EntityId INT NOT NULL,
    OldValue NVARCHAR(2000) NULL,  -- JSON: previous values
    NewValue NVARCHAR(2000) NULL,  -- JSON: new values
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    
    CONSTRAINT FK_AuditLogs_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE NO ACTION
);

CREATE INDEX IX_AuditLogs_EntityType_EntityId ON AuditLogs(EntityType, EntityId);
CREATE INDEX IX_AuditLogs_UserId ON AuditLogs(UserId);
CREATE INDEX IX_AuditLogs_CreatedAt ON AuditLogs(CreatedAt DESC);
```

**Purpose:** Compliance and audit trail for all data changes.

---

## 4. Index Summary

| Index | Table | Columns | Purpose |
|-------|-------|---------|---------|
| IX_Teams_IsDeleted | Teams | IsDeleted | Filter active teams |
| IX_Users_Email | Users | Email | Fast user lookup by email |
| IX_Users_TeamId | Users | TeamId | List users by team |
| IX_Users_DirectManagerId | Users | DirectManagerId | Find manager's direct reports |
| IX_Users_IsDeleted | Users | IsDeleted | Filter active users |
| IX_Roles_IsDeleted | Roles | IsDeleted | Filter active roles |
| IX_Skills_Category | Skills | Category | List skills by category |
| IX_Skills_IsActive | Skills | IsActive | Filter active skills |
| IX_RoleSkills_RoleId | RoleSkills | RoleId | Load target levels for role |
| IX_RoleSkills_SkillId | RoleSkills | SkillId | Find roles requiring skill |
| IX_UserRoles_UserId | UserRoles | UserId | List user's assigned roles |
| IX_UserRoles_RoleId | UserRoles | RoleId | List users in role |
| IX_Assessments_UserId | Assessments | UserId | Load user's assessments |
| IX_Assessments_Status | Assessments | Status | Dashboard queries (pending reviews) |
| IX_Assessments_IsDeleted | Assessments | IsDeleted | Filter active assessments |
| IX_AssessmentSkills_AssessmentId | AssessmentSkills | AssessmentId | Load all skills for assessment |
| IX_ManagerReviews_AssessmentId | ManagerReviews | AssessmentId | Check if assessment has review |
| IX_ManagerReviews_ManagerId | ManagerReviews | ManagerId | Load pending reviews for manager |
| IX_ManagerReviews_Status | ManagerReviews | Status | Dashboard queries |
| IX_ManagerReviewSkills_ReviewId | ManagerReviewSkills | ReviewId | Load all skill ratings for review |
| IX_Notifications_UserId | Notifications | UserId | Load user's notifications |
| IX_Notifications_IsRead | Notifications | IsRead | Unread notification count |
| IX_AuditLogs_EntityType_EntityId | AuditLogs | EntityType, EntityId | Audit trail lookup |

**Total: 7 composite indexes, optimized for MVP queries**

---

## 5. M2M Relationships: How Target Levels Are Determined

### Workflow: Role-Based Assessment

```
1. Employee Starts Assessment
   → Selects Role (e.g., "Senior Engineer")
   → System queries RoleSkills WHERE RoleId = selected_role_id
   → Returns all skills for that role with target levels

2. Assessment Form Shows
   - Skill Name
   - Target Level (from RoleSkills.TargetLevel)
   - Rating Buttons (1 to Skill.RatingScaleMax, e.g., 1-5 or 1-10)
   - Employee selects self-rating

3. Gap Calculation
   - Gap = SelfRating - RoleSkill.TargetLevel
   - Positive = exceeds target ✅
   - Zero = on target ✅
   - Negative = below target ⚠️

4. Manager Review
   - Manager sees role context ("Reviewing John's Senior Engineer Assessment")
   - For each skill: target level, self-rating, gap, comments
   - Manager provides rating (same 1-RatingScaleMax scale)
   - System calculates final gap: ManagerRating - RoleSkill.TargetLevel
```

### Example: Role-Skill-Rating Configuration

**Setup:**
- Role: Senior Engineer
- RoleSkills:
  - C# (TargetLevel 4/5)
  - React (TargetLevel 4/5)
  - Azure (TargetLevel 3/5)
  - Leadership (TargetLevel 3/5)

**Employee Assessment (John):**
- C# Self-Rating: 3/5 (Gap: -1, below target)
- React Self-Rating: 5/5 (Gap: +1, exceeds target)
- Azure Self-Rating: 2/5 (Gap: -1, below target)
- Leadership Self-Rating: 3/5 (Gap: 0, on target)

**Manager Review (Alice):**
- C# Manager-Rating: 4/5 (agrees with gap analysis)
- React Manager-Rating: 4/5 (slightly disagrees, thinks 4 is more accurate)
- Azure Manager-Rating: 2/5 (agrees with John)
- Leadership Manager-Rating: 4/5 (higher than self-rating, sees potential)

---

## 6. Data Type Constraints & Validation

### Configurable Rating Scales

All rating fields validate against Skill.RatingScaleMax:

```sql
-- Application layer validates (pseudo-code):
if (SelfRating < 1 OR SelfRating > skill.RatingScaleMax) {
  throw ValidationException("Rating must be 1 to " + skill.RatingScaleMax);
}
```

**Examples:**
- 5-level skill: Ratings 1-5 only
- 10-level skill: Ratings 1-10
- Mixed skills: Each skill has its own scale

### JSON Columns (Future Extensibility)

- `Users.NotificationSettings`: `{ "email": true, "push": false, "digest": "daily" }`
- `AuditLogs.OldValue` / `NewValue`: `{ "SelfRating": 3, "Confidence": 4 }`

### Soft Deletes

All tables have `IsDeleted` BIT column:
- **Create:** IsDeleted = 0
- **Delete:** IsDeleted = 1 (logical delete, never remove from DB)
- **Query:** Always filter WHERE IsDeleted = 0
- **Restore:** Set IsDeleted = 0 if needed

---

## 7. Migration Path (Existing Deployments)

If migrating from previous schema version:

```sql
-- Step 1: Create new tables
CREATE TABLE Teams ...
CREATE TABLE RoleSkills ...
CREATE TABLE UserRoles ...
CREATE TABLE ManagerReviewSkills ...

-- Step 2: Migrate data
INSERT INTO Teams SELECT ... FROM [old_teams_source]
INSERT INTO RoleSkills SELECT RoleId, SkillId, TargetLevel FROM [old_targets]
INSERT INTO UserRoles SELECT UserId, RoleId, ... FROM [old_user_roles]

-- Step 3: Backfill user manager hierarchy
UPDATE Users SET DirectManagerId = ... FROM [old_manager_mapping]

-- Step 4: Update Assessments table
ALTER TABLE Assessments ADD RoleId INT NULL
UPDATE Assessments SET RoleId = [inferred_from_context] ...

-- Step 5: Rename/deprecated tables
-- Old tables kept for 30-day backup window, then DROP
```

---

## 8. Performance Considerations

### Query Patterns & Optimization

**1. Load Assessment Form (critical path)**
```sql
SELECT s.SkillId, s.Name, s.RatingScaleMax, rs.TargetLevel
FROM Skills s
INNER JOIN RoleSkills rs ON s.SkillId = rs.SkillId
WHERE rs.RoleId = @roleId
ORDER BY s.Category, s.Name;
```
*Index Used:* IX_RoleSkills_RoleId + IX_Skills_Category

**2. Calculate Employee Gaps**
```sql
SELECT 
  s.Name,
  rs.TargetLevel,
  assks.SelfRating,
  (assks.SelfRating - rs.TargetLevel) AS Gap
FROM AssessmentSkills assks
INNER JOIN Skills s ON assks.SkillId = s.SkillId
INNER JOIN Assessments a ON assks.AssessmentId = a.AssessmentId
INNER JOIN RoleSkills rs ON a.RoleId = rs.RoleId AND s.SkillId = rs.SkillId
WHERE a.AssessmentId = @assessmentId;
```
*Index Used:* IX_AssessmentSkills_AssessmentId

**3. Manager Dashboard (pending reviews)**
```sql
SELECT 
  a.AssessmentId,
  CONCAT(u.FirstName, ' ', u.LastName) AS EmployeeName,
  r.Name AS RoleName,
  COUNT(assks.AssessmentSkillId) AS SkillCount
FROM Assessments a
INNER JOIN Users u ON a.UserId = u.UserId
INNER JOIN Roles r ON a.RoleId = r.RoleId
LEFT JOIN AssessmentSkills assks ON a.AssessmentId = assks.AssessmentId
WHERE a.Status = 'ManagerReviewPending'
  AND (@managerId = u.DirectManagerId OR @managerId = u.CoManagerId)
GROUP BY a.AssessmentId, u.FirstName, u.LastName, r.Name;
```
*Index Used:* IX_Assessments_Status + IX_Users_DirectManagerId

### Index Statistics & Maintenance

- **Rebuild indexes:** Weekly (low volume pilot)
- **Update statistics:** Nightly
- **Fragmentation threshold:** >30% (rebuild), 10-30% (reorganize)

---

## 9. Sample Data

### MVP Pilot Setup (9 Users)

```sql
-- Teams
INSERT INTO Teams VALUES ('Product Engineering', 'Frontend and backend team', GETUTCDATE(), NULL, 0);
INSERT INTO Teams VALUES ('QA', 'Quality assurance team', GETUTCDATE(), NULL, 0);

-- Users
-- Managers first (need PK for FK)
INSERT INTO Users (FirstName, LastName, Email, UserRole, TeamId, DirectManagerId, CoManagerId, ...)
VALUES ('Alice', 'Smith', 'alice@company.com', 'Manager', 1, NULL, NULL, ...);
-- ID: 1

INSERT INTO Users (FirstName, LastName, Email, UserRole, TeamId, DirectManagerId, CoManagerId, ...)
VALUES ('Bob', 'Johnson', 'bob@company.com', 'Manager', 1, NULL, NULL, ...);
-- ID: 2

INSERT INTO Users (FirstName, LastName, Email, UserRole, TeamId, DirectManagerId, CoManagerId, ...)
VALUES ('Carol', 'White', 'carol@company.com', 'Manager', 2, NULL, NULL, ...);
-- ID: 3

INSERT INTO Users (FirstName, LastName, Email, UserRole, TeamId, DirectManagerId, CoManagerId, ...)
VALUES ('Dave', 'Lee', 'dave@company.com', 'HR', NULL, NULL, NULL, ...);
-- ID: 4

-- Employees (reference managers)
INSERT INTO Users (FirstName, LastName, Email, UserRole, TeamId, DirectManagerId, CoManagerId, ...)
VALUES ('John', 'Doe', 'john@company.com', 'Employee', 1, 1, NULL, ...);
-- ID: 5

INSERT INTO Users VALUES ('Jane', 'Brown', 'jane@company.com', 'Employee', 1, 1, NULL, ...);
-- ID: 6

INSERT INTO Users VALUES ('Mike', 'Wilson', 'mike@company.com', 'Employee', 1, 2, NULL, ...);
-- ID: 7

INSERT INTO Users VALUES ('Sarah', 'Martinez', 'sarah@company.com', 'Employee', 2, 3, NULL, ...);
-- ID: 8

INSERT INTO Users VALUES ('Tom', 'Anderson', 'tom@company.com', 'Employee', 2, 3, NULL, ...);
-- ID: 9

-- Roles
INSERT INTO Roles VALUES ('Engineer', 'Software engineer role', GETUTCDATE(), NULL, 0);
-- ID: 1
INSERT INTO Roles VALUES ('Senior Engineer', 'Senior software engineer', GETUTCDATE(), NULL, 0);
-- ID: 2
INSERT INTO Roles VALUES ('QA Engineer', 'QA test engineer', GETUTCDATE(), NULL, 0);
-- ID: 3

-- Skills
INSERT INTO Skills VALUES ('C#', 'C# programming language', 'Backend', 5, 1, GETUTCDATE(), NULL, 0);
INSERT INTO Skills VALUES ('React', 'React frontend framework', 'Frontend', 5, 1, GETUTCDATE(), NULL, 0);
INSERT INTO Skills VALUES ('Azure', 'Microsoft Azure cloud platform', 'DevOps', 5, 1, GETUTCDATE(), NULL, 0);
INSERT INTO Skills VALUES ('SQL', 'SQL database design', 'Backend', 5, 1, GETUTCDATE(), NULL, 0);

-- RoleSkills
INSERT INTO RoleSkills VALUES (1, 1, 3, 1);  -- Engineer needs C# 3/5
INSERT INTO RoleSkills VALUES (1, 2, 4, 1);  -- Engineer needs React 4/5
INSERT INTO RoleSkills VALUES (1, 3, 2, 0);  -- Engineer should know Azure 2/5
INSERT INTO RoleSkills VALUES (2, 1, 4, 1);  -- Senior Engineer needs C# 4/5
INSERT INTO RoleSkills VALUES (2, 2, 4, 1);  -- Senior Engineer needs React 4/5
INSERT INTO RoleSkills VALUES (2, 3, 4, 1);  -- Senior Engineer needs Azure 4/5
INSERT INTO RoleSkills VALUES (3, 4, 4, 1);  -- QA Engineer needs SQL 4/5

-- UserRoles
INSERT INTO UserRoles (UserId, RoleId, AssignedAt, CreatedAt, ModifiedAt, IsDeleted)
VALUES (5, 1, GETUTCDATE(), GETUTCDATE(), NULL, 0);  -- John is Engineer
INSERT INTO UserRoles VALUES (5, 2, GETUTCDATE(), GETUTCDATE(), NULL, 0);  -- John also Senior Engineer
INSERT INTO UserRoles VALUES (6, 1, GETUTCDATE(), GETUTCDATE(), NULL, 0);  -- Jane is Engineer
INSERT INTO UserRoles VALUES (7, 1, GETUTCDATE(), GETUTCDATE(), NULL, 0);  -- Mike is Engineer
INSERT INTO UserRoles VALUES (8, 3, GETUTCDATE(), GETUTCDATE(), NULL, 0);  -- Sarah is QA Engineer
INSERT INTO UserRoles VALUES (9, 3, GETUTCDATE(), GETUTCDATE(), NULL, 0);  -- Tom is QA Engineer
```

---

## 10. Summary: MVP vs. Enhanced

| Aspect | MVP (8 Tables) | Enhanced (15+ Tables) |
|--------|--------|---------|
| **Scope** | Role-based assessments, manager review, notifications | + Learning paths, social, gamification, analytics |
| **Time** | 6 weeks | 8 weeks |
| **Users** | 9 pilot | 50+ target |
| **Tables** | Users, Teams, Roles, Skills, RoleSkills, UserRoles, Assessments, AssessmentSkills, ManagerReviews, ManagerReviewSkills, Notifications, AuditLogs | + Courses, LearningPaths, Endorsements, UserAchievements, etc. |
| **Rating Scales** | Configurable (1-10, default 5) | Same + stored preferences per user |
| **Real-Time** | 2 SignalR hubs (Assessment, Notification) | 4+ hubs (+ Learning, Chat, Social) |
| **Cost** | ~$200/month | ~$500/month |

---

**This schema is optimized for the 6-week MVP pilot with 9 users.**  
**Phase 2 will extend with learning, social, and gamification contexts.**

