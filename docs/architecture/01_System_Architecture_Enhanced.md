# System Architecture Document (MVP)
## Skills Central - Skills Assessment Platform

**Initiative:** SKILL-CENTRAL-001  
**Version:** 2.0 (MVP)  
**Date:** February 11, 2026  
**Status:** MVP DESIGN - 8-Week Pilot Focused

---

## 1. Executive Summary

**Vision:** Build an enterprise skills assessment platform that enables accurate skill gap identification and manager-led development planning. MVP focuses on core workflows: self-assessment, manager review, and role-based skill tracking.

**MVP Positioning (Phase 1):**
- **Core Features:** Self-assessment, manager review, real-time collaboration, role-based skills
- **Target Users:** 9 pilot users (5 employees, 3 managers, 1 HR)
- **Timeline:** 6 weeks
- **Database:** 8 core tables with role-skill mapping and manager hierarchy

**Key Features (MVP):**

| Feature | Scope | Status |
|---------|-------|--------|
| Self-Assessment | Rating skills 1-10 (configurable), confidence levels | ✅ MVP |
| Manager Review | Review employee assessments, provide ratings/feedback | ✅ MVP |
| Role-Based Skills | Employees assess against specific roles with target levels | ✅ MVP |
| Real-Time Collaboration | Live presence, comments, typing indicators (SignalR) | ✅ MVP |
| Dashboards | Employee & manager dashboards with gap analysis | ✅ MVP |
| Notifications | Key event alerts (assessment submitted, review ready) | ✅ MVP |
| Mobile Support | Responsive design, core functionality on all devices | ✅ MVP |
| Role-Based Access | Employee, Manager, HR, Admin roles with permissions | ✅ MVP |
| AI Learning Paths | Deferred to Phase 2 | 🔄 Future |
| Social Features | Endorsements, mentoring, leaderboards | 🔄 Future |
| Gamification | Badges, achievements, points | 🔄 Future |

---

## 2. MVP Architecture Principles

### 1. **Focused on Assessment Workflow**
- **Role-based assessments:** Employees select role to assess against
- **Configurable rating scale:** 1-10 (default 5, configurable per skill)
- **Target levels by role:** Manager sees expected proficiency for role
- **Real-time gap calculation:** Automatic comparison to target
- **Manager context:** DirectManager and CoManager have clear access control

### 2. **Real-Time Collaboration**
- **Live presence:** Green indicator shows when manager is viewing
- **Comments & feedback:** Real-time updates without page refresh
- **Typing indicators:** "Manager is adding comments..."
- **Status notifications:** Assessment state changes broadcast instantly
- **SignalR:** WebSocket-based, auto-reconnect on disconnect

### 3. **Simple, Reliable Infrastructure**
- **REST API only:** No GraphQL complexity in MVP
- **Monolithic backend:** Single ASP.NET Core service
- **Minimal tables:** 8 core tables, optimized for assessment workflow
- **Standard patterns:** Azure SQL, Entity Framework, JWT auth
- **Proven technology:** No experimental frameworks

### 4. **Role-Based Access Control**
- **4 Roles:** Employee, Manager, HR, Admin
- **Manager Hierarchy:** DirectManager and CoManager per employee
- **Permission Boundaries:** Managers see only direct reports' assessments
- **Audit Trail:** All actions logged with user, timestamp, old/new values
- **Soft Deletes:** Never hard-delete data (GDPR compliance)

---

## 3. System Context

### 3.1 User Personas (MVP Pilot)

| Persona | Count | Primary Goals |
|---------|-------|------------------|
| **Employee** | 5 | Complete self-assessment, understand skill gaps, get feedback |
| **Manager** | 3 | Review team assessments, provide accurate ratings, plan development |
| **HR (Talent Manager)** | 1 | Manage skills catalog, oversee completion, export reports |

### 3.2 External Systems & Integrations

```
┌──────────────────────────────────────────────────────────┐
│              Skills Central Platform (MVP)                │
│                                                          │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐        │
│  │ Assessment │  │Notifications│  │Real-Time   │        │
│  │  Module    │  │  Module     │  │ Collab     │        │
│  └────────────┘  └────────────┘  └────────────┘        │
│         │               │               │                │
│         └───────────────┴───────────────┘                │
│              Application Service Layer                   │
└──────────────────────────────────────────────────────────┘
          │                 │                │
          ▼                 ▼                ▼
     ┌────────┐      ┌──────────┐     ┌──────────┐
     │ Azure  │      │Azure SQL │     │Application
     │ AD B2C │      │ Database │     │Insights
     │  SSO   │      │          │     │
     └────────┘      └──────────┘     └──────────┘
```

**Integration Points:**

1. **Azure Active Directory B2C (AAD B2C)**
   - Purpose: SSO authentication, user provisioning
   - Protocol: OAuth 2.0 / OpenID Connect
   - Data: User profile, org hierarchy, manager relationships

2. **Azure Application Insights**
   - Purpose: Telemetry, performance monitoring, alerts
   - Protocol: SDK instrumentation
   - Data: Events, metrics, exceptions

**Phase 2 Integrations (Deferred):**
- LinkedIn Learning API (course recommendations)
- Slack/Teams API (notifications)
- Azure OpenAI (learning paths)

---

## 4. Component Architecture

### 4.1 High-Level Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                      Client Tier                             │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  React 18 SPA (TypeScript + Material-UI)             │   │
│  │  - SignalR client (WebSocket)                         │   │
│  │  - React Query for REST APIs                          │   │
│  │  - Service Worker for offline support                 │   │
│  │  - IndexedDB for local caching                        │   │
│  └──────────────────────────────────────────────────────┘   │
│         │                     │                              │
│         │ REST                │ SignalR                      │
│         ▼                     ▼                              │
└──────────────────────────────────────────────────────────────┘
          │                     │
          ▼                     ▼
┌──────────────────────────────────────────────────────────────┐
│                   Application Tier (MVP)                     │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  ASP.NET Core 8 Web API (Azure App Service)          │   │
│  │                                                       │   │
│  │  ┌──────────────┐  ┌──────────────┐                 │   │
│  │  │  REST API    │  │  SignalR     │                 │   │
│  │  │  Controllers │  │  Hubs        │                 │   │
│  │  │  (/api/v1)   │  │ (real-time)  │                 │   │
│  │  └──────────────┘  └──────────────┘                 │   │
│  │         │                 │                          │   │
│  │  ┌──────────────────────────────────────┐           │   │
│  │  │     Application Services             │           │   │
│  │  │  - AssessmentService                 │           │   │
│  │  │  - ManagerReviewService              │           │   │
│  │  │  - NotificationService               │           │   │
│  │  │  - SkillGapService                   │           │   │
│  │  └──────────────────────────────────────┘           │   │
│  │         │                                            │   │
│  │  ┌──────────────────────────────────────┐           │   │
│  │  │  Infrastructure Services              │           │   │
│  │  │  - Azure AD Authentication           │           │   │
│  │  │  - RBAC Authorization               │           │   │
│  │  │  - Caching (In-memory + Redis)      │           │   │
│  │  │  - Background Jobs (Hangfire)        │           │   │
│  │  └──────────────────────────────────────┘           │   │
│  └──────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────┘
          │                     │
          ▼                     ▼
┌──────────────────────────────────────────────────────────────┐
│                      Data Tier (MVP)                         │
│  ┌──────────────────┐              ┌──────────────────┐     │
│  │  Azure SQL       │              │  Application     │     │
│  │  Database        │              │  Insights        │     │
│  │  (8 tables)      │              │  (Monitoring)    │     │
│  │  - Assessments   │              │                  │     │
│  │  - Users, Teams  │              │                  │     │
│  │  - Skills, Roles │              │                  │     │
│  └──────────────────┘              └──────────────────┘     │
└──────────────────────────────────────────────────────────────┘
```

### 4.2 Module Breakdown

#### Assessment Module
**Responsibilities:**
- Self-assessment workflow (employee rates skills)
- Role-based skill selection (skills mapped to roles via RoleSkills)
- Configurable rating scale (1-RatingScaleMax, max 10)
- Gap calculation (SelfRating - RoleSkill.TargetLevel)
- Assessment status management

**Key Components:**
- AssessmentService
- SkillGapService
- AssessmentRepository
- GapAnalyzer

**Domain Events:**
- AssessmentCreated
- AssessmentSaved (auto-save)
- AssessmentSubmitted
- ManagerReviewCompleted

#### Manager Review Module
**Responsibilities:**
- Review employee assessments
- Provide manager ratings (per skill)
- Submit feedback and comments
- Track review SLA (<3 business days)

**Key Components:**
- ManagerReviewService
- ReviewRepository
- SLATracking

**Domain Events:**
- ReviewStarted
- ReviewSkillRated
- ReviewSubmitted

#### Notification Module
**Responsibilities:**
- Send notifications for key events
- Manage notification preferences
- In-app notification panel
- Email notifications (async background job)

**Key Components:**
- NotificationService
- NotificationHub (SignalR)
- EmailService (background job)

#### Real-Time Collaboration Module
**Responsibilities:**
- User presence (online/offline)
- Live comments on assessments
- Typing indicators
- Status updates broadcast

**Key Components:**
- AssessmentHub (SignalR)
- NotificationHub (SignalR)
- PresenceService

---

## 5. Data Flow Diagrams (MVP)

### 5.1 Role-Based Assessment Workflow

```
Employee                    Backend            Manager
   │                          │                    │
   │─Select Role────────────▶ │                    │
   │                          │ Fetch RoleSkills   │
   │                          │ (target levels)    │
   │                          │                    │
   │◀─Assessment Created─────│                    │
   │ (with Role & Skills)     │                    │
   │                          │                    │
   │─Rate Skills (1-Max)─────▶│                    │
   │ (auto-save every 30s)    │ Calc Gap           │
   │                          │ (Self-Target)      │
   │                          │                    │
   │─Submit Assessment───────▶│                    │
   │                          │ Status: Submitted  │
   │                          │                    │
   │                          │────Notify Mgr─────▶│ (SignalR)
   │                          │ "Review Pending"   │
   │                          │                    │
   │                          │◀──Start Review──── │
   │                          │ (click assessment) │
   │                          │                    │
   │ (read-only view)         │─Provider Rating───▶│ (per-skill)
   │                          │ (1-RatingScaleMax) │
   │                          │─Provider Comments─▶│
   │                          │                    │
   │                          │◀──Submit Review─── │
   │                          │ Status: Reviewed   │
   │                          │                    │
   │◀─Notify: Review Ready───│                    │
   │ (SignalR)                │                    │
```

### 5.2 Real-Time Collaboration Flow

```
Employee Assessment         SignalR Hub          Manager
   │                           │                     │
   │─Join Assessment─────────▶ │                     │
   │                           │─User Joined─────────▶│ (presence)
   │                           │                     │
   │─Rate Skill: React 4───────▶│                     │
   │                           │─RatingUpdated──────▶│ (live update)
   │                           │                     │
   │                           │◀─Manager joined─────│
   │◀─User Joined─────────────│                     │
   │ (you see manager online)  │                     │
   │                           │                     │
   │                           │◀─Add Comment────────│
   │◀─Comment Added────────────│ "Great progress!"   │
   │ (toast notification)      │                     │
   │                           │                     │
   │─Submit Assessment────────▶│                     │
   │                           │─Submitted─────────▶│ (refresh review)
```

---

## 6. Security Architecture (MVP)

### 6.1 Multi-Layer Security

```
┌────────────────────────────────────────────────────┐
│            Layer 1: Network                         │
│  - Azure App Service IP filtering                 │
│  - Rate limiting (100 req/min per user)            │
└────────────────────────────────────────────────────┘
                        │
                        ▼
┌────────────────────────────────────────────────────┐
│            Layer 2: Authentication                 │
│  - Azure AD B2C OAuth 2.0 / OpenID Connect         │
│  - JWT tokens (1-hour access, 7-day refresh)      │
│  - MFA enforced for Admin role                     │
│  - Session management with secure cookies         │
└────────────────────────────────────────────────────┘
                        │
                        ▼
┌────────────────────────────────────────────────────┐
│            Layer 3: Authorization                  │
│  - RBAC (Employee, Manager, HR, Admin)             │
│  - Policy-based: CanEditOwnAssessment              │
│  - Manager hierarchy: can only see direct reports  │
│  - Attribute-based: DirectManager or CoManager     │
└────────────────────────────────────────────────────┘
                        │
                        ▼
┌────────────────────────────────────────────────────┐
│            Layer 4: Data Protection                │
│  - Encryption at rest: TDE on Azure SQL            │
│  - Encryption in transit: TLS 1.2+                │
│  - Soft deletes: IsDeleted flag (never hard delete)│
│  - PII handling: Minimal data collection           │
└────────────────────────────────────────────────────┘
                        │
                        ▼
┌────────────────────────────────────────────────────┐
│            Layer 5: Audit & Monitoring             │
│  - All actions logged with user, timestamp, IP     │
│  - AuditLog table: old/new values for compliance   │
│  - Application Insights: anomaly detection         │
│  - GDPR: Data export and deletion on request       │
└────────────────────────────────────────────────────┘
```

### 6.2 API Security

**REST Security:**
- Rate limiting per endpoint (100 req/min per user)
- Input validation (FluentValidation)
- SQL injection prevention (parameterized queries, EF Core)
- XSS prevention (output encoding, Content Security Policy)
- CSRF tokens on state-changing operations

**SignalR Security:**
- JWT authentication required for WebSocket connection
- Per-connection authorization (only receive own data)
- Message size limits (prevent DoS)
- Connection rate limiting (max 1 connection/user)

---

## 7. Infrastructure Architecture (Azure)

### 7.1 Resource Topology

```
┌──────────────────────────────────────────────────────┐
│      Azure Resource Group: rg-skills-central-mvp     │
│                                                      │
│  ┌───────────────────────────────────────────────┐  │
│  │  Azure App Service Plan (S1)                  │  │
│  │  - Frontend: React 18 SPA                     │  │
│  │  - Backend: ASP.NET Core 8 API                │  │
│  │  - Auto-scaling: 1-4 instances (CPU > 70%)    │  │
│  │  - Staging slot for blue-green deployment    │  │
│  └───────────────────────────────────────────────┘  │
│         │                    │                       │
│         ▼                    ▼                       │
│  ┌───────────────────┐  ┌──────────────────────┐   │
│  │ Azure SQL DB      │  │ Application Insights │   │
│  │ (Standard S1)     │  │ (Monitoring)         │   │
│  │ - 20 DTU          │  │                      │   │
│  │ - 250 GB storage  │  │ - Real-time metrics  │   │
│  │ - Geo-replicated  │  │ - Smart alerts       │   │
│  │   backups         │  │ - 90-day retention   │   │
│  └───────────────────┘  └──────────────────────┘   │
│                                                      │
│  ┌───────────────────────────────────────────────┐  │
│  │ Azure Key Vault                               │  │
│  │ - Connection strings                          │  │
│  │ - JWT signing key                             │  │
│  │ - Azure AD B2C credentials                    │  │
│  └───────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────┘
```

### 7.2 Cost Analysis (MVP)

| Resource | Monthly | Notes |
|----------|---------|-------|
| **App Service (S1)** | $75 | Shared frontend + backend, auto-scaling |
| **Azure SQL (S1)** | $30 | 20 DTU, 250 GB storage |
| **Application Insights** | $10 | Monitoring, 90-day retention |
| **Blob Storage** | $5 | ~10 GB estimated (future: certificates) |
| **Azure DevOps** | $0 | Free for <6 users |
| **TOTAL Monthly** | **$120** | |
| **6-Week Pilot Cost** | **$170** | Prorated |

---

## 8. Scalability & Performance

### 8.1 Performance Targets (MVP)

| Metric | Target | Measurement |
|--------|--------|-------------|
| Page load (initial) | < 2 seconds | Lighthouse score > 80 |
| Page load (cached) | < 500ms | Service Worker enabled |
| API response (p95) | < 200ms | Application Insights |
| SignalR latency | < 100ms | Real-time feel |
| Database query (p95) | < 50ms | Indexed queries only |

### 8.2 Scalability Approach

**Horizontal Scaling:**
- App Service: Auto-scale 1-4 instances (CPU > 70%)
- SignalR: Sticky sessions for MVP (revisit at scale)
- SQL Database: Read replicas for reporting (Phase 2)

**Caching Strategy:**
- L1: In-memory cache (per instance, 5-minute TTL)
- L2: Redis (optional future upgrade)
- What to cache: Skills, Roles, RoleSkills (rarely change)
- What NOT to cache: Assessments, reviews (must be real-time)

### 8.3 Database Indexes (MVP)

```sql
CREATE INDEX IX_Assessment_UserId_RoleId_Status ON Assessments(UserId, RoleId, Status);
CREATE INDEX IX_AssessmentSkill_AssessmentId ON AssessmentSkills(AssessmentId);
CREATE INDEX IX_ManagerReviewSkill_ReviewId ON ManagerReviewSkills(ReviewId);
CREATE INDEX IX_Notification_UserId_IsRead ON Notifications(UserId, IsRead);
CREATE INDEX IX_AuditLog_CreatedAt ON AuditLogs(CreatedAt);
CREATE INDEX IX_RoleSkills_RoleId_SkillId ON RoleSkills(RoleId, SkillId);
CREATE INDEX IX_UserRoles_UserId_RoleId ON UserRoles(UserId, RoleId);
```

---

## 9. Monitoring & Observability (MVP)

### 9.1 Application Insights Metrics

```csharp
// Business metrics
_telemetryClient.TrackMetric("AssessmentCompletionRate", completionRate);
_telemetryClient.TrackMetric("AverageSkillGap", averageGap);
_telemetryClient.TrackMetric("ManagerReviewSLA_Days", daysSinceSubmission);

// Technical metrics
_telemetryClient.TrackMetric("SignalRActiveConnections", connectionCount);
_telemetryClient.TrackMetric("DatabaseQueryTime", queryTime);
```

### 9.2 Alerting Rules

| Alert | Condition | Action |
|-------|-----------|--------|
| High error rate | > 5% errors in 5 min | Email ops team |
| Slow API response | p95 > 500ms for 10 min | Slack alert |
| Low assessment completion | < 50% completion 3 days before deadline | Email admin |
| SignalR connection failures | > 10% failures in 5 min | Page on-call |
| Database CPU spike | > 80% for 15 min | Auto-scale SQL tier |

---

## 10. Deployment Strategy

### 10.1 CI/CD Pipeline (Azure DevOps)

**Build Stage:**
- Restore dependencies (npm, dotnet)
- Run unit tests (Jest, xUnit)
- Run E2E tests (Playwright - smoke tests only for MVP)
- Build packages

**Deploy Staging:**
- Deploy to staging slot
- Run smoke tests
- Monitor for 5 minutes

**Deploy Production:**
- Blue-green deployment (swap slots)
- Zero-downtime guarantee
- Auto-rollback if health checks fail

### 10.2 Release Schedule (MVP)

- **Daily builds** from `develop` branch → Staging
- **Weekly releases** from `main` branch → Production
- **Manual approval** required for production deployment

---

## 11. Disaster Recovery & Business Continuity

### 11.1 Backup Strategy

| Resource | Frequency | Retention | RPO | RTO |
|----------|-----------|-----------|-----|-----|
| Azure SQL | Automated | 7 days | 10 min | 1 hour |
| Application code | Git (main) | Forever | 0 | 5 min (redeploy) |

### 11.2 High Availability

- App Service: Minimum 2 instances
- SQL Database: Geo-replicated backups (manual failover)
- Health checks: Every 30 seconds
- Target: 99% uptime (7.2 hours downtime/month allowed for MVP)

---

## 12. Technology Stack (MVP)

| Layer | Technology | Justification |
|-------|-----------|---------------|
| **Frontend** | React 18 + TypeScript | Type-safe, modern hooks, strong ecosystem |
| **UI Library** | Material-UI v5 | Pre-built accessible components, theming |
| **State Management** | React Query | Server state management, caching |
| **Forms** | React Hook Form + Yup | Lightweight validation |
| **Real-Time** | SignalR (@microsoft/signalr) | WebSocket + auto-fallback |
| **Backend** | ASP.NET Core 8 | High performance, async/await, cross-platform |
| **ORM** | Entity Framework Core 8 | LINQ queries, migrations, change tracking |
| **Background Jobs** | Hangfire (optional) | Email notifications, retry logic |
| **Database** | Azure SQL Database | Mature, ACID transactions, TDE |
| **Auth** | Azure AD B2C | Enterprise SSO, managed service |
| **Monitoring** | Application Insights | Real-time metrics, smart alerts |
| **CI/CD** | Azure DevOps Pipelines | GitHub integration, YAML pipelines |

---

## 13. Risk Assessment & Mitigation

| Risk | Probability | Impact | Mitigation |
|------|-----------|--------|------------|
| **SignalR scaling issues** | Medium | Medium | Load test with 50 users, implement sticky sessions |
| **Database connection limits** | Low | High | Monitor DTU usage, set connection pool limits |
| **Manager review bottleneck** | Medium | Medium | SLA alerts <3 days, escalation workflow |
| **Low pilot user engagement** | Medium | High | Weekly check-ins, executive sponsor visibility |
| **Performance degradation** | Low | High | Load testing before launch, APM monitoring |
| **GDPR compliance gaps** | Low | High | Legal review, data deletion API, audit logs |

---

## 14. Success Metrics (MVP Pilot)

### Primary KPIs

1. **Assessment Completion Rate:** >90% (target: 9/9 users complete)
2. **Manager Review Turnaround:** <3 business days average
3. **System Uptime:** 99% (max 7.2 hours downtime)
4. **User Satisfaction:** >4.0/5 average rating (post-pilot survey)
5. **API Performance:** p95 <200ms response time

### Go/No-Go Decision

**GO to Phase 2 if:**
- ≥4 of 5 primary KPIs met
- User satisfaction ≥4.0/5
- Zero critical P0 bugs in final week
- Product Owner approval

---

## 15. Phase 2 Roadmap (Post-MVP)

**If MVP meets success criteria:**

### Phase 2A: Social & Engagement (Weeks 7-8)
- Endorsement system
- Activity feed
- Badge/achievement system

### Phase 2B: AI & Learning (Weeks 9-10)
- Azure OpenAI integration
- Learning path generation
- Course recommendations

### Phase 2C: Advanced Features (Weeks 11+)
- GraphQL API
- Mentoring marketplace
- Advanced analytics (heatmaps)
- Custom reporting

---

**Document Version:** 2.0 (MVP)  
**Status:** FINAL - Aligned with MVP Scope  
**Date:** February 11, 2026

---

**END OF SYSTEM ARCHITECTURE DOCUMENT (MVP)**
