# Database Context - SKILLS_CENTRAL

**Purpose:** Reference this document ONLY when working on database schema, migrations, or data model changes.  
**Last Updated:** February 11, 2026  
**DO NOT load this context for frontend or API-only work.**

---

## Database Technology Stack

- **DBMS:** SQL Database (Microsoft SQL Server / PostgreSQL - TBD)
- **ORM:** Entity Framework Core 8.0
- **Migrations:** EF Core Code-First Migrations
- **Schema Version Control:** Migration files in source control

---

## Core Database Schema (10 Tables)

### 1. Products
Organizational units or departments

```sql
CREATE TABLE Products (
    ProductId INT PRIMARY KEY IDENTITY(1,1),
    Name NVARCHAR(200) NOT NULL,
    Description NVARCHAR(MAX),
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy INT,
    ModifiedBy INT,
    CONSTRAINT UK_Products_Name UNIQUE (Name)
);
```

**Indexes:**
- `PK_Products` (ProductId) - Clustered
- `UK_Products_Name` (Name) - Unique
- `IX_Products_IsActive` (IsActive) - Filtered (WHERE IsActive = 1)

---

### 2. Skills
Individual competencies with configurable rating scale

```sql
CREATE TABLE Skills (
    SkillId INT PRIMARY KEY IDENTITY(1,1),
    ProductId INT NOT NULL,
    Name NVARCHAR(200) NOT NULL,
    Description NVARCHAR(MAX),
    RatingScaleMax INT NOT NULL DEFAULT 5 CHECK (RatingScaleMax BETWEEN 3 AND 10),
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy INT,
    ModifiedBy INT,
    CONSTRAINT FK_Skills_Products FOREIGN KEY (ProductId) 
        REFERENCES Products(ProductId),
    CONSTRAINT UK_Skills_ProductName UNIQUE (ProductId, Name)
);
```

**Key Design:**
- `RatingScaleMax` is customizable per skill (3-10)
- Can be updated periodically by admin
- Default is 5 (common 1-5 scale)

**Indexes:**
- `PK_Skills` (SkillId) - Clustered
- `IX_Skills_ProductId` (ProductId) - Non-clustered
- `IX_Skills_Name` (Name) - Non-clustered (for autocomplete search)
- `UK_Skills_ProductName` (ProductId, Name) - Unique

---

### 3. Roles
Job positions with required skills

```sql
CREATE TABLE Roles (
    RoleId INT PRIMARY KEY IDENTITY(1,1),
    ProductId INT NOT NULL,
    Name NVARCHAR(200) NOT NULL,
    Description NVARCHAR(MAX),
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy INT,
    ModifiedBy INT,
    CONSTRAINT FK_Roles_Products FOREIGN KEY (ProductId) 
        REFERENCES Products(ProductId),
    CONSTRAINT UK_Roles_ProductName UNIQUE (ProductId, Name)
);
```

**Indexes:**
- `PK_Roles` (RoleId) - Clustered
- `IX_Roles_ProductId` (ProductId) - Non-clustered
- `UK_Roles_ProductName` (ProductId, Name) - Unique

---

### 4. RoleSkills (Junction Table)
Maps skills to roles (NO target proficiency levels)

```sql
CREATE TABLE RoleSkills (
    RoleSkillId INT PRIMARY KEY IDENTITY(1,1),
    RoleId INT NOT NULL,
    SkillId INT NOT NULL,
    IsMandatory BIT NOT NULL DEFAULT 1,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CreatedBy INT,
    CONSTRAINT FK_RoleSkills_Roles FOREIGN KEY (RoleId) 
        REFERENCES Roles(RoleId) ON DELETE CASCADE,
    CONSTRAINT FK_RoleSkills_Skills FOREIGN KEY (SkillId) 
        REFERENCES Skills(SkillId) ON DELETE CASCADE,
    CONSTRAINT UK_RoleSkills_RoleSkill UNIQUE (RoleId, SkillId)
);
```

**Key Design:**
- **NO TargetLevel column** (user confirmed - no target proficiency)
- Only tracks which skills belong to which role
- IsMandatory distinguishes required vs optional skills

**Indexes:**
- `PK_RoleSkills` (RoleSkillId) - Clustered
- `IX_RoleSkills_RoleId` (RoleId) - Non-clustered
- `IX_RoleSkills_SkillId` (SkillId) - Non-clustered
- `UK_RoleSkills_RoleSkill` (RoleId, SkillId) - Unique

---

### 5. Users
System users (employees, managers, admins)

```sql
CREATE TABLE Users (
    UserId INT PRIMARY KEY IDENTITY(1,1),
    Email NVARCHAR(255) NOT NULL,
    FirstName NVARCHAR(100) NOT NULL,
    LastName NVARCHAR(100) NOT NULL,
    ManagerId INT NULL,
    CoManagerId INT NULL,
    IsActive BIT NOT NULL DEFAULT 1,
    IsSystemAdmin BIT NOT NULL DEFAULT 0,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CONSTRAINT FK_Users_Manager FOREIGN KEY (ManagerId) 
        REFERENCES Users(UserId),
    CONSTRAINT FK_Users_CoManager FOREIGN KEY (CoManagerId) 
        REFERENCES Users(UserId),
    CONSTRAINT UK_Users_Email UNIQUE (Email),
    CONSTRAINT CK_Users_ManagerNotSelf CHECK (ManagerId != UserId),
    CONSTRAINT CK_Users_CoManagerNotSelf CHECK (CoManagerId != UserId),
    CONSTRAINT CK_Users_ManagerCoManagerDifferent CHECK (ManagerId != CoManagerId OR ManagerId IS NULL OR CoManagerId IS NULL)
);
```

**Key Design:**
- **ManagerId:** Primary reporting manager (required for non-admin employees)
- **CoManagerId:** Optional secondary manager (e.g., matrix organization, shared resources)
- Both manager and co-manager can view/review employee assessments
- Check constraints prevent self-management and duplicate manager assignment

**Indexes:**
- `PK_Users` (UserId) - Clustered
- `UK_Users_Email` (Email) - Unique
- `IX_Users_ManagerId` (ManagerId) - Non-clustered
- `IX_Users_CoManagerId` (CoManagerId) - Non-clustered
- `IX_Users_IsActive` (IsActive) - Filtered (WHERE IsActive = 1)

---

### 6. UserRoles (Junction Table)
Assigns roles to employees (M:N relationship)

```sql
CREATE TABLE UserRoles (
    UserRoleId INT PRIMARY KEY IDENTITY(1,1),
    UserId INT NOT NULL,
    RoleId INT NOT NULL,
    AssignedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    IsActive BIT NOT NULL DEFAULT 1,
    CreatedBy INT,
    CONSTRAINT FK_UserRoles_Users FOREIGN KEY (UserId) 
        REFERENCES Users(UserId) ON DELETE CASCADE,
    CONSTRAINT FK_UserRoles_Roles FOREIGN KEY (RoleId) 
        REFERENCES Roles(RoleId),
    CONSTRAINT UK_UserRoles_UserRole UNIQUE (UserId, RoleId)
);
```

**Key Design:**
- Employees can have multiple active roles simultaneously
- IsActive allows soft deactivation without deleting history

**Indexes:**
- `PK_UserRoles` (UserRoleId) - Clustered
- `IX_UserRoles_UserId` (UserId) - Non-clustered
- `IX_UserRoles_RoleId` (RoleId) - Non-clustered
- `UK_UserRoles_UserRole` (UserId, RoleId) - Unique

---

### 7. Assessments
Employee self-assessments for specific roles

```sql
CREATE TABLE Assessments (
    AssessmentId INT PRIMARY KEY IDENTITY(1,1),
    UserId INT NOT NULL,
    RoleId INT NOT NULL,
    Status NVARCHAR(50) NOT NULL DEFAULT 'Draft',
    SubmittedDate DATETIME2 NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CONSTRAINT FK_Assessments_Users FOREIGN KEY (UserId) 
        REFERENCES Users(UserId),
    CONSTRAINT FK_Assessments_Roles FOREIGN KEY (RoleId) 
        REFERENCES Roles(RoleId),
    CONSTRAINT CK_Assessments_Status CHECK (Status IN ('Draft', 'Submitted', 'UnderReview', 'Reviewed'))
);
```

**Status Flow:**
- `Draft` → Employee is working on assessment, not visible to managers
- `Submitted` → Employee completed, visible to both manager and co-manager
- `UnderReview` → Manager opened assessment, started review
- `Reviewed` → Manager completed review, visible to employee

**Indexes:**
- `PK_Assessments` (AssessmentId) - Clustered
- `IX_Assessments_UserId_Status` (UserId, Status) - Non-clustered (common query)
- `IX_Assessments_RoleId` (RoleId) - Non-clustered
- `IX_Assessments_SubmittedDate` (SubmittedDate) - Non-clustered (for reporting)

---

### 8. AssessmentSkills
Individual skill ratings within an assessment

```sql
CREATE TABLE AssessmentSkills (
    AssessmentSkillId INT PRIMARY KEY IDENTITY(1,1),
    AssessmentId INT NOT NULL,
    SkillId INT NOT NULL,
    SelfRating INT NULL,
    EmployeeComments NVARCHAR(MAX) NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CONSTRAINT FK_AssessmentSkills_Assessments FOREIGN KEY (AssessmentId) 
        REFERENCES Assessments(AssessmentId) ON DELETE CASCADE,
    CONSTRAINT FK_AssessmentSkills_Skills FOREIGN KEY (SkillId) 
        REFERENCES Skills(SkillId),
    CONSTRAINT UK_AssessmentSkills_AssessmentSkill UNIQUE (AssessmentId, SkillId)
);
```

**Key Design:**
- `SelfRating` is nullable (employee may skip some skills)
- Validation: `SelfRating` must be between 1 and `Skills.RatingScaleMax` (app-level validation)
- NO gap calculation (no target levels)

**Indexes:**
- `PK_AssessmentSkills` (AssessmentSkillId) - Clustered
- `IX_AssessmentSkills_AssessmentId` (AssessmentId) - Non-clustered
- `IX_AssessmentSkills_SkillId` (SkillId) - Non-clustered
- `UK_AssessmentSkills_AssessmentSkill` (AssessmentId, SkillId) - Unique

---

### 9. ManagerReviews
Manager's review of an employee assessment (metadata)

```sql
CREATE TABLE ManagerReviews (
    ManagerReviewId INT PRIMARY KEY IDENTITY(1,1),
    AssessmentId INT NOT NULL,
    ManagerId INT NOT NULL,
    Status NVARCHAR(50) NOT NULL DEFAULT 'Pending',
    OverallComments NVARCHAR(MAX) NULL,
    ReviewDate DATETIME2 NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CONSTRAINT FK_ManagerReviews_Assessments FOREIGN KEY (AssessmentId) 
        REFERENCES Assessments(AssessmentId) ON DELETE CASCADE,
    CONSTRAINT FK_ManagerReviews_Manager FOREIGN KEY (ManagerId) 
        REFERENCES Users(UserId),
    CONSTRAINT CK_ManagerReviews_Status CHECK (Status IN ('Pending', 'InProgress', 'Completed')),
    CONSTRAINT UK_ManagerReviews_AssessmentManager UNIQUE (AssessmentId, ManagerId)
);
```

**Key Design:**
- One assessment can have TWO reviews: one from primary manager, one from co-manager
- Each manager reviews independently
- Unique constraint ensures manager reviews assessment only once

**Indexes:**
- `PK_ManagerReviews` (ManagerReviewId) - Clustered
- `IX_ManagerReviews_AssessmentId` (AssessmentId) - Non-clustered
- `IX_ManagerReviews_ManagerId_Status` (ManagerId, Status) - Non-clustered (manager dashboard query)
- `UK_ManagerReviews_AssessmentManager` (AssessmentId, ManagerId) - Unique

---

### 10. ManagerReviewSkills
Manager's rating for individual skills

```sql
CREATE TABLE ManagerReviewSkills (
    ManagerReviewSkillId INT PRIMARY KEY IDENTITY(1,1),
    ManagerReviewId INT NOT NULL,
    SkillId INT NOT NULL,
    ManagerRating INT NULL,
    ManagerComments NVARCHAR(MAX) NULL,
    CreatedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    ModifiedDate DATETIME2 NOT NULL DEFAULT GETUTCDATE(),
    CONSTRAINT FK_ManagerReviewSkills_ManagerReviews FOREIGN KEY (ManagerReviewId) 
        REFERENCES ManagerReviews(ManagerReviewId) ON DELETE CASCADE,
    CONSTRAINT FK_ManagerReviewSkills_Skills FOREIGN KEY (SkillId) 
        REFERENCES Skills(SkillId),
    CONSTRAINT UK_ManagerReviewSkills_ReviewSkill UNIQUE (ManagerReviewId, SkillId)
);
```

**Key Design:**
- `ManagerRating` is nullable (manager may skip some skills)
- Validation: `ManagerRating` must be between 1 and `Skills.RatingScaleMax` (app-level validation)

**Indexes:**
- `PK_ManagerReviewSkills` (ManagerReviewSkillId) - Clustered
- `IX_ManagerReviewSkills_ManagerReviewId` (ManagerReviewId) - Non-clustered
- `IX_ManagerReviewSkills_SkillId` (SkillId) - Non-clustered
- `UK_ManagerReviewSkills_ReviewSkill` (ManagerReviewId, SkillId) - Unique

---

## Entity Relationship Diagram

```
Product
  ├─▶ Skills (1:N)
  │     └─▶ RoleSkills ◀─┐
  │             ▲        │
  └─▶ Roles (1:N)────────┘ (M:N, NO TargetLevel)
        │
        └─▶ UserRoles ◀── Users (M:N)
                │           │
                │       ManagerId ──┐
                │           │       │ (self-ref)
                │     CoManagerId ──┤
                │           │       │
                ▼           ▼       │
            Assessments ◀───────────┘
                │
                ├─▶ AssessmentSkills
                │
                └─▶ ManagerReviews (1:2 - primary + co-manager)
                       │
                       └─▶ ManagerReviewSkills
```

---

## Data Constraints & Rules

### Primary Keys
- All tables use `INT IDENTITY(1,1)` auto-increment
- Consistent naming: `{TableName}Id`

### Foreign Keys
- Cascade delete for child records (AssessmentSkills, RoleSkills, UserRoles)
- Restrict delete for reference data (Skills, Roles) to prevent orphaned assessments

### Check Constraints
1. **Skills.RatingScaleMax:** Between 3 and 10
2. **Assessments.Status:** One of (Draft, Submitted, UnderReview, Reviewed)
3. **ManagerReviews.Status:** One of (Pending, InProgress, Completed)
4. **Users:** Manager cannot be self, Manager ≠ CoManager

### Unique Constraints
1. **Products.Name:** Global unique
2. **Skills:** Unique within Product (ProductId + Name)
3. **Roles:** Unique within Product (ProductId + Name)
4. **Users.Email:** Global unique
5. **RoleSkills:** Unique (RoleId + SkillId)
6. **UserRoles:** Unique (UserId + RoleId)
7. **AssessmentSkills:** Unique (AssessmentId + SkillId)
8. **ManagerReviews:** Unique (AssessmentId + ManagerId)
9. **ManagerReviewSkills:** Unique (ManagerReviewId + SkillId)

### Audit Columns
All tables include:
- `CreatedDate DATETIME2` - UTC timestamp
- `ModifiedDate DATETIME2` - UTC timestamp
- `CreatedBy INT` - UserId who created (nullable for system)
- `ModifiedBy INT` - UserId who last modified (nullable)

---

## Database Indexes Strategy

### Purpose-Based Index Design

**1. Dashboard Queries (High Frequency)**
- `IX_Assessments_UserId_Status` - Employee dashboard (my assessments)
- `IX_ManagerReviews_ManagerId_Status` - Manager dashboard (pending reviews)
- `IX_Users_ManagerId` - Manager's direct reports list
- `IX_Users_CoManagerId` - Co-manager's direct reports list

**2. Lookup Queries (Medium Frequency)**
- `IX_Skills_ProductId` - Skills by product (admin page)
- `IX_Roles_ProductId` - Roles by product (admin page)
- `IX_UserRoles_UserId` - User's roles (assessment creation)
- `IX_RoleSkills_RoleId` - Skills for role (assessment page)

**3. Search Queries (Medium Frequency)**
- `IX_Skills_Name` - Skill name autocomplete
- `UK_Users_Email` - User login lookup

**4. Reporting Queries (Low Frequency)**
- `IX_Assessments_SubmittedDate` - Assessment history reports
- `IX_AssessmentSkills_SkillId` - Skill popularity reports

### Index Maintenance
- **Rebuild:** Monthly for fragmentation > 30%
- **Statistics Update:** Weekly on high-traffic tables
- **Monitor:** Query execution plans for table scans

---

## EF Core Configuration

### DbContext Example
```csharp
public class SkillsCentralDbContext : DbContext
{
    public DbSet<Product> Products { get; set; }
    public DbSet<Skill> Skills { get; set; }
    public DbSet<Role> Roles { get; set; }
    public DbSet<RoleSkill> RoleSkills { get; set; }
    public DbSet<User> Users { get; set; }
    public DbSet<UserRole> UserRoles { get; set; }
    public DbSet<Assessment> Assessments { get; set; }
    public DbSet<AssessmentSkill> AssessmentSkills { get; set; }
    public DbSet<ManagerReview> ManagerReviews { get; set; }
    public DbSet<ManagerReviewSkill> ManagerReviewSkills { get; set; }

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        // User self-referential relationships
        modelBuilder.Entity<User>()
            .HasOne(u => u.Manager)
            .WithMany()
            .HasForeignKey(u => u.ManagerId)
            .OnDelete(DeleteBehavior.Restrict);

        modelBuilder.Entity<User>()
            .HasOne(u => u.CoManager)
            .WithMany()
            .HasForeignKey(u => u.CoManagerId)
            .OnDelete(DeleteBehavior.Restrict);

        // RoleSkills junction
        modelBuilder.Entity<RoleSkill>()
            .HasOne(rs => rs.Role)
            .WithMany(r => r.RoleSkills)
            .HasForeignKey(rs => rs.RoleId)
            .OnDelete(DeleteBehavior.Cascade);

        // Unique constraints
        modelBuilder.Entity<Skill>()
            .HasIndex(s => new { s.ProductId, s.Name })
            .IsUnique();

        modelBuilder.Entity<Role>()
            .HasIndex(r => new { r.ProductId, r.Name })
            .IsUnique();

        // Check constraints (SQL Server only)
        modelBuilder.Entity<Skill>()
            .ToTable(t => t.HasCheckConstraint("CK_Skills_RatingScaleMax", 
                "[RatingScaleMax] >= 3 AND [RatingScaleMax] <= 10"));

        modelBuilder.Entity<Assessment>()
            .ToTable(t => t.HasCheckConstraint("CK_Assessments_Status", 
                "[Status] IN ('Draft', 'Submitted', 'UnderReview', 'Reviewed')"));
    }
}
```

---

## Migration Strategy

### Initial Migration
```bash
dotnet ef migrations add InitialCreate
dotnet ef database update
```

### Seed Data
Create seed migration for:
- System admin user
- Sample product (e.g., "Engineering")
- Sample skills (e.g., "C#", "React", "SQL")
- Sample roles (e.g., "Software Engineer", "Senior Software Engineer")

### Rating Scale Change Migration
When updating RatingScaleMax for existing skill:
1. Update `Skills.RatingScaleMax` value
2. NO migration needed for existing ratings (they remain valid)
3. Frontend validates new ratings against updated scale

---

## Performance Considerations

### Query Optimization
1. **Avoid N+1 queries:** Use `.Include()` for related entities
2. **Projection:** Use `.Select()` to fetch only needed columns
3. **AsNoTracking:** For read-only queries (reports, dashboards)
4. **Batch operations:** Use `AddRange()` / `UpdateRange()` for bulk inserts

### Example Optimized Query
```csharp
// BAD: N+1 query
var assessments = await _context.Assessments.ToListAsync();
foreach (var a in assessments) {
    var skills = a.AssessmentSkills.ToList(); // Separate query per assessment
}

// GOOD: Single query with eager loading
var assessments = await _context.Assessments
    .Include(a => a.AssessmentSkills)
        .ThenInclude(ask => ask.Skill)
    .AsNoTracking()
    .ToListAsync();
```

---

## Common Queries Reference

### 1. Get Employee's Assessments
```csharp
var assessments = await _context.Assessments
    .Where(a => a.UserId == employeeId)
    .Include(a => a.Role)
    .OrderByDescending(a => a.CreatedDate)
    .ToListAsync();
```

### 2. Get Manager's Pending Reviews (Primary + Co-Manager)
```csharp
var pendingReviews = await _context.Assessments
    .Include(a => a.User)
    .Include(a => a.Role)
    .Where(a => (a.User.ManagerId == managerId || a.User.CoManagerId == managerId)
        && a.Status == "Submitted")
    .ToListAsync();
```

### 3. Get Assessment with Skills and Manager Review
```csharp
var assessment = await _context.Assessments
    .Include(a => a.AssessmentSkills)
        .ThenInclude(ask => ask.Skill)
    .Include(a => a.ManagerReviews)
        .ThenInclude(mr => mr.ManagerReviewSkills)
    .FirstOrDefaultAsync(a => a.AssessmentId == id);
```

### 4. Get Role with Skills
```csharp
var role = await _context.Roles
    .Include(r => r.RoleSkills)
        .ThenInclude(rs => rs.Skill)
    .FirstOrDefaultAsync(r => r.RoleId == roleId);
```

### 5. Get User's Direct Reports (Primary + Co-Manager)
```csharp
var directReports = await _context.Users
    .Where(u => u.ManagerId == managerId || u.CoManagerId == managerId)
    .Include(u => u.UserRoles)
        .ThenInclude(ur => ur.Role)
    .ToListAsync();
```

---

## Backup & Recovery

### Backup Strategy
- **Full backup:** Daily at 2 AM UTC
- **Differential backup:** Every 6 hours
- **Transaction log backup:** Every 15 minutes
- **Retention:** 30 days

### Point-in-Time Recovery
```sql
RESTORE DATABASE SkillsCentral
FROM DISK = 'SkillsCentral_Full_20260211_0200.bak'
WITH NORECOVERY;

RESTORE LOG SkillsCentral
FROM DISK = 'SkillsCentral_Log_20260211_1400.trn'
WITH RECOVERY, STOPAT = '2026-02-11 14:30:00';
```

---

## Security

### Row-Level Security (RLS)
Consider implementing RLS for multi-tenant scenarios:
```sql
CREATE FUNCTION dbo.fn_ManagerAccessPredicate(@ManagerId INT)
RETURNS TABLE
WITH SCHEMABINDING
AS
    RETURN SELECT 1 AS result
    WHERE @ManagerId = USER_NAME() 
       OR EXISTS (SELECT 1 FROM dbo.Users WHERE ManagerId = @ManagerId OR CoManagerId = @ManagerId);
```

### Sensitive Data
- **Email addresses:** Not encrypted (used for login)
- **Comments:** Not encrypted (business context)
- **Ratings:** Not encrypted (statistical analysis)
- **Personal notes:** Consider column-level encryption if added later

---

**End of Database Context**

*Only reference this document when working on database schema, migrations, or EF Core configuration.*
