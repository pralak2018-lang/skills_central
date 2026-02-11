# System Architecture Document
## Skills Assessment Platform

**Initiative:** SKILL-CENTRAL-001  
**Version:** 1.0  
**Date:** February 10, 2026  
**Author:** Solution Architecture Team

---

## 1. Executive Summary

This document defines the technical architecture for the Skills Assessment Platform V1 Pilot. The system enables bi-annual skill assessments across 10-50 employees with self-review and manager validation workflows.

**Architecture Approach:** Monolithic web application with clear module boundaries, deployed on Azure App Service. Simple until proven otherwise.

**Key Decisions:**
- Monolith over microservices (3-month timeline, small team, pilot scale)
- Azure-native PaaS services (reduce operational overhead)
- .NET Core + React (enterprise security, strong Azure integration)
- Azure SQL Database (managed, encrypted by default)

---

## 2. Architecture Principles (Applied)

### Ship First, Scale Second
- Monolithic architecture targets 8-week pilot completion
- Optimize for development velocity, not theoretical scale
- Build for 50 users first, 500 users later

### Simple Until Proven Otherwise
- Single deployable artifact (monolith)
- Managed Azure services (no self-hosted infrastructure)
- Standard REST API (no GraphQL, no gRPC until needed)

### Security Non-Negotiable But Usable
- Azure AD SSO (secure path is easy path)
- Encryption by default (TDE on Azure SQL)
- RBAC enforced at API layer

### Cost-Aware
- Current estimate: **~$100-150/month** for pilot (50 users)
- 10x scale estimate: **~$300-400/month** (500 users)
- Uses Azure PaaS free/low-cost tiers where possible

---

## 3. System Context

### 3.1 Users and Roles

**Employees (10-50 pilot, 500 future):**
- Self-assess skills against role targets
- View own assessment results
- Bi-annual participation

**Managers (5-10 pilot):**
- Review employee self-assessments
- Provide manager ratings
- View direct report results

**Admin Team (2-3 users):**
- Define skill frameworks and roles
- Create assessment cycles
- View organization-wide gap analysis

**Leadership/HR (3-5 users):**
- View gap analysis and heat maps
- Make training and staffing decisions
- Export data for analysis

### 3.2 External Systems

**Azure Active Directory:**
- Single Sign-On (SSO) authentication
- User identity and group management
- Integration via Microsoft.Identity.Web

**No other external integrations in V1** (manual data entry acceptable for pilot)

---

## 4. High-Level Architecture

### 4.1 Component Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                        CLIENT TIER                          │
│  ┌────────────────────────────────────────────────────┐    │
│  │   React 18 + TypeScript SPA (Azure Static Web App) │    │
│  │   - Material-UI components                          │    │
│  │   - React Query (data fetching)                     │    │
│  │   - MSAL (Azure AD auth)                            │    │
│  └────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                            │ HTTPS
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                      APPLICATION TIER                       │
│  ┌────────────────────────────────────────────────────┐    │
│  │   ASP.NET Core Web API (Azure App Service)         │    │
│  │   ┌──────────────────────────────────────────┐    │    │
│  │   │  API Controllers (REST endpoints)        │    │    │
│  │   ├──────────────────────────────────────────┤    │    │
│  │   │  Business Logic (Services)               │    │    │
│  │   │  - SkillService                          │    │    │
│  │   │  - AssessmentService                     │    │    │
│  │   │  - ReportingService                      │    │    │
│  │   ├──────────────────────────────────────────┤    │    │
│  │   │  Authorization (RBAC Policies)           │    │    │
│  │   ├──────────────────────────────────────────┤    │    │
│  │   │  Data Access (EF Core Repositories)      │    │    │
│  │   └──────────────────────────────────────────┘    │    │
│  └────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                        DATA TIER                            │
│  ┌────────────────────────────────────────────────────┐    │
│  │   Azure SQL Database (Single Database, Basic tier) │    │
│  │   - Skills, Roles, Employees                        │    │
│  │   - AssessmentCycles, Assessments                   │    │
│  │   - TDE encryption enabled                          │    │
│  └────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                    SUPPORTING SERVICES                      │
│  - Azure Active Directory (SSO)                             │
│  - Azure Key Vault (secrets management)                     │
│  - Azure Application Insights (monitoring)                  │
│  - Azure Blob Storage (CSV exports - future)                │
└─────────────────────────────────────────────────────────────┘
```

---

## 5. Component Details

### 5.1 Frontend (React SPA)

**Technology:** React 18 + TypeScript + Material-UI  
**Hosting:** Azure Static Web Apps (or Azure App Service if static web apps insufficient)  
**Responsibility:** User interface, client-side routing, form handling, data visualization (heat maps)

**Key Modules:**
- **Auth Module:** Azure AD login via MSAL, token management (in-memory access tokens)
- **Assessment Module:** Self-assessment and manager assessment forms
- **Admin Module:** Skill/role framework management, cycle creation
- **Reporting Module:** Gap analysis views, heat map visualization, CSV exports

**State Management:** React Context API + React Query (server state caching)

**Performance Targets:**
- Page load: <2 seconds
- Heat map render (50×50): <5 seconds
- Form submission: <1 second

### 5.2 Backend (ASP.NET Core Web API)

**Technology:** .NET 8, ASP.NET Core Web API  
**Hosting:** Azure App Service (Docker container on Linux)  
**Responsibility:** Business logic, authorization, data access, API endpoints

**Key Modules:**

**API Controllers (REST endpoints):**
- Admin API: `/api/admin/skills`, `/api/admin/roles`, `/api/admin/cycles`
- Assessment API: `/api/assessments/self`, `/api/assessments/manager`
- Reporting API: `/api/reports/gap-analysis`, `/api/reports/heatmap`
- User API: `/api/users/me`, `/api/users/{id}/assessments`

**Services (Business Logic):**
- `SkillService`: CRUD for skills, roles, skill-role mappings
- `AssessmentService`: Self-assessment and manager assessment workflows
- `CycleService`: Assessment cycle management, participant selection
- `ReportingService`: Gap analysis calculations, heat map data generation
- `NotificationService`: Email notifications (cycle start, completion reminders - future)

**Authorization:**
- Azure AD JWT validation via Microsoft.Identity.Web
- Custom authorization policies: `RequireAdminRole`, `RequireManagerRole`, `RequireEmployeeOrManager`
- Resource-based authorization: Verify manager owns direct report before assessment

**Data Access:**
- Entity Framework Core 8 (ORM)
- Repository pattern for testability
- Unit of Work pattern for transaction management

**Performance:**
- API response time: <500ms for CRUD, <2s for complex reports
- Database connection pooling (default 100 connections)
- Async/await throughout (non-blocking I/O)

### 5.3 Database (Azure SQL Database)

**Technology:** Azure SQL Database, Single Database deployment  
**Tier:** Basic (5 DTUs) for pilot, scale to Standard S2 (50 DTUs) for 500 users  
**Encryption:** Transparent Data Encryption (TDE) enabled by default

**Key Tables:**

**Core Entities:**
- `Users`: EmployeeId (PK), Email, Name, RoleId (FK), ManagerId (FK), AzureAdObjectId
- `Skills`: SkillId (PK), Name, Description, CreatedBy, CreatedAt
- `ProficiencyLevels`: LevelId (PK), LevelNumber, LabelName (e.g., "Beginner", "Expert")
- `Roles`: RoleId (PK), Name, Description
- `RoleSkillTargets`: RoleId (FK), SkillId (FK), TargetLevelId (FK) — composite PK

**Assessment Cycle:**
- `AssessmentCycles`: CycleId (PK), Name, StartDate, EndDate, Status
- `CycleParticipants`: CycleId (FK), EmployeeId (FK) — composite PK

**Assessment Data:**
- `SelfAssessments`: AssessmentId (PK), CycleId (FK), EmployeeId (FK), SkillId (FK), SelfRatingLevelId (FK), SubmittedAt
- `ManagerAssessments`: AssessmentId (PK), CycleId (FK), EmployeeId (FK), ManagerId (FK), SkillId (FK), ManagerRatingLevelId (FK), SubmittedAt

**Audit:**
- All tables include: `CreatedAt`, `CreatedBy`, `ModifiedAt`, `ModifiedBy`

**Indexes:**
- Clustered index on all PKs
- Non-clustered indexes on FKs for join performance
- Composite index on (CycleId, EmployeeId) for assessment queries
- Index on AzureAdObjectId for auth lookups

---

## 6. Data Flow

### 6.1 Authentication Flow (Azure AD SSO)

```
1. User navigates to app → React app detects no access token
2. React app redirects to Azure AD login (via MSAL)
3. User authenticates with work credentials (Azure AD)
4. Azure AD redirects back with authorization code
5. React app exchanges code for access token (JWT)
6. React stores access token in memory (not localStorage)
7. React includes access token in Authorization header for API calls
8. API validates JWT signature and claims (issuer, audience, expiry)
9. API extracts user identity (email/objectId) from JWT
10. API looks up user in database by AzureAdObjectId
11. API enforces RBAC based on user's role (Admin, Manager, Employee)
```

### 6.2 Self-Assessment Flow

```
1. Employee logs in → sees "Assessment Cycle Open" notification
2. Employee clicks "Start Assessment" → API GET /api/assessments/self/{cycleId}
3. API returns: skills for employee's role + proficiency levels
4. Employee rates each skill (1-4 scale) → form state managed by React
5. Employee saves progress → API POST /api/assessments/self/{cycleId}/save
6. Employee submits assessment → API POST /api/assessments/self/{cycleId}/submit
7. API validates: all skills rated, cycle is active
8. API saves SelfAssessments to database (SubmittedAt timestamp set)
9. API triggers notification to manager (assessment complete)
10. Employee can view submitted assessment (read-only)
```

### 6.3 Manager Assessment Flow

```
1. Manager logs in → sees "3 direct reports need review" notification
2. Manager clicks employee name → API GET /api/assessments/manager/{cycleId}/{employeeId}
3. API returns: employee's self-ratings + same skills/proficiency levels
4. Manager views self-rating alongside each skill, rates independently
5. Manager submits assessment → API POST /api/assessments/manager/{cycleId}/{employeeId}
6. API validates: manager is employee's manager, self-assessment submitted, all skills rated
7. API saves ManagerAssessments to database
8. Assessment marked complete (both self and manager submitted)
```

### 6.4 Gap Analysis Flow

```
1. Admin navigates to Reports → Gap Analysis
2. React calls API GET /api/reports/gap-analysis?cycleId={id}
3. API queries: 
   - Join ManagerAssessments + RoleSkillTargets
   - Calculate gap = ManagerRatingLevel - TargetLevel
   - Filter: gap < 0 (below target)
   - Group by: EmployeeId, SkillId
4. API returns: [{employeeId, skillId, managerRating, target, gap}]
5. React renders table: sortable, filterable
6. Admin clicks "Export CSV" → API generates CSV, returns download link
```

---

## 7. Security Architecture

### 7.1 Authentication

**Mechanism:** Azure AD SSO via OAuth 2.0 / OpenID Connect  
**Implementation:** Microsoft.Identity.Web (backend), @azure/msal-react (frontend)

**Token Strategy:**
- Access tokens: JWT, 1-hour expiry, signed by Azure AD
- No refresh tokens (rely on Azure AD session, re-authenticate if expired)
- Tokens stored in memory (frontend), not localStorage (XSS mitigation)

### 7.2 Authorization (RBAC)

**Roles:**
- **Admin:** Full access (manage skills/roles/cycles, view all data)
- **Manager:** View direct reports, submit manager assessments
- **Employee:** View own data, submit self-assessments

**Enforcement:**
- API level: ASP.NET Core authorization policies on controllers
- Data level: Verify user owns resource or is authorized (e.g., manager → direct report check)

**Example:**
```csharp
[Authorize(Policy = "RequireManagerRole")]
[HttpPost("api/assessments/manager/{cycleId}/{employeeId}")]
public async Task<IActionResult> SubmitManagerAssessment(int cycleId, int employeeId) {
    // Verify current user is employeeId's manager
    var currentUserId = GetCurrentUserId();
    if (!await _userService.IsManagerOf(currentUserId, employeeId))
        return Forbid();
    // Proceed with assessment submission
}
```

### 7.3 Data Protection

**Encryption at Rest:**
- Azure SQL Database TDE enabled by default (AES-256)
- No application-level encryption (managed by Azure)

**Encryption in Transit:**
- HTTPS enforced (TLS 1.2+)
- HSTS header enabled (prevent downgrade attacks)

**Secrets Management:**
- Database connection strings → Azure Key Vault
- Azure AD client secrets → Azure Key Vault
- API keys (future) → Azure Key Vault
- No secrets in code or config files

**PII Minimization:**
- Employee names and emails are PII (necessary for functionality)
- Skill ratings are not PII (aggregated, not personally identifiable)
- Redact PII from logs and error messages

### 7.4 Input Validation

**API Layer:**
- Model validation via FluentValidation
- All inputs validated: type, length, range, format
- Sanitize inputs before database queries (EF Core parameterized queries prevent SQL injection)

**Examples:**
- Skill name: 1-100 characters, alphanumeric + spaces
- Rating: integer 1-4 only (enum validation)
- Cycle dates: StartDate < EndDate, dates in future

### 7.5 Security Checklist Compliance

**From references/security-checklist.md:**
- ✅ HTTPS everywhere
- ✅ Azure AD SSO (no password storage)
- ✅ JWT validation (signature, expiry, issuer, audience)
- ✅ RBAC enforced on every API request
- ✅ Database encryption (TDE)
- ✅ Secrets in Key Vault
- ✅ Input validation and parameterized queries
- ⚠️ Rate limiting: Not in V1, add if abuse detected
- ⚠️ MFA: Rely on Azure AD organization policy (not enforced by app)

---

## 8. Infrastructure Architecture

### 8.1 Azure Resources

**Compute:**
- Azure App Service (Linux, B1 Basic tier for pilot) — **~$13/month**
- Azure Static Web Apps (Free tier) or App Service for frontend — **$0-13/month**

**Data:**
- Azure SQL Database (Single, Basic 5 DTU) — **~$5/month**

**Identity:**
- Azure Active Directory (existing org license) — **$0 marginal**

**Secrets:**
- Azure Key Vault (Standard tier, <10k operations) — **<$1/month**

**Monitoring:**
- Azure Application Insights (Basic tier, <5GB/month) — **$0 (free tier)**

**Networking:**
- Azure Front Door or App Gateway: NOT NEEDED FOR PILOT — **$0**
- Virtual Network: NOT NEEDED FOR PILOT — **$0**

**Total Pilot Cost: ~$100-150/month**  
**10x Scale (500 users): ~$300-400/month** (upgrade to Standard S2 SQL, S1 App Service)

### 8.2 Deployment Architecture

**Environments:**
- **Dev:** Single App Service + Azure SQL (dev database)
- **Test/Staging:** Deployment slot on production App Service (share prod database with test schema)
- **Production:** Primary App Service + Azure SQL

**CI/CD Pipeline:**
- Source Control: Azure Repos or GitHub
- Build: Azure Pipelines (build .NET API, build React app, create Docker image)
- Test: Run unit tests, integration tests (EF Core in-memory DB)
- Deploy: Push to Azure Container Registry → deploy to App Service

**Deployment Strategy:**
- Blue-Green via App Service deployment slots (zero-downtime)
- Smoke tests on staging slot before swap to production

### 8.3 Network Architecture (Pilot)

**Simplified for Pilot:**
- Public internet access to App Service and Static Web Apps
- Azure SQL firewall: Allow Azure services only (no public internet access)
- No VNet, no private endpoints (added in Phase 2 if needed)

---

## 9. Scalability Considerations

### 9.1 Current Capacity (Pilot: 50 users)

**App Service:**
- B1 Basic tier (1 core, 1.75GB RAM)
- Handles ~100 concurrent requests
- Sufficient for 50 users (bi-annual assessment, not high concurrency)

**Azure SQL:**
- Basic tier (5 DTUs)
- Handles ~20 concurrent connections
- Adequate for pilot (low transaction volume)

**Frontend:**
- Static files (React build) served by CDN
- No compute constraints

### 9.2 10x Scale (500 users)

**Bottlenecks:**
- Database: Basic 5 DTU insufficient for 500 concurrent users during assessment windows
- App Service: B1 insufficient if 100+ concurrent users

**Mitigation:**
- Upgrade Azure SQL to Standard S2 (50 DTUs) — **~$150/month**
- Upgrade App Service to S1 (1 core, 1.75GB, auto-scale) — **~$70/month**
- Enable connection pooling (already default in EF Core)
- Add Redis cache for frequently accessed data (role-skill mappings) — **~$15/month**

**Total 10x Cost: ~$300-400/month**

### 9.3 100x Scale (5,000 users - Future SaaS)

**Bottlenecks:**
- Single database becomes constraint (need read replicas or sharding)
- Single App Service instance insufficient (need horizontal scaling)

**Mitigation:**
- Horizontal scaling: Scale out App Service to 3-5 instances (auto-scale rules)
- Database: Standard S6-S7 (200-800 DTUs) or Premium tier with read replicas
- Introduce caching layer (Redis) for read-heavy operations
- Consider CDN for static assets (already included with Static Web Apps)

**Defer to Phase 3** (SaaS multi-tenancy requires architectural changes: database-per-tenant or tenant-id partitioning)

---

## 10. Monitoring and Observability

### 10.1 Application Insights

**Metrics:**
- Request rate, response time, failure rate (per endpoint)
- Dependency calls (SQL queries, external APIs)
- Exception tracking (server-side errors)

**Custom Metrics:**
- Assessment submission rate (track completion %)
- Heat map render time (performance monitoring)
- Gap analysis query duration (optimize if >2s)

**Alerts:**
- HTTP 500 rate > 5% (immediate alert)
- Average response time > 3s (warning)
- SQL connection errors (immediate alert)

### 10.2 Logging

**Log Levels:**
- Info: Assessment submissions, cycle creation, user actions
- Warning: Validation failures, authorization denials
- Error: Exceptions, external API failures

**Structured Logging:** Serilog with structured JSON output to Application Insights

**PII Redaction:** Scrub employee names/emails from logs (log EmployeeId only)

### 10.3 Health Checks

**Endpoints:**
- `/health/live` (liveness: app is running)
- `/health/ready` (readiness: database connection healthy)

**Monitoring:** Azure Monitor pings health endpoints every 30 seconds

---

## 11. Disaster Recovery and Backup

### 11.1 Database Backups

**Azure SQL Automated Backups:**
- Full backup: Weekly
- Differential backup: Every 12 hours
- Transaction log backup: Every 5-10 minutes
- Retention: 7 days (Basic tier), 35 days (Standard tier)

**Point-in-Time Restore:** Recover to any point in last 7 days

### 11.2 Application Recovery

**App Service:**
- Deployment slots enable instant rollback to previous version
- Source code in Git (full version history)
- Docker images in Azure Container Registry (tagged by build ID)

**Recovery Time Objective (RTO):** <1 hour (redeploy from backup)  
**Recovery Point Objective (RPO):** <10 minutes (SQL log backup frequency)

---

## 12. Testing Strategy

### 12.1 Unit Tests
- Service layer tests (business logic)
- Repository tests (EF Core in-memory DB)
- Validation tests (FluentValidation rules)

### 12.2 Integration Tests
- API endpoint tests (WebApplicationFactory)
- Database integration tests (test database)
- Azure AD auth tests (mock JWT tokens)

### 12.3 End-to-End Tests
- Playwright or Selenium for React frontend
- Critical user journeys: login → self-assess → submit → manager assess → view report

### 12.4 Performance Tests
- Load test: 100 concurrent users submitting assessments (JMeter or Azure Load Testing)
- Target: <2s page load, <5s heat map render, <1s API response

---

## 13. Deployment Process

### 13.1 Build Pipeline
```
1. Trigger: Commit to main branch
2. Build Backend: dotnet build, dotnet test
3. Build Frontend: npm install, npm run build, npm test
4. Create Docker image: Dockerfile for .NET API
5. Push image to Azure Container Registry
6. Deploy to Test/Staging slot
7. Run smoke tests on staging
8. Manual approval gate (for production)
9. Swap staging → production (blue-green deployment)
```

### 13.2 Database Migrations
- Entity Framework Core Migrations
- Migrations applied automatically on app startup (dev/test)
- Migrations applied manually in production (via Azure CLI or migration script)

---

## 14. Open Risks and Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Azure AD integration complexity (MFA, conditional access policies) | Delays pilot launch | Engage IT/Identity team early, test in dev environment |
| Heat map performance degrades with 50×50 matrix | Poor user experience | Implement client-side pagination or virtualization (react-window) |
| Skill framework definition delays (analysis paralysis) | Delays data model, development start | Time-box to 1 week, start with 10-15 skills only |
| Database connection pool exhaustion during assessment window | App failures, timeouts | Monitor connection pool usage, increase max pool size or upgrade SQL tier |
| Cost overruns (Azure SQL, App Service) | Budget exceeded | Monitor costs weekly via Azure Cost Management, set budget alerts |

---

## 15. Future Architecture Evolution

### Phase 2 (Full Rollout: 500 users)
- Upgrade Azure SQL to Standard tier
- Enable auto-scaling on App Service
- Add Redis cache for read-heavy data
- Implement team-level and org-level aggregations

### Phase 3 (SaaS Multi-Tenancy)
- Multi-tenant data model (tenant_id in all tables)
- Database-per-tenant or schema-per-tenant isolation
- Custom subdomain or domain routing (tenant1.skillsapp.com)
- Tenant-specific branding and configuration

---

## 16. Decision Log

| Decision | Rationale | Trade-Off |
|----------|-----------|-----------|
| Monolith over microservices | 3-month timeline, small team, pilot scale | Less flexible scaling, but faster to build |
| Azure SQL over PostgreSQL | Azure-native integration, TDE by default, managed service | Higher cost, vendor lock-in |
| App Service over Kubernetes | Simpler management, sufficient for 500 users | Less control, may need K8s for multi-tenancy later |
| No caching in V1 | Simplicity, low traffic during pilot | May need Redis at 10x scale |
| Azure AD SSO only (no username/password) | Simpler auth, no password storage risk | Employees must have Azure AD accounts |

---

**END OF SYSTEM ARCHITECTURE DOCUMENT**
