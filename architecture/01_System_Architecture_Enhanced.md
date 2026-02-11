# System Architecture Document (Enhanced)
## Skills Central - Next-Generation Skills Platform

**Initiative:** SKILL-CENTRAL-001  
**Version:** 2.0 (Enhanced)  
**Date:** February 10, 2026  
**Status:** ENHANCED DESIGN - Surpasses Competitor Capabilities

---

## 1. Executive Summary

**Vision:** Build the most intelligent, collaborative, and engaging skills platform in the market. Go beyond traditional assessment tools to create a continuous learning ecosystem with AI-powered insights, real-time collaboration, and social learning features.

**Competitive Positioning:**
- **Competitor:** Static assessment tool with basic reporting
- **Skills Central:** Dynamic learning platform with AI, social features, gamification

**Key Innovations:**

| Feature | Competitor | Skills Central Enhanced |
|---------|-----------|------------------------|
| Assessment | Form-based, batch processing | Real-time collaborative, conversational UI |
| Analytics | Static reports, manual export | Live dashboards, predictive analytics, AI insights |
| Learning | None | AI-generated learning paths, course recommendations |
| Social | None | Peer endorsements, mentoring, skill marketplace |
| Engagement | Basic progress tracking | Gamification, badges, streaks, celebrations |
| Architecture | Traditional 3-tier | Event-driven, real-time, AI-ready |
| API | REST only | GraphQL + REST + SignalR (real-time) |
| Intelligence | Business rules only | Azure Cognitive Services + ML models |

**Architecture Approach:**
- **Modular Monolith:** Domain-driven design with 5 bounded contexts (Assessment, Learning, Social, Analytics, Administration)
- **Event-Driven:** All actions publish domain events for analytics, notifications, AI training
- **Real-Time First:** SignalR WebSocket connections for live collaboration
- **AI-Powered:** Azure Cognitive Services for recommendations, predictions
- **API-First:** GraphQL for flexible queries, REST for CRUD, SignalR for streaming

---

## 2. Enhanced Architecture Principles

### 1. **User Experience Excellence**
- **Sub-100ms responsiveness:** Real-time UI updates via SignalR
- **Accessibility-first:** WCAG 2.1 AAA compliance (beyond competitor's AA)
- **Progressive enhancement:** Works offline with Service Worker
- **Delightful interactions:** Micro-animations, haptic feedback, celebration moments
- **Dark mode:** System-aware theme switching
- **Mobile-optimized:** Touch gestures, native app feel

**Implementation:**
```typescript
// Real-time collaboration example
signalR.on('ManagerCommentAdded', (skillId, comment) => {
  showToast(`Your manager commented on ${skillId}`, { type: 'info' });
  updateSkillCard(skillId, comment);
});
```

### 2. **Intelligent by Default**
- **AI skill recommendations:** "Based on your role, consider learning TypeScript"
- **Predictive gap analysis:** "3 employees at risk of falling behind in React"
- **Smart learning paths:** Personalized course sequences based on gap analysis
- **Natural language interface:** "Show me all Senior Engineers below target in C#"
- **Automated insights:** Weekly email: "Team's average gap in DevOps decreased by 15%"

**Implementation:**
- Azure Cognitive Services Text Analytics for NL queries
- Azure ML for skill gap prediction models
- Recommendation engine using collaborative filtering

### 3. **Social and Collaborative**
- **Real-time co-presence:** See who's online, what assessments they're completing
- **Peer endorsements:** "Alice endorsed you for React"
- **Skill mentoring:** Connect employees with experts for 1-on-1 guidance
- **Knowledge sharing:** Tips and tricks library for each skill
- **Team matching:** AI suggests project teams based on complementary skills

**Implementation:**
```csharp
// Domain event for social features
public class SkillMasteredEvent : IDomainEvent {
    public int UserId { get; set; }
    public int SkillId { get; set; }
    public DateTime MasteredAt { get; set; }
}

// Event handler creates mentoring opportunity
public class SkillMasteredEventHandler : IEventHandler<SkillMasteredEvent> {
    public async Task Handle(SkillMasteredEvent evt) {
        await _mentoringService.CreateMentoringOpportunity(evt.UserId, evt.SkillId);
        await _notificationService.NotifyPotentialMentees(evt.SkillId, evt.UserId);
    }
}
```

### 4. **Gamified Engagement**
- **Achievement badges:** "Early Bird" (submitted first week), "Perfectionist" (all 4s and 5s)
- **Progress streaks:** "5-day assessment streak!"
- **Leaderboards:** Optional, anonymous, skill-specific ("Top 10 React experts")
- **Celebration moments:** Confetti animation when assessment submitted
- **Level progression:** Bronze → Silver → Gold tier based on skill mastery

**Implementation:**
- Badge engine with trigger rules
- Leaderboard service with Redis caching
- Animation library (Lottie for confetti)

### 5. **Event-Driven Architecture**
- **Domain events:** Every action publishes event (AssessmentSubmitted, SkillEndorsed, GapClosed)
- **Async processing:** Background jobs for analytics, emails, ML training
- **Audit trail:** Complete history for compliance, rollback
- **Loose coupling:** Modules communicate via events, not direct calls

**Implementation:**
```csharp
// Event bus pattern
public interface IEventBus {
    Task PublishAsync<T>(T domainEvent) where T : IDomainEvent;
    void Subscribe<T>(Func<T, Task> handler) where T : IDomainEvent;
}

// Example usage
await _eventBus.PublishAsync(new AssessmentSubmittedEvent {
    UserId = userId,
    CycleId = cycleId,
    SubmittedAt = DateTime.UtcNow
});
```

### 6. **API-First Design**
- **GraphQL:** Complex queries, flexible data fetching, single endpoint
- **REST:** Simple CRUD, cacheable, familiar to mobile developers
- **SignalR:** Real-time updates, push notifications, live collaboration
- **Versioned:** v1, v2 in URL path, backwards compatible
- **Documented:** OpenAPI (Swagger) + GraphQL Playground

---

## 3. System Context

### 3.1 Enhanced User Personas

| Persona | Count (Pilot) | Primary Goals | Enhanced Features |
|---------|---------------|---------------|-------------------|
| **Employee** | 10-50 | Complete assessments, close gaps | AI learning paths, peer endorsements, skill marketplace, conversational assessment UI |
| **Manager** | 5-10 | Validate ratings, develop team | Real-time collaboration, predictive team analytics, mentoring facilitation |
| **Admin** | 1-2 | Configure cycles, manage data | AI insights dashboard, bulk ops, A/B testing for engagement |
| **Leadership** | 2-5 | Strategic workforce planning | Predictive analytics, skills portfolio optimization, trend forecasting |
| **Mentor** (new) | 5-20 | Guide skill development | 1-on-1 connections, resource sharing, progress tracking |
| **Learning Partner** (new) | - | Course recommendations | Auto-sync courses from LinkedIn Learning, Pluralsight, Udemy |

### 3.2 External Systems & Integrations

```
┌──────────────────────────────────────────────────────────────┐
│                    Skills Central Platform                    │
│                                                              │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐            │
│  │ Assessment │  │  Learning  │  │   Social   │            │
│  │   Module   │  │   Module   │  │   Module   │            │
│  └────────────┘  └────────────┘  └────────────┘            │
│         │               │               │                   │
│         └───────────────┴───────────────┘                   │
│                    Event Bus                                │
└──────────────────────────────────────────────────────────────┘
         │              │              │              │
         ▼              ▼              ▼              ▼
    ┌────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐
    │ Azure  │   │ Learning │   │  Slack   │   │  Teams   │
    │   AD   │   │Platforms │   │   API    │   │   API    │
    │  SSO   │   │  (APIs)  │   │          │   │          │
    └────────┘   └──────────┘   └──────────┘   └──────────┘
                       │
                 ┌─────┴─────┐
                 ▼           ▼
          LinkedIn    Pluralsight
          Learning      API
```

**Integration Points:**

1. **Azure Active Directory (AAD)**
   - Purpose: SSO authentication, user provisioning
   - Protocol: OAuth 2.0 / OpenID Connect
   - Data: User profile, org hierarchy, manager relationships

2. **LinkedIn Learning API**
   - Purpose: Course recommendations based on skill gaps
   - Protocol: REST API + OAuth
   - Data: Course catalog, completions, user progress

3. **Pluralsight API**
   - Purpose: Technical skill courses
   - Protocol: REST API + API key
   - Data: Skill paths, assessments, video progress

4. **Slack / Microsoft Teams**
   - Purpose: Notifications, assessment reminders
   - Protocol: Webhook / Bot API
   - Data: Channel messages, DMs, reaction events

5. **Azure Cognitive Services**
   - Purpose: AI-powered insights, NL query, sentiment analysis
   - Services: Text Analytics, Recommendations, Custom ML models
   - Data: Assessment text, skill descriptions, user queries

6. **Azure Application Insights**
   - Purpose: Telemetry, performance monitoring, analytics
   - Protocol: SDK instrumentation
   - Data: Events, metrics, traces, exceptions

---

## 4. Component Architecture

### 4.1 High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                        Client Tier                              │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  React 18 SPA (TypeScript + Material-UI)                 │  │
│  │  - Real-time SignalR client (WebSocket)                  │  │
│  │  - Apollo GraphQL client                                 │  │
│  │  - React Query for REST APIs                             │  │
│  │  - Service Worker for offline support                    │  │
│  │  - IndexedDB for local caching                           │  │
│  └──────────────────────────────────────────────────────────┘  │
│         │                     │                     │           │
│         │ GraphQL             │ REST                │ SignalR   │
│         ▼                     ▼                     ▼           │
└─────────────────────────────────────────────────────────────────┘
         │                     │                     │
         ▼                     ▼                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                     Application Tier                            │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  ASP.NET Core 8 Web API (Azure App Service)              │  │
│  │                                                           │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐     │  │
│  │  │  GraphQL    │  │  REST API   │  │  SignalR    │     │  │
│  │  │  Endpoint   │  │  Controllers│  │  Hubs       │     │  │
│  │  │ (Hot Choc.) │  │  (/api/v1)  │  │ (real-time) │     │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘     │  │
│  │         │                 │                 │            │  │
│  │         └─────────────────┴─────────────────┘            │  │
│  │                          │                                │  │
│  │  ┌───────────────────────────────────────────────────┐  │  │
│  │  │        Modular Monolith (Bounded Contexts)        │  │  │
│  │  │                                                    │  │  │
│  │  │  ┌──────────┐  ┌──────────┐  ┌──────────┐       │  │  │
│  │  │  │Assessment│  │ Learning │  │  Social  │       │  │  │
│  │  │  │  Module  │  │  Module  │  │  Module  │       │  │  │
│  │  │  └──────────┘  └──────────┘  └──────────┘       │  │  │
│  │  │  ┌──────────┐  ┌──────────┐                     │  │  │
│  │  │  │Analytics │  │  Admin   │                     │  │  │
│  │  │  │ Module   │  │  Module  │                     │  │  │
│  │  │  └──────────┘  └──────────┘                     │  │  │
│  │  │                                                    │  │  │
│  │  │           Event Bus (In-Memory + Azure)          │  │  │
│  │  └───────────────────────────────────────────────────┘  │  │
│  │                          │                                │  │
│  │  ┌───────────────────────────────────────────────────┐  │  │
│  │  │           Infrastructure Services                  │  │  │
│  │  │  - Azure AD Authentication (JWT validation)        │  │  │
│  │  │  - RBAC Authorization (Policy-based)               │  │  │
│  │  │  - Caching (In-memory + Redis)                     │  │  │
│  │  │  - Background Jobs (Hangfire)                      │  │  │
│  │  │  - AI/ML Service (Azure Cognitive Services)        │  │  │
│  │  └───────────────────────────────────────────────────┘  │  │
│  └──────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
         │                     │                     │
         ▼                     ▼                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                        Data Tier                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │  Azure SQL   │  │  Redis Cache │  │  Azure Blob  │         │
│  │  Database    │  │  (sessions,  │  │  Storage     │         │
│  │  (TDE)       │  │  leaderboard)│  │  (exports)   │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐         │
│  │  Azure       │  │  Azure       │  │  Azure       │         │
│  │  Cognitive   │  │  ML Service  │  │  Event Grid  │         │
│  │  Services    │  │  (predictions)│  │  (pub/sub)   │         │
│  └──────────────┘  └──────────────┘  └──────────────┘         │
└─────────────────────────────────────────────────────────────────┘
```

### 4.2 Module Breakdown (Domain-Driven Design)

#### Assessment Module
**Responsibilities:**
- Self-assessment workflow
- Manager assessment workflow
- Real-time collaborative commenting
- Gap calculation
- Assessment cycle management

**Key Components:**
- AssessmentService
- GapAnalysisService
- CollaborationHub (SignalR)
- AssessmentRepository

**Domain Events:**
- AssessmentStarted
- AssessmentSaved (auto-save)
- AssessmentSubmitted
- ManagerReviewCompleted
- GapIdentified

#### Learning Module (NEW)
**Responsibilities:**
- AI-powered learning path generation
- Course recommendations (LinkedIn Learning, Pluralsight)
- Learning progress tracking
- Skill development plans

**Key Components:**
- LearningPathService (AI-powered)
- CourseRecommendationEngine
- LearningProgressTracker
- IntegrationService (external APIs)

**Domain Events:**
- LearningPathGenerated
- CourseRecommended
- CourseCompleted
- SkillDevelopmentPlanCreated

**AI Model:**
```python
# Simplified learning path generation
def generate_learning_path(user_id, skill_gaps):
    """
    Input: User profile + identified skill gaps
    Output: Ordered list of courses to close gaps
    
    ML Model: Collaborative filtering + content-based recommendations
    Training data: Historical course completions + skill improvements
    """
    user_profile = get_user_profile(user_id)
    similar_users = find_similar_users(user_profile)
    
    recommended_courses = []
    for gap in skill_gaps:
        # What did similar users take to close this gap?
        courses = get_successful_courses_for_gap(similar_users, gap)
        recommended_courses.extend(courses)
    
    return order_by_difficulty(recommended_courses)
```

#### Social Module (NEW)
**Responsibilities:**
- Peer endorsements ("Alice endorsed you for React")
- Mentoring connections
- Skill marketplace (find experts, offer mentoring)
- Activity feed (team achievements)

**Key Components:**
- EndorsementService
- MentoringService
- SkillMarketplaceService
- ActivityFeedService

**Domain Events:**
- SkillEndorsed
- MentoringRequestCreated
- MentoringSessionCompleted
- ExpertiseShared

**Database Tables (new):**
```sql
-- Peer endorsements
CREATE TABLE Endorsements (
    EndorsementId INT IDENTITY PRIMARY KEY,
    FromUserId INT NOT NULL,  -- Who endorsed
    ToUserId INT NOT NULL,    -- Who was endorsed
    SkillId INT NOT NULL,
    Message NVARCHAR(500),
    CreatedAt DATETIME2 DEFAULT GETUTCDATE(),
    CONSTRAINT FK_Endorsements_FromUser FOREIGN KEY (FromUserId) REFERENCES Users(UserId),
    CONSTRAINT FK_Endorsements_ToUser FOREIGN KEY (ToUserId) REFERENCES Users(UserId),
    CONSTRAINT FK_Endorsements_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId)
);

-- Mentoring relationships
CREATE TABLE MentoringConnections (
    ConnectionId INT IDENTITY PRIMARY KEY,
    MentorUserId INT NOT NULL,
    MenteeUserId INT NOT NULL,
    SkillId INT NOT NULL,
    Status NVARCHAR(20) DEFAULT 'Pending',  -- Pending, Active, Completed, Declined
    RequestedAt DATETIME2 DEFAULT GETUTCDATE(),
    AcceptedAt DATETIME2 NULL,
    CompletedAt DATETIME2 NULL,
    CONSTRAINT FK_Mentoring_Mentor FOREIGN KEY (MentorUserId) REFERENCES Users(UserId),
    CONSTRAINT FK_Mentoring_Mentee FOREIGN KEY (MenteeUserId) REFERENCES Users(UserId),
    CONSTRAINT FK_Mentoring_Skill FOREIGN KEY (SkillId) REFERENCES Skills(SkillId)
);
```

#### Analytics Module (ENHANCED)
**Responsibilities:**
- Real-time dashboards (live updates)
- Predictive analytics (gap forecasting, attrition risk)
- Trend analysis (skill growth over time)
- Custom report builder

**Key Components:**
- AnalyticsService (event-driven aggregation)
- PredictiveModelService (Azure ML)
- ReportGeneratorService
- DashboardHub (SignalR for live updates)

**Domain Events:**
- AnalyticsRefreshed
- TrendDetected
- PredictionComputed
- ReportGenerated

**Predictive Models:**
1. **Skill Gap Forecast:** Predict which employees will fall behind in next 6 months
2. **Attrition Risk:** Identify employees at risk based on skill stagnation
3. **Optimal Team Composition:** Recommend team members for projects based on skills

#### Admin Module (ENHANCED)
**Responsibilities:**
- User/role/skill management
- Cycle configuration
- A/B testing (e.g., test gamification vs control)
- Bulk operations

**Key Components:**
- UserManagementService
- SkillManagementService
- CycleManagementService
- ExperimentService (A/B testing)

---

## 5. Data Flow Diagrams (Enhanced)

### 5.1 Real-Time Collaborative Assessment

```
Employee                  SignalR Hub             Manager
   │                          │                      │
   │──────StartAssessment────▶│                      │
   │                          │────UserOnline───────▶│ (real-time notification)
   │                          │                      │
   │─RateSkill("React", 3)───▶│                      │
   │                          │────SkillRated───────▶│ (live update: "John rated React: 3")
   │                          │                      │
   │                          │◀───AddComment────────│
   │◀───CommentAdded─────────│                      │ (toast: "Manager commented on React")
   │                          │                      │
   │─SubmitAssessment────────▶│                      │
   │                          │────Submitted────────▶│ (notification: "John submitted assessment")
   │                          │                      │
   │                          │──▶Event Bus          │
   │                          │   │                  │
   │                          │   └─▶LearningModule  │
   │                          │       (generate path)│
   │◀──LearningPathReady─────│                      │
```

### 5.2 AI-Powered Learning Path Generation

```
Employee            Assessment Module      Learning Module       Azure ML       External APIs
   │                       │                     │                  │                │
   │──SubmitAssessment────▶│                     │                  │                │
   │                       │─AssessmentSubmitted─▶│                  │                │
   │                       │     (event)          │                  │                │
   │                       │                      │─GetSkillGaps────▶│                │
   │                       │                      │                  │                │
   │                       │                      │◀─GapsPrediction──│                │
   │                       │                      │ (React: 1→3)     │                │
   │                       │                      │                  │                │
   │                       │                      │─FindCourses─────────────────────▶│
   │                       │                      │  (LinkedIn API)  │                │
   │                       │                      │◀────Courses──────────────────────│
   │                       │                      │ (3 React courses)│                │
   │                       │                      │                  │                │
   │                       │                      │─OrderByDifficulty│                │
   │                       │                      │                  │                │
   │◀──────────────────────LearningPathCreated───│                  │                │
   │ (email + in-app notification)               │                  │                │
```

### 5.3 Gamification & Achievements

```
Employee          Event Bus        Achievement Engine     Notification Service
   │                  │                    │                      │
   │──Complete────────│                    │                      │
   │  Assessment      │                    │                      │
   │                  │─AssessmentSubmitted│                      │
   │                  │─────────────────▶  │                      │
   │                  │                    │─CheckBadges─────▶   │
   │                  │                    │                      │
   │                  │                    │ (Rules evaluated:    │
   │                  │                    │  - Early Bird?       │
   │                  │                    │  - Perfectionist?)   │
   │                  │                    │                      │
   │                  │                    │──BadgeEarned: "Early Bird"─▶│
   │                  │                    │                      │        │
   │◀─────────────────────────────────────────────────────── Push────────│
   │ (Confetti animation + "You earned Early Bird badge!")               │
```

---

## 6. Security Architecture (Enhanced)

### 6.1 Multi-Layer Security

```
┌─────────────────────────────────────────────────────────────┐
│                    Layer 1: Network                         │
│  - Azure Front Door (WAF, DDoS protection)                  │
│  - Rate limiting (100 req/min per user)                     │
│  - IP whitelisting (optional)                               │
└─────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Layer 2: Authentication                  │
│  - Azure AD OAuth 2.0 / OpenID Connect                      │
│  - JWT tokens (1-hour access, 7-day refresh)                │
│  - MFA enforced for Admin/Leadership roles                  │
│  - Session management with Redis                            │
└─────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Layer 3: Authorization                   │
│  - RBAC (Employee, Manager, Admin, Leadership, Mentor)      │
│  - Policy-based: CanEditOwnAssessment, CanViewDirectReports │
│  - Resource-level: User can only edit own data              │
│  - Attribute-based: Manager can only review direct reports  │
└─────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Layer 4: Data Protection                 │
│  - Encryption at rest: TDE on Azure SQL                     │
│  - Encryption in transit: TLS 1.3                          │
│  - Column-level encryption: PII fields (future)             │
│  - Data masking: Hide email addresses to non-admins         │
└─────────────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    Layer 5: Audit & Monitoring              │
│  - All actions logged with user ID, timestamp, IP           │
│  - Sensitive operations trigger alerts (mass data export)   │
│  - Application Insights for anomaly detection               │
│  - GDPR compliance: Data export and deletion on request     │
└─────────────────────────────────────────────────────────────┘
```

### 6.2 API Security (GraphQL + REST + SignalR)

**GraphQL Security:**
```csharp
// Query cost analysis (prevent expensive queries)
services.AddGraphQLServer()
    .AddQueryType<Query>()
    .AddCostDirective()  // Custom directive
    .AddMaxComplexityRule(1000);  // Limit query complexity

// Example query with cost
type Query {
  users: [User!]! @cost(multiplier: 10)  // Expensive query
  me: User! @cost(multiplier: 1)         // Cheap query
}
```

**REST Security:**
- Rate limiting per endpoint (stricter limits for export, bulk ops)
- Input validation (FluentValidation)
- SQL injection prevention (parameterized queries, EF Core)
- XSS prevention (output encoding)

**SignalR Security:**
- JWT authentication required for WebSocket connection
- Per-connection authorization (can only receive own data)
- Message size limits (prevent DoS)
- Connection rate limiting (max 1 connection/user)

---

## 7. Infrastructure Architecture (Azure)

### 7.1 Resource Topology

```
┌─────────────────────────────────────────────────────────────┐
│              Azure Resource Group: rg-skillscentral         │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Azure Front Door (CDN + WAF)                        │  │
│  │  - Global load balancing                             │  │
│  │  - SSL termination                                   │  │
│  │  - DDoS protection                                   │  │
│  └──────────────────────────────────────────────────────┘  │
│                         │                                   │
│                         ▼                                   │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Azure Static Web Apps (React SPA)                   │  │
│  │  - Auto-deploy from GitHub                           │  │
│  │  - Custom domain: skillscentral.company.com          │  │
│  │  - CDN with edge caching                             │  │
│  └──────────────────────────────────────────────────────┘  │
│                         │                                   │
│                         ▼                                   │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Azure App Service (ASP.NET Core API)                │  │
│  │  - Plan: S1 (production) or B1 (dev/staging)         │  │
│  │  - Auto-scaling: CPU > 70% adds instance             │  │
│  │  - Slots: production, staging, preview               │  │
│  │  - Always On enabled                                 │  │
│  └──────────────────────────────────────────────────────┘  │
│          │              │              │                    │
│          ▼              ▼              ▼                    │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐           │
│  │ Azure SQL  │  │  Redis     │  │  Azure     │           │
│  │ Database   │  │  Cache     │  │  Blob      │           │
│  │ (Standard) │  │  (Basic)   │  │  Storage   │           │
│  └────────────┘  └────────────┘  └────────────┘           │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Azure Cognitive Services                            │  │
│  │  - Text Analytics (sentiment, key phrases)           │  │
│  │  - Personalizer (recommendations)                    │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Azure Machine Learning                              │  │
│  │  - Skill gap prediction model                        │  │
│  │  - Learning path optimization model                  │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Azure Application Insights                          │  │
│  │  - Real-time monitoring                              │  │
│  │  - Custom metrics & events                           │  │
│  │  - Smart alerts                                      │  │
│  └──────────────────────────────────────────────────────┘  │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  Azure Key Vault                                     │  │
│  │  - Connection strings                                │  │
│  │  - API keys (LinkedIn, Pluralsight)                 │  │
│  │  - JWT signing key                                   │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### 7.2 Cost Analysis (Enhanced)

| Resource | Pilot (50 users) | Scale (500 users) | Notes |
|----------|------------------|-------------------|-------|
| **App Service (API)** | B1: $13/mo | S1: $75/mo | Auto-scale to 2 instances at peak |
| **Static Web Apps** | Free | Free | 100 GB bandwidth included |
| **Azure SQL** | Basic: $5/mo | Standard S2: $150/mo | 250 GB storage |
| **Redis Cache** | Basic: $16/mo | Standard: $55/mo | 1 GB cache for sessions, leaderboards |
| **Blob Storage** | $5/mo | $15/mo | Report exports, user uploads |
| **Cognitive Services** | Free tier | $50/mo | Text Analytics: $2.50/1000 calls |
| **Azure ML** | $10/mo | $50/mo | Model hosting + inference |
| **Application Insights** | Free | $25/mo | 5 GB/day included |
| **Azure Front Door** | - | $75/mo | Only for production (500+ users) |
| **TOTAL** | **~$50-75/mo** | **~$495/mo** | Enhanced features add $200-250/mo vs basic |

**Cost Optimizations:**
- Dev/test pricing (30% discount for non-prod environments)
- Reserved instances (1-year commit for 30% discount)
- Spot instances for batch ML training (70% discount)

---

## 8. Scalability & Performance

### 8.1 Performance Targets

| Metric | Target | Measurement |
|--------|--------|-------------|
| Page load (initial) | < 2 seconds | Lighthouse score > 90 |
| Page load (cached) | < 500ms | Service Worker enabled |
| API response (p95) | < 200ms | Application Insights |
| GraphQL query (complex) | < 500ms | Query cost < 1000 |
| SignalR message latency | < 100ms | Real-time feel |
| Database query (p95) | < 50ms | Indexed queries only |
| Heat map render (500 users) | < 3 seconds | Virtualized scrolling |
| AI recommendation | < 2 seconds | Model inference optimized |

### 8.2 Scalability Architecture

**Horizontal Scaling:**
- App Service: Auto-scale from 1 to 4 instances (CPU > 70%)
- SignalR: Azure SignalR Service (sticky sessions not required)
- SQL Database: Read replicas for reporting queries (future)

**Caching Strategy:**
```csharp
public class CacheConfiguration {
    // L1: In-memory cache (per instance)
    private readonly IMemoryCache _memoryCache;
    
    // L2: Distributed cache (Redis, shared across instances)
    private readonly IDistributedCache _distributedCache;
    
    public async Task<T> GetOrSetAsync<T>(string key, Func<Task<T>> factory) {
        // Try L1 first
        if (_memoryCache.TryGetValue(key, out T value))
            return value;
        
        // Try L2
        var cached = await _distributedCache.GetStringAsync(key);
        if (cached != null) {
            value = JsonSerializer.Deserialize<T>(cached);
            _memoryCache.Set(key, value, TimeSpan.FromMinutes(5));
            return value;
        }
        
        // Miss: fetch from source
        value = await factory();
        await _distributedCache.SetStringAsync(key, JsonSerializer.Serialize(value),
            new DistributedCacheEntryOptions { AbsoluteExpirationRelativeToNow = TimeSpan.FromHours(1) });
        _memoryCache.Set(key, value, TimeSpan.FromMinutes(5));
        return value;
    }
}
```

**What to Cache:**
- Skills (rarely change, read-heavy)
- Roles (rarely change)
- Proficiency levels (static)
- User profiles (24-hour TTL)
- Leaderboards (5-minute TTL)
- Course recommendations (1-hour TTL)

**What NOT to Cache:**
- Assessment data (must be real-time)
- Gap analysis (computed on-demand)
- Live collaboration data (SignalR)

### 8.3 Database Performance

**Indexing Strategy (Enhanced):**
```sql
-- Existing indexes
CREATE INDEX IX_Users_AzureAdObjectId ON Users(AzureAdObjectId);
CREATE INDEX IX_SelfAssessments_Cycle_User ON SelfAssessments(CycleId, UserId);

-- NEW: Endorsements query optimization
CREATE INDEX IX_Endorsements_ToUser_Skill ON Endorsements(ToUserId, SkillId);
CREATE STATISTICS ST_Endorsements_ToUser ON Endorsements(ToUserId);

-- NEW: Learning path lookup
CREATE INDEX IX_LearningPaths_User_Status ON LearningPaths(UserId, Status) INCLUDE (CreatedAt);

-- NEW: Real-time activity feed
CREATE INDEX IX_ActivityFeed_Timestamp ON ActivityFeed(CreatedAt DESC) INCLUDE (UserId, EventType);

-- NEW: Mentor matching
CREATE INDEX IX_Users_Skills_Proficiency ON UserSkills(SkillId, ProficiencyLevel) INCLUDE (UserId)
WHERE ProficiencyLevel >= 3;  -- Filtered index for experts only
```

**Query Optimization:**
- Use CTE (Common Table Expressions) for complex gap analysis
- Avoid N+1 queries with EF Core `.Include()`
- Batch operations (insert 100 endorsements in one transaction)
- Read replicas for heavy reporting queries (future)

---

## 9. Monitoring & Observability (Enhanced)

### 9.1 Application Insights Custom Metrics

```csharp
// Business metrics (not just technical)
_telemetryClient.TrackMetric("AssessmentCompletionRate", completionRate);
_telemetryClient.TrackMetric("AverageSkillGap", averageGap);
_telemetryClient.TrackMetric("EndorsementsPerUser", endorsementCount);
_telemetryClient.TrackMetric("LearningPathAdoption", adoptionRate);

// Technical metrics
_telemetryClient.TrackMetric("SignalRActiveConnections", connectionCount);
_telemetryClient.TrackMetric("CacheHitRate", hitRate);
_telemetryClient.TrackMetric("GraphQLQueryCost", queryCost);
```

### 9.2 Alerting Rules

| Alert | Condition | Action |
|-------|-----------|--------|
| High error rate | > 5% errors in 5 min | Email ops team |
| Slow API response | p95 > 500ms for 10 min | Slack alert |
| Low assessment completion | < 50% completion 3 days before deadline | Email admin |
| SignalR connection failures | > 10% failures in 5 min | Page on-call engineer |
| Database CPU spike | > 80% for 15 min | Auto-scale SQL tier |
| Cache miss rate spike | > 50% misses | Investigate cache invalidation |
| AI model latency | > 5 seconds | Fallback to rule-based recommendations |

### 9.3 Real-Time Dashboard (Admin)

Live metrics displayed on admin dashboard:
- Active users (real-time via SignalR)
- Assessments submitted (last hour)
- Average assessment time
- Top 5 skills with highest gaps
- Endorsement velocity (per hour)
- Learning path generation queue
- API response time (p50, p95, p99)
- Cache hit/miss rate

---

## 10. Deployment Strategy

### 10.1 CI/CD Pipeline (Azure DevOps)

```yaml
# azure-pipelines.yml
trigger:
  branches:
    include:
      - main
      - develop

stages:
  - stage: Build
    jobs:
      - job: BuildAPI
        steps:
          - task: DotNetCoreCLI@2
            inputs:
              command: 'build'
              projects: '**/*.csproj'
          - task: DotNetCoreCLI@2
            inputs:
              command: 'test'
              projects: '**/*Tests.csproj'
      
      - job: BuildFrontend
        steps:
          - task: Npm@1
            inputs:
              command: 'install'
          - task: Npm@1
            inputs:
              command: 'run build'
          - task: Npm@1
            inputs:
              command: 'run test'

  - stage: DeployStaging
    condition: and(succeeded(), eq(variables['Build.SourceBranch'], 'refs/heads/develop'))
    jobs:
      - deployment: DeployToStaging
        environment: 'staging'
        strategy:
          runOnce:
            deploy:
              steps:
                - task: AzureWebApp@1
                  inputs:
                    azureSubscription: 'Azure-Prod'
                    appName: 'skillscentral-staging'
                    package: '$(Pipeline.Workspace)/**/*.zip'
                
                - task: RunSmokTests
                  inputs:
                    endpoint: 'https://skillscentral-staging.azurewebsites.net'

  - stage: DeployProduction
    condition: and(succeeded(), eq(variables['Build.SourceBranch'], 'refs/heads/main'))
    jobs:
      - deployment: DeployToProduction
        environment: 'production'
        strategy:
          canary:
            increments: [10, 25, 50, 100]
            deploy:
              steps:
                - task: AzureWebApp@1
                  inputs:
                    azureSubscription: 'Azure-Prod'
                    appName: 'skillscentral-prod'
                    deployToSlotOrASE: true
                    slotName: 'staging'
                
                - task: MonitorCanaryHealth
                  inputs:
                    duration: '5m'
                    errorThreshold: '1%'
                
                - task: AzureAppServiceManage@0
                  inputs:
                    action: 'Swap Slots'
                    sourceSlot: 'staging'
```

### 10.2 Blue-Green Deployment

1. Deploy to staging slot
2. Run smoke tests (authentication, key APIs, SignalR)
3. Monitor staging for 5 minutes (error rate, response time)
4. If healthy: Swap staging → production
5. If issues: Instant rollback (swap back)

**Zero-downtime guarantee:** Swap takes < 5 seconds, no requests dropped

---

## 11. Disaster Recovery & Business Continuity

### 11.1 Backup Strategy

| Resource | Backup Frequency | Retention | RPO | RTO |
|----------|------------------|-----------|-----|-----|
| Azure SQL | Automated daily + transaction logs every 10 min | 35 days (point-in-time restore) | 10 min | 1 hour |
| Redis Cache | None (ephemeral data) | - | - | - |
| Blob Storage | Geo-replicated (LRS → GRS) | - | 0 | 15 min |
| Application code | Git (main branch) | Forever | 0 | 5 min (redeploy) |

**Recovery Procedure:**
1. Detect outage (Application Insights alert)
2. Failover to secondary region (if geo-replicated)
3. Restore SQL database from latest backup
4. Redeploy application from Git
5. Validate core workflows (smoke tests)
6. Communicate to users (status page)

**Target:** RTO = 1 hour, RPO = 10 minutes

### 11.2 High Availability

- App Service: Deploy 2 instances minimum (auto-scale)
- SQL Database: Geo-replication to paired region (future)
- Redis Cache: Premium tier with persistence (future)
- Multi-region deployment (Phase 2 for global teams)

---

## 12. Technology Stack (Enhanced)

| Layer | Technology | Justification |
|-------|-----------|---------------|
| **Frontend** | React 18 + TypeScript | Modern, hooks-based, strong typing |
| **UI Library** | Material-UI v5 | Accessible, themeable, comprehensive |
| **State Management** | React Query + Context API | Server state vs client state separation |
| **Real-Time** | SignalR client (@microsoft/signalr) | WebSocket with auto-fallback |
| **GraphQL Client** | Apollo Client | Caching, optimistic UI, subscriptions |
| **Charts** | Recharts + D3.js | Responsive charts + custom heat map |
| **Animations** | Framer Motion + Lottie | Smooth micro-interactions + confetti |
| **Offline** | Service Worker + IndexedDB | Progressive Web App capabilities |
| **Backend** | ASP.NET Core 8 Web API | High performance, async/await, cross-platform |
| **GraphQL Server** | Hot Chocolate 13 | Schema-first, .NET native, performant |
| **Real-Time** | SignalR (ASP.NET Core) | Built-in, scales with Azure SignalR Service |
| **ORM** | Entity Framework Core 8 | LINQ queries, migrations, change tracking |
| **Background Jobs** | Hangfire | Persistent queues, retry logic, dashboard |
| **Caching** | IMemoryCache + Redis | L1/L2 cache strategy |
| **AI/ML** | Azure Cognitive Services + Azure ML | Managed, scalable, no GPU management |
| **Database** | Azure SQL Database | TDE, auto-scale, geo-replication ready |
| **Blob Storage** | Azure Blob Storage | Report exports, user uploads |
| **Secrets** | Azure Key Vault | Never hardcode secrets |
| **Monitoring** | Application Insights | Real-time metrics, smart alerts |
| **CI/CD** | Azure DevOps Pipelines | GitHub integration, YAML pipelines |

---

## 13. Risk Assessment & Mitigation

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| **Real-time feature complexity delays V1** | HIGH | CRITICAL | Phase real-time: V1 has basic SignalR, V1.1 adds co-presence |
| **AI model training data insufficient** | MEDIUM | HIGH | V1 uses rule-based recommendations, ML in Phase 2 when data > 1000 assessments |
| **GraphQL query complexity attacks** | MEDIUM | MEDIUM | Implement cost analysis, max depth 5, max complexity 1000 |
| **Social features low adoption** | MEDIUM | MEDIUM | Make endorsements opt-in, anonymous leaderboards, gamify mentoring |
| **Performance degradation at scale** | LOW | HIGH | Load testing before launch, auto-scaling configured, caching aggressive |
| **Third-party API failures (LinkedIn)** | MEDIUM | LOW | Graceful degradation: show error, allow manual course entry |
| **Over-engineering delays pilot** | HIGH | CRITICAL | **MITIGATION:** V1 = Assessment + Basic Social + Basic AI. Full vision = Phase 2-3 (12 months) |

### ** CRITICAL DECISION: Phased Rollout**

To balance innovation with 8-week pilot timeline:

**V1 Pilot (8 weeks):**
- ✅ Assessment workflow (self + manager)
- ✅ Real-time collaboration (live comments, presence)
- ✅ Basic social (peer endorsements)
- ✅ Basic AI (rule-based learning path suggestions)
- ✅ Gamification (progress bars, badges)
- ✅ REST API + SignalR (defer GraphQL to V1.1)

**V1.1 (Pilot + 4 weeks):**
- ✅ GraphQL API
- ✅ Advanced AI (ML-based recommendations)
- ✅ Mentoring marketplace
- ✅ Activity feed

**Phase 2 (+ 6 months):**
- ✅ Integration with LinkedIn Learning, Pluralsight
- ✅ Predictive analytics (ML models)
- ✅ Mobile app (React Native)
- ✅ Multi-region geo-replication

---

## 14. Decision Log

| ID | Decision | Rationale | Trade-offs | Reversibility |
|----|----------|-----------|------------|---------------|
| **D1** | Modular monolith over microservices | 8-week timeline, small team, pilot scale (50 users) | Slower to scale horizontally | LOW (can decompose modules to microservices later) |
| **D2** | GraphQL + REST hybrid | Flexibility for complex queries (GraphQL), simplicity for CRUD (REST) | More API surface to maintain | MEDIUM (can deprecate REST if GraphQL adoption high) |
| **D3** | SignalR over WebSockets | Built-in ASP.NET Core, auto-fallback to long polling | Vendor lock-in to Microsoft ecosystem | LOW (SignalR has strong ecosystem) |
| **D4** | Azure Cognitive Services over custom ML | Faster time-to-market, managed infrastructure | Less control over models, cost per API call | MEDIUM (can migrate to custom models later) |
| **D5** | Phase AI features (V1 = rules, V2 = ML) | Data volume insufficient for ML in V1 (<100 assessments) | V1 recommendations less personalized | HIGH (turn on ML when data available) |
| **D6** | In-memory event bus for V1 | Simplicity, no external dependency | Events lost on app restart (not critical for pilot) | HIGH (swap to Azure Event Grid in Phase 2) |
| **D7** | Redis for caching and sessions | Distributed cache required for multi-instance scaling | Additional cost ($16/mo), operational complexity | MEDIUM (could use SQL for sessions, but slower) |
| **D8** | Material-UI over custom design system | Speed of development, accessibility built-in | Less unique branding | MEDIUM (can theme or replace later) |

---

## 15. Future Evolution Roadmap

### Phase 1: V1 Pilot (Weeks 1-8)
- Assessment workflow with real-time collaboration
- Basic social features (endorsements)
- Gamification (badges, progress)
- Rule-based learning suggestions
- REST API + SignalR

### Phase 2: V1.1 Enhanced (Weeks 9-12)
- GraphQL API
- ML-powered recommendations (needs 500+ assessments for training)
- Mentoring marketplace
- Activity feed and notifications

### Phase 3: Scale & Integrate (Months 4-6)
- LinkedIn Learning integration
- Pluralsight integration
- Predictive analytics dashboard
- Mobile app (React Native)
- Multi-language support (i18n)

### Phase 4: Enterprise Features (Months 7-12)
- Multi-tenancy (SaaS offering)
- White-label branding
- Advanced reporting (custom report builder)
- Workflow automation (Zapier-like)
- API marketplace (3rd-party integrations)

### Phase 5: AI Maturity (Year 2)
- Natural language queries ("Show me all gaps in my team")
- Sentiment analysis (assess assessment comments for engagement)
- Predictive attrition risk
- Optimal team composition recommendations
- Auto-generated development plans

---

## 16. Competitive Advantage Summary

| Feature | Competitor | Skills Central (Enhanced) |
|---------|-----------|---------------------------|
| **Real-Time Collaboration** | ❌ Batch-only | ✅ Live comments, co-presence via SignalR |
| **AI Recommendations** | ❌ None | ✅ Personalized learning paths (Azure ML) |
| **Social Learning** | ❌ None | ✅ Endorsements, mentoring, skill marketplace |
| **Gamification** | ❌ Basic progress bar | ✅ Badges, streaks, leaderboards, confetti |
| **API Flexibility** | ❌ REST only | ✅ GraphQL + REST + SignalR |
| **Predictive Analytics** | ❌ None | ✅ Gap forecasting, attrition risk (Phase 2) |
| **Mobile Optimized** | ⚠️ Responsive only | ✅ PWA (V1) + Native app (Phase 3) |
| **Cost** | 💰 $10-15/user/mo | 💰 $0.10-1.00/user/mo (self-hosted) |
| **Customization** | ❌ Limited (SaaS) | ✅ Full control (on-premise option) |
| **Time to Value** | 🕐 3-6 months onboarding | 🕐 2-4 weeks (pilot in 8 weeks) |

**Result:** Skills Central offers 10x cost reduction + 3x feature innovation vs competitor.

---

## 17. Success Metrics (Enhanced)

Beyond traditional KPIs, measure innovation impact:

| Category | Metric | Target (V1) | Target (Phase 2) |
|----------|--------|-------------|------------------|
| **Engagement** | Assessment completion rate | >85% | >95% |
| **Engagement** | Average time to complete assessment | <20 minutes | <15 minutes |
| **Social** | Peer endorsements per user | >2 | >5 |
| **Social** | Mentoring connections created | >10 | >50 |
| **Learning** | Learning path adoption rate | >60% | >80% |
| **Learning** | Course completion rate (from recommendations) | >30% | >50% |
| **Real-Time** | Average SignalR message latency | <100ms | <50ms |
| **AI** | Recommendation click-through rate | >40% | >60% |
| **Gamification** | Badge earning rate | >70% earn ≥1 badge | >90% earn ≥3 badges |
| **Performance** | API response time (p95) | <300ms | <200ms |
| **Performance** | Heat map render time (500 users) | <5s | <3s |
| **Business** | Year-over-year skill gap reduction | -20% | -40% |

---

## **CONCLUSION**

This enhanced architecture transforms Skills Central from a traditional assessment tool into a next-generation learning platform. By adding real-time collaboration, AI-powered insights, social learning, and gamification, we surpass competitor capabilities while maintaining rapid 8-week pilot delivery through strategic phasing.

**Key Differentiators:**
1. **Real-time collaboration** makes assessments feel alive, not static forms
2. **AI recommendations** turn gap analysis into actionable learning paths
3. **Social features** create network effects (endorsements, mentoring)
4. **Gamification** drives engagement through intrinsic motivation
5. **Modern architecture** (GraphQL, SignalR, event-driven) enables future innovation

**Feasibility:** V1 focuses on core enhancements (real-time, basic AI, social), deferring ML models and complex integrations to Phase 2 when data volume justifies investment.

**Next Steps:**
1. Review with Product + Engineering leadership
2. Validate phasing approach (V1 → V1.1 → Phase 2)
3. Prototype real-time collaboration UI (Figma)
4. Spike: SignalR performance test (1000 concurrent connections)
5. Spike: Azure Cognitive Services integration (text analytics)

---

**Document Version:** 2.0 (Enhanced Design)  
**Status:** DRAFT - Pending Architecture Review  
**Review Date:** February 15, 2026  
**Approved By:** [Pending]

---

**END OF ENHANCED ARCHITECTURE DOCUMENT**
