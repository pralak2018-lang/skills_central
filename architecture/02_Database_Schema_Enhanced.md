# Database Schema (Enhanced)
## Skills Central - Next-Generation Skills Platform

**Initiative:** SKILL-CENTRAL-001  
**Version:** 2.0 (Enhanced)  
**Date:** February 10, 2026

---

## 1. Schema Overview (Enhanced)

**Database:** Azure SQL Database  
**Approach:** Domain-Driven Design with bounded contexts  
**New Capabilities:**
- Social features (endorsements, mentoring)
- Learning paths and course tracking
- Gamification (achievements, badges, streaks)
- Activity feed for collaboration
- Real-time presence tracking

**Bounded Contexts:**
1. **Assessment Context:** Core assessment workflow (self + manager reviews)
2. **Learning Context:** AI-powered learning paths, course recommendations
3. **Social Context:** Endorsements, mentoring, skill marketplace
4. **Gamification Context:** Achievements, badges, leaderboards
5. **Analytics Context:** Aggregated metrics, predictions

---

## 2. Enhanced Entity Relationship Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                   ASSESSMENT CONTEXT                            │
│                                                                 │
│  Skills ──▶ RoleSkillTargets ◀── Roles                       │
│    │              │                 │                          │
│    │              │                 │                          │
│    ▼              ▼                 ▼                          │
│  SelfAssessments      ManagerAssessments      Users            │
│    │                       │                   │               │
│    └───────────────────────┴───────────────────┘               │
│                           │                                    │
│                           ▼                                    │
│                  AssessmentCycles                              │
└─────────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                   LEARNING CONTEXT (NEW)                        │
│                                                                 │
│  LearningPaths ──▶ PathCourses ◀── Courses                    │
│       │                                                         │
│       └──▶ CourseCompletions                                   │
└─────────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                   SOCIAL CONTEXT (NEW)                          │
│                                                                 │
│  Endorsements ──────▶ Users ◀────── MentoringConnections      │
│       │                                     │                   │
│       └──▶ Skills ◀────────────────────────┘                   │
│                                                                 │
│  SkillMarketplace ──▶ Users                                    │
└─────────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                   GAMIFICATION CONTEXT (NEW)                    │
│                                                                 │
│  Achievements ──▶ UserAchievements ◀── Users                   │
│       │                                                         │
│       └──▶ Badges                                              │
│                                                                 │
│  Leaderboards (computed view)                                  │
└─────────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                   COLLABORATION CONTEXT (NEW)                   │
│                                                                 │
│  ActivityFeed ──▶ Users                                        │
│       │                                                         │
│  RealTimePresence ──▶ Users                                    │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Core Tables (Assessment Context)

### 3.1 Users (Enhanced)

```sql
CREATE TABLE Users (
    UserId INT IDENTITY(1,1) PRIMARY KEY,
    AzureAdObjectId NVARCHAR(100) NOT NULL UNIQUE,
    Email NVARCHAR(255) NOT NULL UNIQUE,
    Name NVARCHAR(255) NOT NULL,
    RoleId INT NULL,
    ManagerId INT NULL,
    ProfilePictureUrl NVARCHAR(500) NULL,  -- NEW: Azure Blob URL
    Bio NVARCHAR(1000) NULL,  -- NEW: User bio for mentoring profile
    IsActive BIT NOT NULL DEFAULT 1,
    IsMentor BIT NOT NULL DEFAULT 0,  -- NEW: Opt-in to mentoring
    PrefersDarkMode BIT NOT NULL DEFAULT 0,  -- NEW: UI preference
    LastSeenAt DATETIME2 NULL,  -- NEW: For presence tracking
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy INT NULL,
    ModifiedAt DATETIME2 NULL,
    ModifiedBy INT NULL,
    
    CONSTRAINT FK_Users_Role FOREIGN KEY (RoleId) REFERENCES Roles(RoleId) ON DELETE SET NULL,
    CONSTRAINT FK_Users_Manager FOREIGN KEY (ManagerId) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_Users_CreatedBy FOREIGN KEY (CreatedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_Users_ModifiedBy FOREIGN KEY (ModifiedBy) REFERENCES Users(UserId) ON DELETE NO ACTION
);

CREATE INDEX IX_Users_AzureAdObjectId ON Users(AzureAdObjectId);
CREATE INDEX IX_Users_Email ON Users(Email);
CREATE INDEX IX_Users_RoleId ON Users(RoleId);
CREATE INDEX IX_Users_ManagerId ON Users(ManagerId);
CREATE INDEX IX_Users_IsMentor ON Users(IsMentor) WHERE IsMentor = 1;  -- Filtered index for mentors
CREATE INDEX IX_Users_LastSeenAt ON Users(LastSeenAt DESC);  -- For presence queries
```

### 3.2 Skills, Roles, RoleSkillTargets, ProficiencyLevels
(No changes from base schema - keep existing structure)

### 3.3 AssessmentCycles (Enhanced)

```sql
CREATE TABLE AssessmentCycles (
    CycleId INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(100) NOT NULL,
    StartDate DATETIME2 NOT NULL,
    EndDate DATETIME2 NOT NULL,
    Status NVARCHAR(20) NOT NULL DEFAULT 'Draft',
    RemindersSent INT NOT NULL DEFAULT 0,  -- NEW: Count of automated reminders
    CompletionBonus INT NULL,  -- NEW: Badge points for early completion
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy INT NOT NULL,
    ModifiedAt DATETIME2 NULL,
    ModifiedBy INT NULL,
    
    CONSTRAINT FK_Cycles_CreatedBy FOREIGN KEY (CreatedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_Cycles_ModifiedBy FOREIGN KEY (ModifiedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT CHK_Cycles_Status CHECK (Status IN ('Draft', 'Active', 'Closed')),
    CONSTRAINT CHK_Cycles_Dates CHECK (EndDate > StartDate)
);

CREATE INDEX IX_Cycles_Status ON AssessmentCycles(Status);
CREATE INDEX IX_Cycles_Dates ON AssessmentCycles(StartDate, EndDate);
```

### 3.4 SelfAssessments (Enhanced)

```sql
CREATE TABLE SelfAssessments (
    SelfAssessmentId INT IDENTITY(1,1) PRIMARY KEY,
    CycleId INT NOT NULL,
    UserId INT NOT NULL,
    SkillId INT NOT NULL,
    SelfRatingLevelId INT NOT NULL,
    Comments NVARCHAR(1000) NULL,
    ConfidenceLevel INT NULL,  -- NEW: 1-5 scale (how confident in rating)
    TimeSpentMinutes INT NULL,  -- NEW: Track time per skill
    SubmittedAt DATETIME2 NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    
    CONSTRAINT FK_SelfAssessments_Cycle FOREIGN KEY (CycleId) REFERENCES AssessmentCycles(CycleId) ON DELETE CASCADE,
    CONSTRAINT FK_SelfAssessments_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_SelfAssessments_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT FK_SelfAssessments_Rating FOREIGN KEY (SelfRatingLevelId) REFERENCES ProficiencyLevels(LevelId) ON DELETE NO ACTION,
    CONSTRAINT UQ_SelfAssessments UNIQUE (CycleId, UserId, SkillId),
    CONSTRAINT CHK_ConfidenceLevel CHECK (ConfidenceLevel BETWEEN 1 AND 5)
);

CREATE INDEX IX_SelfAssessments_Cycle_User ON SelfAssessments(CycleId, UserId);
CREATE INDEX IX_SelfAssessments_SubmittedAt ON SelfAssessments(SubmittedAt);
```

### 3.5 ManagerAssessments (Enhanced)

```sql
CREATE TABLE ManagerAssessments (
    ManagerAssessmentId INT IDENTITY(1,1) PRIMARY KEY,
    CycleId INT NOT NULL,
    UserId INT NOT NULL,
    ManagerId INT NOT NULL,
    SkillId INT NOT NULL,
    ManagerRatingLevelId INT NOT NULL,
    Comments NVARCHAR(1000) NULL,
    AgreesWithSelf BIT NOT NULL DEFAULT 0,  -- NEW: Quick flag if manager agrees
    ReviewTimeMinutes INT NULL,  -- NEW: Time spent on review
    SubmittedAt DATETIME2 NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    
    CONSTRAINT FK_ManagerAssessments_Cycle FOREIGN KEY (CycleId) REFERENCES AssessmentCycles(CycleId) ON DELETE CASCADE,
    CONSTRAINT FK_ManagerAssessments_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_ManagerAssessments_Manager FOREIGN KEY (ManagerId) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_ManagerAssessments_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT FK_ManagerAssessments_Rating FOREIGN KEY (ManagerRatingLevelId) REFERENCES ProficiencyLevels(LevelId) ON DELETE NO ACTION,
    CONSTRAINT UQ_ManagerAssessments UNIQUE (CycleId, UserId, SkillId)
);

CREATE INDEX IX_ManagerAssessments_Cycle_User ON ManagerAssessments(CycleId, UserId);
CREATE INDEX IX_ManagerAssessments_Manager ON ManagerAssessments(ManagerId);
CREATE INDEX IX_ManagerAssessments_SubmittedAt ON ManagerAssessments(SubmittedAt);
```

---

## 4. Learning Context (NEW)

### 4.1 Courses

```sql
CREATE TABLE Courses (
    CourseId INT IDENTITY(1,1) PRIMARY KEY,
    ExternalId NVARCHAR(100) NULL,  -- ID from LinkedIn Learning, Pluralsight
    Provider NVARCHAR(50) NOT NULL,  -- 'LinkedIn', 'Pluralsight', 'Udemy', 'Internal'
    Title NVARCHAR(255) NOT NULL,
    Description NVARCHAR(2000) NULL,
    Url NVARCHAR(500) NOT NULL,
    DurationMinutes INT NULL,
    DifficultyLevel INT NULL,  -- 1=Beginner, 2=Intermediate, 3=Advanced
    ThumbnailUrl NVARCHAR(500) NULL,
    AverageRating DECIMAL(3,2) NULL,  -- 0.00 to 5.00
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    
    CONSTRAINT CHK_Courses_DifficultyLevel CHECK (DifficultyLevel BETWEEN 1 AND 3),
    CONSTRAINT CHK_Courses_AverageRating CHECK (AverageRating BETWEEN 0 AND 5)
);

CREATE INDEX IX_Courses_Provider ON Courses(Provider);
CREATE INDEX IX_Courses_DifficultyLevel ON Courses(DifficultyLevel);
CREATE INDEX IX_Courses_ExternalId ON Courses(ExternalId, Provider);
```

### 4.2 CourseSkills

Map courses to skills (many-to-many).

```sql
CREATE TABLE CourseSkills (
    CourseSkillId INT IDENTITY(1,1) PRIMARY KEY,
    CourseId INT NOT NULL,
    SkillId INT NOT NULL,
    Relevance INT NOT NULL DEFAULT 5,  -- 1-5 scale (how relevant to skill)
    
    CONSTRAINT FK_CourseSkills_Course FOREIGN KEY (CourseId) REFERENCES Courses(CourseId) ON DELETE CASCADE,
    CONSTRAINT FK_CourseSkills_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT UQ_CourseSkills UNIQUE (CourseId, SkillId),
    CONSTRAINT CHK_Relevance CHECK (Relevance BETWEEN 1 AND 5)
);

CREATE INDEX IX_CourseSkills_SkillId ON CourseSkills(SkillId);
```

### 4.3 LearningPaths

AI-generated personalized learning paths for users.

```sql
CREATE TABLE LearningPaths (
    LearningPathId INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,
    CycleId INT NULL,  -- Optional: linked to assessment cycle that triggered generation
    Status NVARCHAR(20) NOT NULL DEFAULT 'Active',  -- Active, Completed, Abandoned
    GeneratedBy NVARCHAR(50) NOT NULL DEFAULT 'AI',  -- 'AI', 'Manager', 'Self'
    CompletionPercentage INT NOT NULL DEFAULT 0,  -- 0-100
    EstimatedDurationHours INT NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CompletedAt DATETIME2 NULL,
    
    CONSTRAINT FK_LearningPaths_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_LearningPaths_Cycle FOREIGN KEY (CycleId) REFERENCES AssessmentCycles(CycleId) ON DELETE SET NULL,
    CONSTRAINT CHK_LearningPaths_Status CHECK (Status IN ('Active', 'Completed', 'Abandoned')),
    CONSTRAINT CHK_CompletionPercentage CHECK (CompletionPercentage BETWEEN 0 AND 100)
);

CREATE INDEX IX_LearningPaths_User_Status ON LearningPaths(UserId, Status);
CREATE INDEX IX_LearningPaths_CreatedAt ON LearningPaths(CreatedAt DESC);
```

### 4.4 PathCourses

Ordered courses within a learning path.

```sql
CREATE TABLE PathCourses (
    PathCourseId INT IDENTITY(1,1) PRIMARY KEY,
    LearningPathId INT NOT NULL,
    CourseId INT NOT NULL,
    SkillId INT NOT NULL,  -- Which skill this course targets
    SequenceOrder INT NOT NULL,  -- Order in path (1, 2, 3...)
    IsCompleted BIT NOT NULL DEFAULT 0,
    CompletedAt DATETIME2 NULL,
    
    CONSTRAINT FK_PathCourses_LearningPath FOREIGN KEY (LearningPathId) REFERENCES LearningPaths(LearningPathId) ON DELETE CASCADE,
    CONSTRAINT FK_PathCourses_Course FOREIGN KEY (CourseId) REFERENCES Courses(CourseId) ON DELETE CASCADE,
    CONSTRAINT FK_PathCourses_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT UQ_PathCourses UNIQUE (LearningPathId, CourseId)
);

CREATE INDEX IX_PathCourses_LearningPath ON PathCourses(LearningPathId, SequenceOrder);
```

### 4.5 CourseCompletions

Track user progress on courses.

```sql
CREATE TABLE CourseCompletions (
    CompletionId INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,
    CourseId INT NOT NULL,
    PathCourseId INT NULL,  -- Optional: linked to learning path
    ProgressPercentage INT NOT NULL DEFAULT 0,
    StartedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CompletedAt DATETIME2 NULL,
    TimeSpentMinutes INT NULL,
    UserRating INT NULL,  -- 1-5 stars
    UserFeedback NVARCHAR(1000) NULL,
    
    CONSTRAINT FK_CourseCompletions_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_CourseCompletions_Course FOREIGN KEY (CourseId) REFERENCES Courses(CourseId) ON DELETE CASCADE,
    CONSTRAINT FK_CourseCompletions_PathCourse FOREIGN KEY (PathCourseId) REFERENCES PathCourses(PathCourseId) ON DELETE SET NULL,
    CONSTRAINT UQ_CourseCompletions UNIQUE (UserId, CourseId),
    CONSTRAINT CHK_ProgressPercentage CHECK (ProgressPercentage BETWEEN 0 AND 100),
    CONSTRAINT CHK_UserRating CHECK (UserRating BETWEEN 1 AND 5)
);

CREATE INDEX IX_CourseCompletions_User ON CourseCompletions(UserId);
CREATE INDEX IX_CourseCompletions_CompletedAt ON CourseCompletions(CompletedAt);
```

---

## 5. Social Context (NEW)

### 5.1 Endorsements

Peer-to-peer skill endorsements.

```sql
CREATE TABLE Endorsements (
    EndorsementId INT IDENTITY(1,1) PRIMARY KEY,
    FromUserId INT NOT NULL,  -- Who endorsed
    ToUserId INT NOT NULL,    -- Who was endorsed
    SkillId INT NOT NULL,
    Message NVARCHAR(500) NULL,
    IsPublic BIT NOT NULL DEFAULT 1,  -- Show on activity feed?
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    
    CONSTRAINT FK_Endorsements_FromUser FOREIGN KEY (FromUserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_Endorsements_ToUser FOREIGN KEY (ToUserId) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_Endorsements_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT CHK_NoSelfEndorsement CHECK (FromUserId <> ToUserId)
);

CREATE INDEX IX_Endorsements_ToUser_Skill ON Endorsements(ToUserId, SkillId);
CREATE INDEX IX_Endorsements_FromUser ON Endorsements(FromUserId);
CREATE INDEX IX_Endorsements_CreatedAt ON Endorsements(CreatedAt DESC);
```

### 5.2 MentoringConnections

Mentor-mentee relationships for skill development.

```sql
CREATE TABLE MentoringConnections (
    ConnectionId INT IDENTITY(1,1) PRIMARY KEY,
    MentorUserId INT NOT NULL,
    MenteeUserId INT NOT NULL,
    SkillId INT NOT NULL,
    Status NVARCHAR(20) NOT NULL DEFAULT 'Pending',  -- Pending, Active, Completed, Declined
    RequestMessage NVARCHAR(1000) NULL,
    DeclineReason NVARCHAR(500) NULL,
    SessionCount INT NOT NULL DEFAULT 0,  -- Number of 1-on-1 sessions
    RequestedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    AcceptedAt DATETIME2 NULL,
    CompletedAt DATETIME2 NULL,
    Rating INT NULL,  -- 1-5 stars (mentee rates mentor)
    Feedback NVARCHAR(1000) NULL,
    
    CONSTRAINT FK_Mentoring_Mentor FOREIGN KEY (MentorUserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_Mentoring_Mentee FOREIGN KEY (MenteeUserId) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_Mentoring_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT CHK_Mentoring_Status CHECK (Status IN ('Pending', 'Active', 'Completed', 'Declined')),
    CONSTRAINT CHK_NoSelfMentoring CHECK (MentorUserId <> MenteeUserId),
    CONSTRAINT CHK_Rating CHECK (Rating BETWEEN 1 AND 5)
);

CREATE INDEX IX_Mentoring_Mentor_Status ON MentoringConnections(MentorUserId, Status);
CREATE INDEX IX_Mentoring_Mentee_Status ON MentoringConnections(MenteeUserId, Status);
CREATE INDEX IX_Mentoring_Skill ON MentoringConnections(SkillId);
```

### 5.3 MentoringSessions

Track individual mentoring sessions.

```sql
CREATE TABLE MentoringSessions (
    SessionId INT IDENTITY(1,1) PRIMARY KEY,
    ConnectionId INT NOT NULL,
    SessionDate DATETIME2 NOT NULL,
    DurationMinutes INT NULL,
    Notes NVARCHAR(2000) NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    
    CONSTRAINT FK_MentoringSessions_Connection FOREIGN KEY (ConnectionId) REFERENCES MentoringConnections(ConnectionId) ON DELETE CASCADE
);

CREATE INDEX IX_MentoringSessions_Connection ON MentoringSessions(ConnectionId);
CREATE INDEX IX_MentoringSessions_SessionDate ON MentoringSessions(SessionDate DESC);
```

### 5.4 SkillMarketplace

Users offer/request mentoring or skill help.

```sql
CREATE TABLE SkillMarketplace (
    MarketplaceId INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,
    SkillId INT NOT NULL,
    ListingType NVARCHAR(20) NOT NULL,  -- 'Offering' (I can mentor), 'Seeking' (I need help)
    Description NVARCHAR(1000) NULL,
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ExpiresAt DATETIME2 NULL,
    
    CONSTRAINT FK_Marketplace_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_Marketplace_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT CHK_Marketplace_ListingType CHECK (ListingType IN ('Offering', 'Seeking'))
);

CREATE INDEX IX_Marketplace_Skill_Active ON SkillMarketplace(SkillId, IsActive) WHERE IsActive = 1;
CREATE INDEX IX_Marketplace_ListingType ON SkillMarketplace(ListingType);
```

---

## 6. Gamification Context (NEW)

### 6.1 Achievements

Achievement definitions (e.g., "Early Bird", "Perfectionist").

```sql
CREATE TABLE Achievements (
    AchievementId INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(100) NOT NULL UNIQUE,
    Description NVARCHAR(500) NOT NULL,
    IconUrl NVARCHAR(500) NULL,  -- Badge icon
    Points INT NOT NULL DEFAULT 10,  -- Gamification points
    TriggerType NVARCHAR(50) NOT NULL,  -- 'AssessmentSubmitted', 'EndorsementReceived', etc.
    TriggerCondition NVARCHAR(500) NULL,  -- JSON: {"submittedWithinDays": 7}
    Rarity NVARCHAR(20) NOT NULL DEFAULT 'Common',  -- Common, Rare, Epic, Legendary
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    
    CONSTRAINT CHK_Achievements_Rarity CHECK (Rarity IN ('Common', 'Rare', 'Epic', 'Legendary'))
);

CREATE INDEX IX_Achievements_TriggerType ON Achievements(TriggerType);
```

**Seed Data:**
```sql
INSERT INTO Achievements (Name, Description, Points, TriggerType, TriggerCondition, Rarity) VALUES
('Early Bird', 'Submitted assessment within first 7 days', 50, 'AssessmentSubmitted', '{"submittedWithinDays": 7}', 'Rare'),
('Perfectionist', 'All self-ratings match target levels', 100, 'AssessmentSubmitted', '{"allAtTarget": true}', 'Epic'),
('Skill Master', 'Achieved Expert level in 3+ skills', 200, 'SkillMastered', '{"expertSkillCount": 3}', 'Legendary'),
('Team Player', 'Endorsed 5 colleagues', 25, 'EndorsementGiven', '{"endorsementCount": 5}', 'Common'),
('Generous Mentor', 'Mentored 3 employees', 150, 'MentoringCompleted', '{"mentoringCount": 3}', 'Epic'),
('Learning Enthusiast', 'Completed 5 courses', 75, 'CourseCompleted', '{"courseCount": 5}', 'Rare');
```

### 6.2 UserAchievements

Track which achievements users have earned.

```sql
CREATE TABLE UserAchievements (
    UserAchievementId INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,
    AchievementId INT NOT NULL,
    EarnedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    IsNotified BIT NOT NULL DEFAULT 0,  -- Has user been notified?
    
    CONSTRAINT FK_UserAchievements_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_UserAchievements_Achievement FOREIGN KEY (AchievementId) REFERENCES Achievements(AchievementId) ON DELETE CASCADE,
    CONSTRAINT UQ_UserAchievements UNIQUE (UserId, AchievementId)  -- Can't earn same badge twice
);

CREATE INDEX IX_UserAchievements_User ON UserAchievements(UserId);
CREATE INDEX IX_UserAchievements_EarnedAt ON UserAchievements(EarnedAt DESC);
```

### 6.3 Leaderboards (Computed View)

```sql
CREATE VIEW vw_Leaderboards AS
SELECT 
    u.UserId,
    u.Name,
    u.Email,
    u.RoleId,
    r.Name AS RoleName,
    COUNT(DISTINCT ua.AchievementId) AS BadgesEarned,
    SUM(a.Points) AS TotalPoints,
    COUNT(DISTINCT e.EndorsementId) AS EndorsementsReceived,
    COUNT(DISTINCT mc.ConnectionId) AS MentoringSessions,
    COUNT(DISTINCT cc.CompletionId) AS CoursesCompleted,
    RANK() OVER (ORDER BY SUM(a.Points) DESC) AS GlobalRank,
    RANK() OVER (PARTITION BY u.RoleId ORDER BY SUM(a.Points) DESC) AS RoleRank
FROM Users u
LEFT JOIN Roles r ON u.RoleId = r.RoleId
LEFT JOIN UserAchievements ua ON u.UserId = ua.UserId
LEFT JOIN Achievements a ON ua.AchievementId = a.AchievementId
LEFT JOIN Endorsements e ON u.UserId = e.ToUserId
LEFT JOIN MentoringConnections mc ON u.UserId = mc.MentorUserId AND mc.Status = 'Completed'
LEFT JOIN CourseCompletions cc ON u.UserId = cc.UserId AND cc.CompletedAt IS NOT NULL
WHERE u.IsActive = 1
GROUP BY u.UserId, u.Name, u.Email, u.RoleId, r.Name;
```

---

## 7. Collaboration Context (NEW)

### 7.1 ActivityFeed

Real-time activity stream (like Twitter/LinkedIn feed).

```sql
CREATE TABLE ActivityFeed (
    ActivityId INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,  -- Actor (who did the action)
    EventType NVARCHAR(50) NOT NULL,  -- 'AssessmentSubmitted', 'SkillEndorsed', 'CourseCompleted', etc.
    TargetUserId INT NULL,  -- Optional: target of action (e.g., who was endorsed)
    TargetSkillId INT NULL,
    TargetCourseId INT NULL,
    Message NVARCHAR(500) NOT NULL,  -- Human-readable: "Alice endorsed Bob for React"
    IsPublic BIT NOT NULL DEFAULT 1,  -- Show on public feed?
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    
    CONSTRAINT FK_ActivityFeed_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_ActivityFeed_TargetUser FOREIGN KEY (TargetUserId) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_ActivityFeed_TargetSkill FOREIGN KEY (TargetSkillId) REFERENCES Skills(SkillId) ON DELETE NO ACTION,
    CONSTRAINT FK_ActivityFeed_TargetCourse FOREIGN KEY (TargetCourseId) REFERENCES Courses(CourseId) ON DELETE NO ACTION
);

CREATE INDEX IX_ActivityFeed_CreatedAt ON ActivityFeed(CreatedAt DESC);
CREATE INDEX IX_ActivityFeed_UserId ON ActivityFeed(UserId);
CREATE INDEX IX_ActivityFeed_TargetUserId ON ActivityFeed(TargetUserId);
CREATE INDEX IX_ActivityFeed_EventType ON ActivityFeed(EventType);
```

**Example Data:**
```sql
-- Alice submitted assessment
INSERT INTO ActivityFeed (UserId, EventType, Message, IsPublic)
VALUES (12, 'AssessmentSubmitted', 'Alice completed her skills assessment for H1 2026', 1);

-- Bob endorsed Alice for React
INSERT INTO ActivityFeed (UserId, EventType, TargetUserId, TargetSkillId, Message, IsPublic)
VALUES (15, 'SkillEndorsed', 12, 7, 'Bob endorsed Alice for React', 1);

-- Alice completed React course
INSERT INTO ActivityFeed (UserId, EventType, TargetCourseId, Message, IsPublic)
VALUES (12, 'CourseCompleted', 42, 'Alice completed "Advanced React Patterns" course', 1);
```

### 7.2 RealTimePresence

Track who's online for real-time collaboration.

```sql
CREATE TABLE RealTimePresence (
    PresenceId INT IDENTITY(1,1) PRIMARY KEY,
    UserId INT NOT NULL,
    ConnectionId NVARCHAR(100) NOT NULL,  -- SignalR connection ID
    CurrentPage NVARCHAR(200) NULL,  -- e.g., "/assessment/12", "/dashboard"
    IsOnline BIT NOT NULL DEFAULT 1,
    ConnectedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    LastSeenAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    
    CONSTRAINT FK_RealTimePresence_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT UQ_RealTimePresence UNIQUE (ConnectionId)
);

CREATE INDEX IX_RealTimePresence_User_Online ON RealTimePresence(UserId, IsOnline) WHERE IsOnline = 1;
CREATE INDEX IX_RealTimePresence_LastSeenAt ON RealTimePresence(LastSeenAt DESC);
```

**Usage:** SignalR hub updates this table on connect/disconnect.

### 7.3 CollaborativeComments

Real-time comments on assessments (manager ↔ employee).

```sql
CREATE TABLE CollaborativeComments (
    CommentId INT IDENTITY(1,1) PRIMARY KEY,
    AssessmentId INT NOT NULL,  -- Could be SelfAssessmentId or ManagerAssessmentId
    AssessmentType NVARCHAR(20) NOT NULL,  -- 'Self' or 'Manager'
    SkillId INT NOT NULL,
    UserId INT NOT NULL,  -- Who wrote the comment
    CommentText NVARCHAR(2000) NOT NULL,
    IsResolved BIT NOT NULL DEFAULT 0,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    
    CONSTRAINT FK_CollaborativeComments_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT FK_CollaborativeComments_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT CHK_AssessmentType CHECK (AssessmentType IN ('Self', 'Manager'))
);

CREATE INDEX IX_CollaborativeComments_Assessment ON CollaborativeComments(AssessmentId, AssessmentType);
CREATE INDEX IX_CollaborativeComments_CreatedAt ON CollaborativeComments(CreatedAt DESC);
```

---

## 8. Analytics Context

### 8.1 GapAnalysis View (Enhanced)

```sql
CREATE VIEW vw_GapAnalysis_Enhanced AS
SELECT 
    c.CycleId,
    c.Name AS CycleName,
    u.UserId,
    u.Name AS EmployeeName,
    u.Email,
    r.RoleId,
    r.Name AS RoleName,
    s.SkillId,
    s.Name AS SkillName,
    s.Category AS SkillCategory,
    plTarget.LevelNumber AS TargetLevel,
    plTarget.LabelName AS TargetLevelLabel,
    plSelf.LevelNumber AS SelfRating,
    plSelf.LabelName AS SelfRatingLabel,
    plManager.LevelNumber AS ManagerRating,
    plManager.LabelName AS ManagerRatingLabel,
    (plManager.LevelNumber - plTarget.LevelNumber) AS Gap,
    CASE 
        WHEN (plManager.LevelNumber - plTarget.LevelNumber) < 0 THEN 'Below Target'
        WHEN (plManager.LevelNumber - plTarget.LevelNumber) = 0 THEN 'At Target'
        ELSE 'Above Target'
    END AS GapStatus,
    
    -- NEW: Social signals
    (SELECT COUNT(*) FROM Endorsements e WHERE e.ToUserId = u.UserId AND e.SkillId = s.SkillId) AS EndorsementCount,
    (SELECT COUNT(*) FROM MentoringConnections mc WHERE mc.MenteeUserId = u.UserId AND mc.SkillId = s.SkillId AND mc.Status = 'Active') AS ActiveMentoringCount,
    
    -- NEW: Learning progress
    (SELECT TOP 1 lp.LearningPathId FROM LearningPaths lp 
     INNER JOIN PathCourses pc ON lp.LearningPathId = pc.LearningPathId 
     WHERE lp.UserId = u.UserId AND pc.SkillId = s.SkillId AND lp.Status = 'Active') AS LearningPathId,
    (SELECT TOP 1 lp.CompletionPercentage FROM LearningPaths lp 
     INNER JOIN PathCourses pc ON lp.LearningPathId = pc.LearningPathId 
     WHERE lp.UserId = u.UserId AND pc.SkillId = s.SkillId AND lp.Status = 'Active') AS LearningProgress,
    
    ma.SubmittedAt AS ManagerSubmittedAt,
    sa.SubmittedAt AS SelfSubmittedAt,
    sa.ConfidenceLevel AS SelfConfidence,
    ma.AgreesWithSelf
    
FROM ManagerAssessments ma
INNER JOIN SelfAssessments sa ON ma.CycleId = sa.CycleId AND ma.UserId = sa.UserId AND ma.SkillId = sa.SkillId
INNER JOIN Users u ON ma.UserId = u.UserId
INNER JOIN Roles r ON u.RoleId = r.RoleId
INNER JOIN Skills s ON ma.SkillId = s.SkillId
INNER JOIN RoleSkillTargets rst ON r.RoleId = rst.RoleId AND s.SkillId = rst.SkillId
INNER JOIN ProficiencyLevels plTarget ON rst.TargetLevelId = plTarget.LevelId
INNER JOIN ProficiencyLevels plManager ON ma.ManagerRatingLevelId = plManager.LevelId
INNER JOIN ProficiencyLevels plSelf ON sa.SelfRatingLevelId = plSelf.LevelId
INNER JOIN AssessmentCycles c ON ma.CycleId = c.CycleId
WHERE ma.SubmittedAt IS NOT NULL AND sa.SubmittedAt IS NOT NULL;
```

### 8.2 SkillTrends View

Track skill proficiency changes over time.

```sql
CREATE VIEW vw_SkillTrends AS
SELECT 
    u.UserId,
    u.Name AS EmployeeName,
    s.SkillId,
    s.Name AS SkillName,
    c1.CycleId AS CurrentCycleId,
    c1.Name AS CurrentCycleName,
    (SELECT TOP 1 c2.CycleId FROM AssessmentCycles c2 WHERE c2.Status = 'Closed' AND c2.EndDate < c1.StartDate ORDER BY c2.EndDate DESC) AS PreviousCycleId,
    plCurrent.LevelNumber AS CurrentRating,
    plPrevious.LevelNumber AS PreviousRating,
    (plCurrent.LevelNumber - plPrevious.LevelNumber) AS RatingChange,
    CASE 
        WHEN (plCurrent.LevelNumber - plPrevious.LevelNumber) > 0 THEN 'Improved'
        WHEN (plCurrent.LevelNumber - plPrevious.LevelNumber) = 0 THEN 'Stable'
        ELSE 'Declined'
    END AS TrendDirection
FROM Users u
CROSS JOIN Skills s
INNER JOIN AssessmentCycles c1 ON c1.Status = 'Closed'
INNER JOIN ManagerAssessments ma1 ON u.UserId = ma1.UserId AND s.SkillId = ma1.SkillId AND c1.CycleId = ma1.CycleId
INNER JOIN ProficiencyLevels plCurrent ON ma1.ManagerRatingLevelId = plCurrent.LevelId
LEFT JOIN ManagerAssessments ma2 ON u.UserId = ma2.UserId AND s.SkillId = ma2.SkillId 
    AND ma2.CycleId = (SELECT TOP 1 c2.CycleId FROM AssessmentCycles c2 WHERE c2.Status = 'Closed' AND c2.EndDate < c1.StartDate ORDER BY c2.EndDate DESC)
LEFT JOIN ProficiencyLevels plPrevious ON ma2.ManagerRatingLevelId = plPrevious.LevelId
WHERE ma1.SubmittedAt IS NOT NULL;
```

---

## 9. Stored Procedures (Enhanced)

### 9.1 sp_GenerateLearningPath

```sql
CREATE PROCEDURE sp_GenerateLearningPath
    @UserId INT,
    @CycleId INT
AS
BEGIN
    SET NOCOUNT ON;
    
    -- Get skills with gaps
    DECLARE @SkillGaps TABLE (SkillId INT, Gap INT);
    INSERT INTO @SkillGaps
    SELECT SkillId, Gap
    FROM vw_GapAnalysis_Enhanced
    WHERE UserId = @UserId AND CycleId = @CycleId AND Gap < 0
    ORDER BY Gap ASC;  -- Largest gaps first
    
    -- Create learning path
    DECLARE @LearningPathId INT;
    INSERT INTO LearningPaths (UserId, CycleId, GeneratedBy, EstimatedDurationHours)
    VALUES (@UserId, @CycleId, 'AI', 0);  -- Will calculate duration later
    SET @LearningPathId = SCOPE_IDENTITY();
    
    -- Add courses for each skill gap
    DECLARE @SkillId INT, @Gap INT, @SequenceOrder INT = 1;
    DECLARE skill_cursor CURSOR FOR SELECT SkillId, Gap FROM @SkillGaps;
    OPEN skill_cursor;
    FETCH NEXT FROM skill_cursor INTO @SkillId, @Gap;
    
    WHILE @@FETCH_STATUS = 0
    BEGIN
        -- Find 2-3 courses for this skill
        INSERT INTO PathCourses (LearningPathId, CourseId, SkillId, SequenceOrder)
        SELECT TOP 3
            @LearningPathId,
            c.CourseId,
            @SkillId,
            @SequenceOrder + ROW_NUMBER() OVER (ORDER BY c.AverageRating DESC, c.DurationMinutes ASC)
        FROM Courses c
        INNER JOIN CourseSkills cs ON c.CourseId = cs.CourseId
        WHERE cs.SkillId = @SkillId AND c.IsActive = 1
        ORDER BY cs.Relevance DESC, c.AverageRating DESC;
        
        SET @SequenceOrder = @SequenceOrder + 3;
        FETCH NEXT FROM skill_cursor INTO @SkillId, @Gap;
    END;
    
    CLOSE skill_cursor;
    DEALLOCATE skill_cursor;
    
    -- Update estimated duration
    UPDATE LearningPaths
    SET EstimatedDurationHours = (
        SELECT SUM(c.DurationMinutes) / 60.0
        FROM PathCourses pc
        INNER JOIN Courses c ON pc.CourseId = c.CourseId
        WHERE pc.LearningPathId = @LearningPathId
    )
    WHERE LearningPathId = @LearningPathId;
    
    SELECT @LearningPathId AS LearningPathId;
END;
```

### 9.2 sp_AwardAchievement

```sql
CREATE PROCEDURE sp_AwardAchievement
    @UserId INT,
    @AchievementId INT
AS
BEGIN
    SET NOCOUNT ON;
    
    -- Check if already earned
    IF EXISTS (SELECT 1 FROM UserAchievements WHERE UserId = @UserId AND AchievementId = @AchievementId)
    BEGIN
        RETURN;  -- Already earned
    END
    
    -- Award achievement
    INSERT INTO UserAchievements (UserId, AchievementId, EarnedAt, IsNotified)
    VALUES (@UserId, @AchievementId, GETUTCDATE(), 0);
    
    -- Add to activity feed
    DECLARE @AchievementName NVARCHAR(100);
    SELECT @AchievementName = Name FROM Achievements WHERE AchievementId = @AchievementId;
    
    INSERT INTO ActivityFeed (UserId, EventType, Message, IsPublic)
    VALUES (@UserId, 'AchievementEarned', 
            (SELECT Name FROM Users WHERE UserId = @UserId) + ' earned the "' + @AchievementName + '" badge', 
            1);
END;
```

---

## 10. Data Migration Strategy (Enhanced)

### Phase 1: Core Schema (Week 1)
- Deploy core assessment tables (Users, Skills, Roles, etc.)
- Seed proficiency levels and initial achievements

### Phase 2: Social Features (Week 3)
- Deploy endorsements, mentoring tables
- Backfill activity feed from existing assessment data

### Phase 3: Learning Features (Week 5)
- Deploy courses, learning paths tables
- Import initial course catalog from LinkedIn Learning API

### Phase 4: Analytics (Week 7)
- Deploy enhanced views for trends, leaderboards
- Backfill historical data for comparisons

---

## 11. Performance Optimizations

### 11.1 Partitioning (Future - when data > 1M rows)

```sql
-- Partition ActivityFeed by month (retain 12 months)
CREATE PARTITION FUNCTION pf_ActivityFeed_Monthly (DATETIME2)
AS RANGE RIGHT FOR VALUES 
    ('2026-01-01', '2026-02-01', '2026-03-01', ... '2027-01-01');

CREATE PARTITION SCHEME ps_ActivityFeed
AS PARTITION pf_ActivityFeed_Monthly TO ([PRIMARY], [PRIMARY], ...);

-- Recreate table with partitioning
CREATE TABLE ActivityFeed (
    [...columns...],
    CreatedAt DATETIME2 NOT NULL
) ON ps_ActivityFeed(CreatedAt);
```

### 11.2 Indexed Views (Materialized)

```sql
-- Materialized leaderboard (update every 15 minutes)
CREATE VIEW vw_Leaderboards_Materialized WITH SCHEMABINDING
AS
SELECT 
    u.UserId,
    COUNT_BIG(*) AS BadgeCount,
    SUM(ISNULL(a.Points, 0)) AS TotalPoints
FROM dbo.Users u
LEFT JOIN dbo.UserAchievements ua ON u.UserId = ua.UserId
LEFT JOIN dbo.Achievements a ON ua.AchievementId = a.AchievementId
WHERE u.IsActive = 1
GROUP BY u.UserId;

CREATE UNIQUE CLUSTERED INDEX IX_Leaderboards_Materialized ON vw_Leaderboards_Materialized(UserId);
CREATE NONCLUSTERED INDEX IX_Leaderboards_TotalPoints ON vw_Leaderboards_Materialized(TotalPoints DESC);
```

---

## 12. Security Enhancements

### 12.1 Row-Level Security (Phase 2)

```sql
-- Employees can only see their own data
CREATE FUNCTION fn_UserSecurity(@UserId INT)
RETURNS TABLE WITH SCHEMABINDING
AS RETURN
    SELECT 1 AS allowed
    WHERE @UserId = CAST(SESSION_CONTEXT(N'UserId') AS INT)
    OR IS_ROLEMEMBER('Admin') = 1
    OR IS_ROLEMEMBER('Leadership') = 1;

CREATE SECURITY POLICY pol_UserSecurity
ADD FILTER PREDICATE dbo.fn_UserSecurity(UserId) ON dbo.SelfAssessments,
ADD FILTER PREDICATE dbo.fn_UserSecurity(UserId) ON dbo.LearningPaths;
```

---

## 13. Entity Framework Core Mappings (Enhanced)

```csharp
// Endorsement entity
public class Endorsement {
    public int EndorsementId { get; set; }
    public int FromUserId { get; set; }
    public int ToUserId { get; set; }
    public int SkillId { get; set; }
    public string Message { get; set; }
    public bool IsPublic { get; set; }
    public DateTime CreatedAt { get; set; }
    
    public User FromUser { get; set; }
    public User ToUser { get; set; }
    public Skill Skill { get; set; }
}

// LearningPath entity
public class LearningPath {
    public int LearningPathId { get; set; }
    public int UserId { get; set; }
    public int? CycleId { get; set; }
    public string Status { get; set; }
    public string GeneratedBy { get; set; }
    public int CompletionPercentage { get; set; }
    public int? EstimatedDurationHours { get; set; }
    public DateTime CreatedAt { get; set; }
    public DateTime? CompletedAt { get; set; }
    
    public User User { get; set; }
    public AssessmentCycle Cycle { get; set; }
    public ICollection<PathCourse> PathCourses { get; set; }
}
```

---

## **CONCLUSION**

This enhanced database schema adds **15 new tables** and **5 new views** to support next-generation features:

**New Tables:**
- Learning: Courses, CourseSkills, LearningPaths, PathCourses, CourseCompletions (5 tables)
- Social: Endorsements, MentoringConnections, MentoringSessions, SkillMarketplace (4 tables)
- Gamification: Achievements, UserAchievements (2 tables)
- Collaboration: ActivityFeed, RealTimePresence, CollaborativeComments (3 tables)

**Enhanced Views:**
- vw_GapAnalysis_Enhanced (adds social signals, learning progress)
- vw_SkillTrends (track skill progression over time)
- vw_Leaderboards (gamification rankings)

**Storage Estimates:**
- Core assessment: ~5 MB (500 users, 20 skills, 2 cycles/year)
- Social features: ~10 MB (endorsements, mentoring)
- Learning data: ~15 MB (course catalog, completions)
- Activity feed: ~20 MB/year (retain 12 months)
- **Total:** ~50 MB for 500 users (well within Azure SQL Basic tier 2 GB limit)

**Performance:** All tables indexed appropriately, views optimized for common queries. At 500-user scale, no partitioning or materialized views required. Revisit at 5000+ users.

---

**Document Version:** 2.0 (Enhanced)  
**Status:** DRAFT - Pending Database Review  
**Next Steps:** Generate EF Core migrations, seed initial data

---

**END OF ENHANCED DATABASE SCHEMA DOCUMENT**
