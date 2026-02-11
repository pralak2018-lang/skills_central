# Database Schema and Data Model
## Skills Assessment Platform

**Initiative:** SKILL-CENTRAL-001  
**Version:** 1.0  
**Date:** February 10, 2026

---

## 1. Schema Overview

**Database:** Azure SQL Database  
**Naming Convention:** PascalCase for tables and columns (C# convention)  
**Primary Keys:** INT IDENTITY(1,1) for all PKs  
**Foreign Keys:** Enforced with CASCADE/NO ACTION per table  
**Indexes:** Clustered on PK, non-clustered on FKs and query patterns

---

## 2. Entity Relationship Diagram

```
┌─────────────┐         ┌──────────────┐         ┌─────────────┐
│ Skills      │────────▶│ RoleSkillMap │◀────────│ Roles       │
│ SkillId PK  │         │ RoleId FK    │         │ RoleId PK   │
│ Name        │         │ SkillId FK   │         │ Name        │
│ Description │         │ TargetLevel  │         │ Description │
└─────────────┘         └──────────────┘         └─────────────┘
                               │                         │
                               │                         │
                               ▼                         ▼
                        ┌──────────────┐         ┌─────────────┐
                        │ Proficiency  │         │ Users       │
                        │ LevelId PK   │         │ UserId PK   │
                        │ LevelNumber  │         │ Email       │
                        │ LabelName    │         │ Name        │
                        └──────────────┘         │ RoleId FK   │
                               ▲                 │ ManagerId FK│
                               │                 │ AzureAdOId  │
                               │                 └─────────────┘
                               │                         │
                               │                         │
                ┌──────────────┴──────────────┐         │
                │                             │         │
         ┌──────────────┐             ┌──────────────┐ │
         │ Self         │             │ Manager      │ │
         │ Assessments  │             │ Assessments  │ │
         │ AssessmentId │             │ AssessmentId │ │
         │ CycleId FK   │             │ CycleId FK   │ │
         │ UserId FK    │             │ UserId FK    │ │
         │ SkillId FK   │             │ ManagerId FK │ │
         │ RatingLevel  │             │ SkillId FK   │ │
         └──────────────┘             │ RatingLevel  │ │
                ▲                     └──────────────┘ │
                │                             ▲         │
                └─────────────────────────────┴─────────┘
                              │
                              │
                   ┌──────────────────┐
                   │ AssessmentCycles │
                   │ CycleId PK       │
                   │ Name             │
                   │ StartDate        │
                   │ EndDate          │
                   │ Status           │
                   └──────────────────┘
                              │
                              ▼
                   ┌──────────────────┐
                   │ CycleParticipants│
                   │ CycleId FK       │
                   │ UserId FK        │
                   └──────────────────┘
```

---

## 3. Table Definitions

### 3.1 Users

Stores employee information and organizational hierarchy.

```sql
CREATE TABLE Users (
    UserId INT IDENTITY(1,1) PRIMARY KEY,
    AzureAdObjectId NVARCHAR(100) NOT NULL UNIQUE,
    Email NVARCHAR(255) NOT NULL UNIQUE,
    Name NVARCHAR(255) NOT NULL,
    RoleId INT NULL,  -- FK to Roles, NULL if no role assigned yet
    ManagerId INT NULL,  -- FK to Users (self-referential), NULL if no manager
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy INT NULL,  -- FK to Users
    ModifiedAt DATETIME2 NULL,
    ModifiedBy INT NULL,  -- FK to Users
    
    CONSTRAINT FK_Users_Role FOREIGN KEY (RoleId) REFERENCES Roles(RoleId) ON DELETE SET NULL,
    CONSTRAINT FK_Users_Manager FOREIGN KEY (ManagerId) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_Users_CreatedBy FOREIGN KEY (CreatedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_Users_ModifiedBy FOREIGN KEY (ModifiedBy) REFERENCES Users(UserId) ON DELETE NO ACTION
);

CREATE INDEX IX_Users_AzureAdObjectId ON Users(AzureAdObjectId);
CREATE INDEX IX_Users_Email ON Users(Email);
CREATE INDEX IX_Users_RoleId ON Users(RoleId);
CREATE INDEX IX_Users_ManagerId ON Users(ManagerId);
```

**Business Rules:**
- AzureAdObjectId must match Azure AD user object ID for SSO
- Email is unique (primary identifier for users)
- ManagerId NULL means top-level employee (no manager)
- IsActive = 0 for former employees (soft delete)

---

### 3.2 Skills

Defines available skills in the organization.

```sql
CREATE TABLE Skills (
    SkillId INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(100) NOT NULL UNIQUE,
    Description NVARCHAR(500) NULL,
    Category NVARCHAR(100) NULL,  -- Optional: "Backend", "Frontend", "DevOps", etc.
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy INT NOT NULL,
    ModifiedAt DATETIME2 NULL,
    ModifiedBy INT NULL,
    
    CONSTRAINT FK_Skills_CreatedBy FOREIGN KEY (CreatedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_Skills_ModifiedBy FOREIGN KEY (ModifiedBy) REFERENCES Users(UserId) ON DELETE NO ACTION
);

CREATE INDEX IX_Skills_Name ON Skills(Name);
CREATE INDEX IX_Skills_Category ON Skills(Category);
```

**Business Rules:**
- Skill names must be unique (case-insensitive)
- IsActive = 0 for deprecated skills (soft delete, not used in new assessments)

---

### 3.3 ProficiencyLevels

Defines proficiency level scale (e.g., 1-4 or 1-5).

```sql
CREATE TABLE ProficiencyLevels (
    LevelId INT IDENTITY(1,1) PRIMARY KEY,
    LevelNumber INT NOT NULL UNIQUE,  -- 1, 2, 3, 4
    LabelName NVARCHAR(50) NOT NULL,  -- "Beginner", "Intermediate", "Advanced", "Expert"
    Description NVARCHAR(500) NULL,
    SortOrder INT NOT NULL DEFAULT 0,
    
    CONSTRAINT CHK_LevelNumber CHECK (LevelNumber > 0 AND LevelNumber <= 10)
);

CREATE INDEX IX_ProficiencyLevels_LevelNumber ON ProficiencyLevels(LevelNumber);
```

**Business Rules:**
- LevelNumber is the numeric rating (1-4 for pilot)
- LabelName is display text ("Beginner", "Expert")
- SortOrder determines display order (ascending)
- Data seeded during deployment (not user-editable in V1)

**Initial Data:**
```sql
INSERT INTO ProficiencyLevels (LevelNumber, LabelName, Description, SortOrder) VALUES
(1, 'Beginner', 'Learning the skill, requires significant guidance', 1),
(2, 'Intermediate', 'Can work independently with occasional guidance', 2),
(3, 'Advanced', 'Proficient, can mentor others', 3),
(4, 'Expert', 'Deep expertise, thought leader, defines best practices', 4);
```

---

### 3.4 Roles

Defines organizational roles (e.g., Senior Engineer, Tech Lead).

```sql
CREATE TABLE Roles (
    RoleId INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(100) NOT NULL UNIQUE,
    Description NVARCHAR(500) NULL,
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy INT NOT NULL,
    ModifiedAt DATETIME2 NULL,
    ModifiedBy INT NULL,
    
    CONSTRAINT FK_Roles_CreatedBy FOREIGN KEY (CreatedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_Roles_ModifiedBy FOREIGN KEY (ModifiedBy) REFERENCES Users(UserId) ON DELETE NO ACTION
);

CREATE INDEX IX_Roles_Name ON Roles(Name);
```

**Business Rules:**
- Role names must be unique
- IsActive = 0 for deprecated roles (soft delete)

---

### 3.5 RoleSkillTargets

Maps skills to roles with target proficiency levels.

```sql
CREATE TABLE RoleSkillTargets (
    RoleSkillTargetId INT IDENTITY(1,1) PRIMARY KEY,
    RoleId INT NOT NULL,
    SkillId INT NOT NULL,
    TargetLevelId INT NOT NULL,  -- FK to ProficiencyLevels
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy INT NOT NULL,
    ModifiedAt DATETIME2 NULL,
    ModifiedBy INT NULL,
    
    CONSTRAINT FK_RoleSkillTargets_Role FOREIGN KEY (RoleId) REFERENCES Roles(RoleId) ON DELETE CASCADE,
    CONSTRAINT FK_RoleSkillTargets_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT FK_RoleSkillTargets_TargetLevel FOREIGN KEY (TargetLevelId) REFERENCES ProficiencyLevels(LevelId) ON DELETE NO ACTION,
    CONSTRAINT FK_RoleSkillTargets_CreatedBy FOREIGN KEY (CreatedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT FK_RoleSkillTargets_ModifiedBy FOREIGN KEY (ModifiedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT UQ_RoleSkillTargets UNIQUE (RoleId, SkillId)  -- One target per role-skill pair
);

CREATE INDEX IX_RoleSkillTargets_RoleId ON RoleSkillTargets(RoleId);
CREATE INDEX IX_RoleSkillTargets_SkillId ON RoleSkillTargets(SkillId);
```

**Business Rules:**
- One target proficiency level per role-skill combination
- If role is deleted, targets are deleted (CASCADE)
- Target level must be valid proficiency level (1-4)

---

### 3.6 AssessmentCycles

Defines bi-annual assessment cycles.

```sql
CREATE TABLE AssessmentCycles (
    CycleId INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(100) NOT NULL,  -- "H1 2026", "H2 2026"
    StartDate DATETIME2 NOT NULL,
    EndDate DATETIME2 NOT NULL,
    Status NVARCHAR(20) NOT NULL DEFAULT 'Draft',  -- Draft, Active, Closed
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

**Business Rules:**
- Status: Draft (setup), Active (employees can assess), Closed (read-only)
- StartDate < EndDate enforced by constraint
- Only one Active cycle at a time (enforced by application logic, not DB constraint)

---

### 3.7 CycleParticipants

Links users to assessment cycles.

```sql
CREATE TABLE CycleParticipants (
    CycleParticipantId INT IDENTITY(1,1) PRIMARY KEY,
    CycleId INT NOT NULL,
    UserId INT NOT NULL,
    InvitedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    InvitedBy INT NOT NULL,
    
    CONSTRAINT FK_CycleParticipants_Cycle FOREIGN KEY (CycleId) REFERENCES AssessmentCycles(CycleId) ON DELETE CASCADE,
    CONSTRAINT FK_CycleParticipants_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_CycleParticipants_InvitedBy FOREIGN KEY (InvitedBy) REFERENCES Users(UserId) ON DELETE NO ACTION,
    CONSTRAINT UQ_CycleParticipants UNIQUE (CycleId, UserId)
);

CREATE INDEX IX_CycleParticipants_CycleId ON CycleParticipants(CycleId);
CREATE INDEX IX_CycleParticipants_UserId ON CycleParticipants(UserId);
CREATE INDEX IX_CycleParticipants_Composite ON CycleParticipants(CycleId, UserId);
```

**Business Rules:**
- User can only be invited to a cycle once
- If cycle is deleted, participants are deleted (CASCADE)

---

### 3.8 SelfAssessments

Stores employee self-assessment ratings.

```sql
CREATE TABLE SelfAssessments (
    SelfAssessmentId INT IDENTITY(1,1) PRIMARY KEY,
    CycleId INT NOT NULL,
    UserId INT NOT NULL,
    SkillId INT NOT NULL,
    SelfRatingLevelId INT NOT NULL,  -- FK to ProficiencyLevels
    Comments NVARCHAR(1000) NULL,
    SubmittedAt DATETIME2 NULL,  -- NULL = in progress, NOT NULL = submitted
    CreatedAt DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedAt DATETIME2 NULL,
    
    CONSTRAINT FK_SelfAssessments_Cycle FOREIGN KEY (CycleId) REFERENCES AssessmentCycles(CycleId) ON DELETE CASCADE,
    CONSTRAINT FK_SelfAssessments_User FOREIGN KEY (UserId) REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_SelfAssessments_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT FK_SelfAssessments_Rating FOREIGN KEY (SelfRatingLevelId) REFERENCES ProficiencyLevels(LevelId) ON DELETE NO ACTION,
    CONSTRAINT UQ_SelfAssessments UNIQUE (CycleId, UserId, SkillId)
);

CREATE INDEX IX_SelfAssessments_Cycle_User ON SelfAssessments(CycleId, UserId);
CREATE INDEX IX_SelfAssessments_SubmittedAt ON SelfAssessments(SubmittedAt);
```

**Business Rules:**
- One self-assessment per user-skill-cycle combination
- SubmittedAt NULL = in progress (can edit)
- SubmittedAt NOT NULL = submitted (read-only, enforced by app logic)
- Comments optional (free-text justification)

---

### 3.9 ManagerAssessments

Stores manager assessment ratings.

```sql
CREATE TABLE ManagerAssessments (
    ManagerAssessmentId INT IDENTITY(1,1) PRIMARY KEY,
    CycleId INT NOT NULL,
    UserId INT NOT NULL,  -- Employee being assessed
    ManagerId INT NOT NULL,  -- Manager performing assessment
    SkillId INT NOT NULL,
    ManagerRatingLevelId INT NOT NULL,  -- FK to ProficiencyLevels
    Comments NVARCHAR(1000) NULL,
    SubmittedAt DATETIME2 NULL,  -- NULL = in progress, NOT NULL = submitted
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

**Business Rules:**
- One manager assessment per user-skill-cycle combination
- ManagerId must be UserId's manager (enforced by app logic)
- SubmittedAt NULL = in progress (can edit)
- SubmittedAt NOT NULL = submitted (read-only)

---

## 4. Views for Reporting

### 4.1 vw_GapAnalysis

Calculates skill gap (manager rating vs. target) for each employee.

```sql
CREATE VIEW vw_GapAnalysis AS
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
    rst.TargetLevelId,
    plTarget.LevelNumber AS TargetLevel,
    plTarget.LabelName AS TargetLevelLabel,
    ma.ManagerRatingLevelId,
    plManager.LevelNumber AS ManagerRating,
    plManager.LabelName AS ManagerRatingLabel,
    sa.SelfRatingLevelId,
    plSelf.LevelNumber AS SelfRating,
    plSelf.LabelName AS SelfRatingLabel,
    (plManager.LevelNumber - plTarget.LevelNumber) AS Gap,  -- Negative = below target
    CASE 
        WHEN (plManager.LevelNumber - plTarget.LevelNumber) < 0 THEN 'Below Target'
        WHEN (plManager.LevelNumber - plTarget.LevelNumber) = 0 THEN 'At Target'
        ELSE 'Above Target'
    END AS GapStatus,
    ma.SubmittedAt AS ManagerSubmittedAt,
    sa.SubmittedAt AS SelfSubmittedAt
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
WHERE ma.SubmittedAt IS NOT NULL AND sa.SubmittedAt IS NOT NULL;  -- Only completed assessments
```

**Usage:**
- Admin/Leadership queries this view for gap analysis reports
- Filter by CycleId for specific assessment cycle
- Filter by Gap < 0 for "below target" employees
- Order by Gap ASC to prioritize largest gaps

---

### 4.2 vw_AssessmentProgress

Tracks completion status for each cycle.

```sql
CREATE VIEW vw_AssessmentProgress AS
SELECT 
    c.CycleId,
    c.Name AS CycleName,
    c.Status AS CycleStatus,
    u.UserId,
    u.Name AS EmployeeName,
    u.Email,
    COUNT(DISTINCT sa.SkillId) AS SelfAssessmentSkillsCompleted,
    COUNT(DISTINCT ma.SkillId) AS ManagerAssessmentSkillsCompleted,
    (SELECT COUNT(*) FROM RoleSkillTargets rst WHERE rst.RoleId = u.RoleId) AS TotalSkillsForRole,
    CASE 
        WHEN COUNT(DISTINCT sa.SkillId) = (SELECT COUNT(*) FROM RoleSkillTargets rst WHERE rst.RoleId = u.RoleId) 
            AND sa.SubmittedAt IS NOT NULL THEN 'Self Complete'
        WHEN COUNT(DISTINCT sa.SkillId) > 0 THEN 'Self In Progress'
        ELSE 'Self Not Started'
    END AS SelfStatus,
    CASE 
        WHEN COUNT(DISTINCT ma.SkillId) = (SELECT COUNT(*) FROM RoleSkillTargets rst WHERE rst.RoleId = u.RoleId) 
            AND ma.SubmittedAt IS NOT NULL THEN 'Manager Complete'
        WHEN COUNT(DISTINCT ma.SkillId) > 0 THEN 'Manager In Progress'
        ELSE 'Manager Not Started'
    END AS ManagerStatus
FROM CycleParticipants cp
INNER JOIN Users u ON cp.UserId = u.UserId
INNER JOIN AssessmentCycles c ON cp.CycleId = c.CycleId
LEFT JOIN SelfAssessments sa ON cp.CycleId = sa.CycleId AND cp.UserId = sa.UserId
LEFT JOIN ManagerAssessments ma ON cp.CycleId = ma.CycleId AND cp.UserId = ma.UserId
GROUP BY c.CycleId, c.Name, c.Status, u.UserId, u.Name, u.Email, u.RoleId, sa.SubmittedAt, ma.SubmittedAt;
```

**Usage:**
- Admin dashboard shows this view to track completion rates
- Filter incomplete assessments to send reminders
- Calculate % complete: (CASE WHEN SelfStatus = 'Self Complete' THEN 1 ELSE 0 END) / COUNT(*)

---

## 5. Stored Procedures (Optional)

### 5.1 sp_GetGapAnalysisForCycle

```sql
CREATE PROCEDURE sp_GetGapAnalysisForCycle
    @CycleId INT,
    @MinGap INT = NULL  -- Optional: filter by minimum gap (e.g., -2 or worse)
AS
BEGIN
    SELECT * FROM vw_GapAnalysis
    WHERE CycleId = @CycleId
        AND (@MinGap IS NULL OR Gap <= @MinGap)
    ORDER BY Gap ASC, EmployeeName;
END;
```

---

## 6. Data Migration Strategy

### Phase 1: Initial Schema Creation
1. Deploy empty schema (tables, indexes, constraints)
2. Seed ProficiencyLevels table (1-4 scale)
3. Create initial Admin user (manual INSERT with AzureAdObjectId)

### Phase 2: User Data Import
1. Export employee roster from Azure AD (PowerShell script or Azure Portal)
2. CSV format: Email, Name, AzureAdObjectId, Manager Email, Role Name
3. Import users via bulk INSERT or Entity Framework API endpoint
4. Resolve manager hierarchy (ManagerId = UserId of manager row)

### Phase 3: Skill Framework Definition
1. Admin creates Skills via frontend (API POST /api/admin/skills)
2. Admin creates Roles via frontend
3. Admin maps skills to roles with target levels

### Phase 4: Assessment Cycle Creation
1. Admin creates first cycle via frontend
2. Admin selects participants (filters by role, team, location)
3. System inserts CycleParticipants records

---

## 7. Performance Optimization

### Indexing Strategy
- **Read-Heavy Queries:** Gap analysis, heat map generation
- **Write-Heavy Periods:** Assessment submission windows (burst load)

**Indexes Created:**
- All FKs indexed (join performance)
- Composite index on (CycleId, UserId) for assessment queries
- Index on SubmittedAt for filtering completed assessments

### Query Optimization
- Views pre-join data for reporting (avoid N+1 queries)
- Entity Framework Core: Eager loading for related entities (.Include())
- Pagination for large result sets (heat map: 50 rows at a time)

### Connection Pooling
- Default ADO.NET connection pool (max 100 connections)
- Monitor pool usage via Application Insights
- Increase if connection exhaustion occurs

---

## 8. Data Retention and Archiving

### V1 Policy
- Retain all assessment data indefinitely (historical tracking in future)
- Soft delete users (IsActive = 0) rather than hard delete
- No automated archiving in V1 (defer to Phase 2)

### Future (Phase 2+)
- Archive closed cycles older than 2 years to separate read-only database
- GDPR compliance: Provide data export and deletion on employee request

---

## 9. Security Considerations

### Row-Level Security (Future)
Not implemented in V1 (authorization at API layer sufficient for pilot).

Future: Azure SQL Row-Level Security to enforce data isolation at database level:
- Employees see only their own assessments
- Managers see only direct reports
- Admins see all

### Encryption
- TDE (Transparent Data Encryption) enabled by default on Azure SQL
- No column-level encryption in V1 (data is not highly sensitive)

### Audit Columns
- CreatedBy, CreatedAt, ModifiedBy, ModifiedAt on all tables
- Log who created/modified records (audit trail)

---

## 10. Entity Framework Core Mapping

### Example: User Entity

```csharp
public class User {
    public int UserId { get; set; }
    public string AzureAdObjectId { get; set; }
    public string Email { get; set; }
    public string Name { get; set; }
    public int? RoleId { get; set; }
    public int? ManagerId { get; set; }
    public bool IsActive { get; set; }
    
    // Navigation properties
    public Role Role { get; set; }
    public User Manager { get; set; }
    public ICollection<User> DirectReports { get; set; }
    public ICollection<SelfAssessment> SelfAssessments { get; set; }
    public ICollection<ManagerAssessment> ManagerAssessments { get; set; }
    
    // Audit fields
    public DateTime CreatedAt { get; set; }
    public int? CreatedBy { get; set; }
    public DateTime? ModifiedAt { get; set; }
    public int? ModifiedBy { get; set; }
}
```

### DbContext Configuration

```csharp
protected override void OnModelCreating(ModelBuilder modelBuilder) {
    modelBuilder.Entity<User>(entity => {
        entity.HasKey(e => e.UserId);
        entity.HasIndex(e => e.AzureAdObjectId).IsUnique();
        entity.HasIndex(e => e.Email).IsUnique();
        
        entity.HasOne(e => e.Role)
            .WithMany(r => r.Users)
            .HasForeignKey(e => e.RoleId)
            .OnDelete(DeleteBehavior.SetNull);
        
        entity.HasOne(e => e.Manager)
            .WithMany(m => m.DirectReports)
            .HasForeignKey(e => e.ManagerId)
            .OnDelete(DeleteBehavior.NoAction);
    });
}
```

---

**END OF DATABASE SCHEMA DOCUMENT**
