# API Specification (MVP)
## Skills Central - Skills Assessment Platform

**Initiative:** SKILL-CENTRAL-001  
**Version:** 2.0 (MVP)  
**Date:** February 11, 2026  
**Base URL:** `https://api.skillscentral.com` (pilot: localhost:5000)

---

## 1. API Architecture Overview (MVP)

**Single-Protocol Approach:**
- **REST API:** Simple CRUD operations, cacheable (`/api/v1/...`)
  - ~20 endpoints covering assessments, reviews, dashboards, notifications
  - Standard HTTP methods: GET, POST, PUT, DELETE
  - JSON request/response format
  - No GraphQL or complex query languages

- **SignalR:** Real-time collaboration only (`/hubs/...`)
  - 2 hubs: AssessmentHub (presence, comments), NotificationHub (notifications)
  - WebSocket-based, auto-reconnect on disconnect
  - Broadcast updates without page refresh

**Why REST-Only for MVP?**
- Simpler to implement and test (no schema stitching, resolver complexity)
- Familiar to most developers (reduce ramp-up time)
- Faster to debug (HTTP tooling, Postman, browser DevTools)
- Clear endpoint contracts (easier for frontend team)
- GraphQL deferred to Phase 2 (when complexity justifies it)

*Phase 2+ Features (Deferred):*
- GraphQL for complex dashboard queries
- Webhooks for external integrations
- gRPC for service-to-service communication

---

## 2. Authentication & Authorization

### 2.1 JWT Token Structure

Issued by Azure AD B2C after user login:

```json
{
  "sub": "e3f7a8b1-2c9d-4e5f-8a1b-3c6d8e9f0a2b",
  "email": "john.doe@company.com",
  "name": "John Doe",
  "userRole": "Employee",
  "userId": 5,
  "teamId": 1,
  "directManagerId": 1,
  "coManagerId": null,
  "exp": 1709222400,
  "iss": "https://skillscentral.b2clogin.com/...",
  "aud": "skillscentral-api"
}
```

### 2.2 Bearer Token Usage

All requests must include Authorization header:

```
Authorization: Bearer {jwt_token}
```

### 2.3 Role-Based Access Control

| Endpoint Pattern | Employee | Manager | HR | Admin |
|-----------------|----------|---------|----|----|
| `/api/v1/assessments` (own) | ✅ GET, POST | ✅ GET | ✅ GET | ✅ GET |
| `/api/v1/assessments/{id}` (own) | ✅ GET, PUT | ✅ GET | ✅ GET | ✅ GET |
| `/api/v1/reviews/pending` | ❌ | ✅ (own reports) | ✅ (all) | ✅ (all) |
| `/api/v1/reviews/{id}/skills/{skillId}/rating` | ❌ | ✅ (own reports) | ❌ | ✅ |
| `/api/v1/dashboards/employee` | ✅ (own) | ✅ (own) | ❌ | ✅ |
| `/api/v1/dashboards/manager` | ❌ | ✅ | ✅ | ✅ |
| `/api/v1/dashboards/hr` | ❌ | ❌ | ✅ | ✅ |
| `/api/v1/admin/*` | ❌ | ❌ | ❌ | ✅ |

### 2.4 Manager Hierarchy Access

Managers can only view assessments for their direct reports:

```sql
-- Allowed access:
WHERE AssessmentUser.DirectManagerId = @currentUserId 
   OR AssessmentUser.CoManagerId = @currentUserId
```

HR users can view all assessments. Admin users can view all.

---

## 3. REST API Endpoints (MVP - ~20 Total)

### 3.1 Authentication Endpoints

#### POST /api/v1/auth/login
Login with Azure AD B2C credentials.

**Request:**
```json
{
  "email": "john.doe@company.com",
  "password": "secure_password"
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "expiresIn": 3600,
    "user": {
      "userId": 5,
      "email": "john.doe@company.com",
      "name": "John Doe",
      "userRole": "Employee",
      "teamId": 1
    }
  }
}
```

**Error (401):**
```json
{
  "success": false,
  "error": {
    "code": "INVALID_CREDENTIALS",
    "message": "Invalid email or password"
  }
}
```

#### POST /api/v1/auth/logout
Revoke token and session.

**Request:** (Bearer token required)
```
POST /api/v1/auth/logout
```

**Response (200):**
```json
{
  "success": true,
  "message": "Logged out successfully"
}
```

#### GET /api/v1/auth/me
Get current user profile.

**Request:** (Bearer token required)
```
GET /api/v1/auth/me
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "userId": 5,
    "firstName": "John",
    "lastName": "Doe",
    "email": "john.doe@company.com",
    "userRole": "Employee",
    "teamId": 1,
    "teamName": "Product Engineering",
    "directManagerId": 1,
    "directManagerName": "Alice Smith",
    "coManagerId": null,
    "darkModeEnabled": false
  }
}
```

---

### 3.2 Roles & Skills Endpoints

#### GET /api/v1/roles
List all active roles.

**Request:** (Bearer token required)
```
GET /api/v1/roles?pageSize=20&page=1
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "roleId": 1,
        "name": "Engineer",
        "description": "Software engineer role",
        "skillCount": 4
      },
      {
        "roleId": 2,
        "name": "Senior Engineer",
        "description": "Senior software engineer",
        "skillCount": 4
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "totalCount": 3,
      "totalPages": 1
    }
  }
}
```

#### GET /api/v1/roles/{roleId}/skills
Get skills for a specific role with target levels.

**Request:** (Bearer token required)
```
GET /api/v1/roles/2/skills
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "roleId": 2,
    "roleName": "Senior Engineer",
    "skills": [
      {
        "skillId": 1,
        "name": "C#",
        "description": "C# programming language",
        "category": "Backend",
        "ratingScaleMax": 5,
        "targetLevel": 4,
        "isRequired": true
      },
      {
        "skillId": 2,
        "name": "React",
        "description": "React frontend framework",
        "category": "Frontend",
        "ratingScaleMax": 5,
        "targetLevel": 4,
        "isRequired": true
      }
    ]
  }
}
```

---

### 3.3 Assessment Endpoints

#### POST /api/v1/users/{userId}/assessments
Create a new assessment for a role.

**Request:** (Bearer token required, userId must be self or manager)
```json
{
  "roleId": 2,
  "dueDate": "2026-02-28T23:59:59Z"
}
```

**Response (201):**
```json
{
  "success": true,
  "data": {
    "assessmentId": 42,
    "userId": 5,
    "userName": "John Doe",
    "roleId": 2,
    "roleName": "Senior Engineer",
    "status": "Draft",
    "skillCount": 4,
    "completedCount": 0,
    "dueDate": "2026-02-28T23:59:59Z",
    "createdAt": "2026-02-11T10:00:00Z"
  }
}
```

#### GET /api/v1/users/{userId}/assessments
List assessments for a user.

**Request:** (Bearer token required)
```
GET /api/v1/users/5/assessments?status=Draft&pageSize=10&page=1
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "assessmentId": 42,
        "userId": 5,
        "userName": "John Doe",
        "roleId": 2,
        "roleName": "Senior Engineer",
        "status": "Draft",
        "skillCount": 4,
        "completedCount": 2,
        "completionPercentage": 50,
        "dueDate": "2026-02-28T23:59:59Z",
        "createdAt": "2026-02-11T10:00:00Z"
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 10,
      "totalCount": 1,
      "totalPages": 1
    }
  }
}
```

#### GET /api/v1/assessments/{assessmentId}
Get a specific assessment with all skills.

**Request:** (Bearer token required)
```
GET /api/v1/assessments/42
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "assessmentId": 42,
    "userId": 5,
    "userName": "John Doe",
    "roleId": 2,
    "roleName": "Senior Engineer",
    "status": "Draft",
    "ratingScaleMax": 5,
    "dueDate": "2026-02-28T23:59:59Z",
    "skills": [
      {
        "assessmentSkillId": 101,
        "skillId": 1,
        "name": "C#",
        "category": "Backend",
        "ratingScaleMax": 5,
        "targetLevel": 4,
        "selfRating": 3,
        "confidence": 4,
        "gap": -1,
        "comments": "Need to improve async/await patterns",
        "createdAt": "2026-02-11T10:00:00Z",
        "modifiedAt": "2026-02-11T10:30:00Z"
      },
      {
        "assessmentSkillId": 102,
        "skillId": 2,
        "name": "React",
        "category": "Frontend",
        "ratingScaleMax": 5,
        "targetLevel": 4,
        "selfRating": 5,
        "confidence": 5,
        "gap": 1,
        "comments": "Comfortable with hooks and state management",
        "createdAt": "2026-02-11T10:00:00Z",
        "modifiedAt": "2026-02-11T10:30:00Z"
      }
    ],
    "createdAt": "2026-02-11T10:00:00Z",
    "modifiedAt": "2026-02-11T10:30:00Z"
  }
}
```

#### PUT /api/v1/assessments/{assessmentId}/skills/{skillId}
Update a skill rating in an assessment (auto-save).

**Request:** (Bearer token required)
```json
{
  "selfRating": 4,
  "confidence": 4,
  "comments": "Updated after recent training"
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "assessmentSkillId": 101,
    "skillId": 1,
    "name": "C#",
    "selfRating": 4,
    "confidence": 4,
    "gap": 0,
    "comments": "Updated after recent training",
    "modifiedAt": "2026-02-11T10:35:00Z"
  }
}
```

#### POST /api/v1/assessments/{assessmentId}/submit
Submit assessment for manager review.

**Request:** (Bearer token required, userId must own assessment)
```
POST /api/v1/assessments/42/submit
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "assessmentId": 42,
    "status": "Submitted",
    "submittedAt": "2026-02-11T11:00:00Z",
    "directManagerId": 1,
    "directManagerName": "Alice Smith"
  },
  "message": "Assessment submitted successfully. Alice Smith has been notified."
}
```

---

### 3.4 Manager Review Endpoints

#### GET /api/v1/managers/{managerId}/reviews/pending
List pending reviews for a manager.

**Request:** (Bearer token required, managerId must be self)
```
GET /api/v1/managers/1/reviews/pending?pageSize=10&page=1
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "assessmentId": 42,
        "employeeId": 5,
        "employeeName": "John Doe",
        "roleId": 2,
        "roleName": "Senior Engineer",
        "skillCount": 4,
        "completedCount": 4,
        "submittedAt": "2026-02-11T11:00:00Z",
        "daysAgo": 0
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 10,
      "totalCount": 1,
      "totalPages": 1
    },
    "stats": {
      "pendingCount": 1,
      "averageGap": -0.5
    }
  }
}
```

#### GET /api/v1/assessments/{assessmentId}/reviews
Get reviews for an assessment (manager view).

**Request:** (Bearer token required, user must be direct/co-manager)
```
GET /api/v1/assessments/42/reviews
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "assessmentId": 42,
    "employeeId": 5,
    "employeeName": "John Doe",
    "roleId": 2,
    "roleName": "Senior Engineer",
    "skills": [
      {
        "skillId": 1,
        "name": "C#",
        "targetLevel": 4,
        "selfRating": 3,
        "confidence": 4,
        "selfGap": -1,
        "managerRating": null,
        "managerComments": null
      },
      {
        "skillId": 2,
        "name": "React",
        "targetLevel": 4,
        "selfRating": 5,
        "confidence": 5,
        "selfGap": 1,
        "managerRating": null,
        "managerComments": null
      }
    ]
  }
}
```

#### POST /api/v1/reviews/{assessmentId}/skills/{skillId}/rating
Add manager rating for a specific skill in a review.

**Request:** (Bearer token required, user must be direct/co-manager)
```json
{
  "managerRating": 4,
  "managerComments": "Agrees with self-assessment. Good work on async/await."
}
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "skillId": 1,
    "name": "C#",
    "targetLevel": 4,
    "selfRating": 3,
    "managerRating": 4,
    "managerGap": 0,
    "managerComments": "Agrees with self-assessment. Good work on async/await."
  }
}
```

#### POST /api/v1/reviews/{assessmentId}/submit
Submit review (mark assessment as complete).

**Request:** (Bearer token required, user must be direct/co-manager)
```
POST /api/v1/reviews/42/submit
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "assessmentId": 42,
    "status": "ManagerReviewCompleted",
    "submittedAt": "2026-02-11T14:00:00Z",
    "reviewedBy": "Alice Smith"
  },
  "message": "Review submitted. John Doe has been notified."
}
```

---

### 3.5 Dashboard Endpoints

#### GET /api/v1/dashboards/employee
Employee dashboard (own assessments, gaps, next steps).

**Request:** (Bearer token required, user must be Employee or Manager viewing own)
```
GET /api/v1/dashboards/employee
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "userId": 5,
    "userName": "John Doe",
    "stats": {
      "assessmentCompletion": 75,
      "topGapCount": 2,
      "averageGap": -0.5
    },
    "currentAssessment": {
      "assessmentId": 42,
      "roleId": 2,
      "roleName": "Senior Engineer",
      "completionPercentage": 100,
      "status": "Submitted",
      "submittedAt": "2026-02-11T11:00:00Z"
    },
    "topGaps": [
      {
        "skillId": 1,
        "name": "C#",
        "selfRating": 3,
        "targetLevel": 4,
        "gap": -1
      },
      {
        "skillId": 3,
        "name": "Azure",
        "selfRating": 2,
        "targetLevel": 4,
        "gap": -2
      }
    ]
  }
}
```

#### GET /api/v1/dashboards/manager
Manager dashboard (team overview, pending reviews, gaps).

**Request:** (Bearer token required, user must be Manager)
```
GET /api/v1/dashboards/manager
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "managerId": 1,
    "managerName": "Alice Smith",
    "stats": {
      "directReports": 3,
      "assessmentsCompleted": 2,
      "assessmentsPending": 1,
      "completionPercentage": 67,
      "averageTeamGap": -0.3
    },
    "topTeamGaps": [
      {
        "skillId": 3,
        "name": "Azure",
        "averageGap": -0.8,
        "employeesBelow": 2
      }
    ],
    "recentActivity": [
      {
        "employeeId": 5,
        "employeeName": "John Doe",
        "action": "Assessment submitted",
        "roleId": 2,
        "roleName": "Senior Engineer",
        "timestamp": "2026-02-11T11:00:00Z"
      }
    ]
  }
}
```

#### GET /api/v1/dashboards/hr
HR dashboard (organization-wide visibility, completion rates).

**Request:** (Bearer token required, user must be HR)
```
GET /api/v1/dashboards/hr
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "stats": {
      "totalUsers": 9,
      "assessmentsCompleted": 6,
      "assessmentsPending": 2,
      "assessmentsDraft": 1,
      "overallCompletion": 67,
      "averageOrganizationGap": -0.4
    },
    "skillCatalog": {
      "totalSkills": 4,
      "activeSkills": 4,
      "avgRatingScaleMax": 5
    },
    "topOrganizationGaps": [
      {
        "skillId": 3,
        "name": "Azure",
        "averageGap": -0.8,
        "employeesBelow": 4
      }
    ],
    "complianceStatus": {
      "completionTarget": 90,
      "currentCompletion": 67,
      "daysUntilDeadline": 17
    }
  }
}
```

---

### 3.6 Notification Endpoints

#### GET /api/v1/notifications
Get notifications for current user.

**Request:** (Bearer token required)
```
GET /api/v1/notifications?unreadOnly=false&pageSize=20&page=1
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "notificationId": 1,
        "type": "ReviewRequested",
        "title": "Review Ready",
        "message": "John Doe's Senior Engineer assessment is ready for review",
        "relatedEntityId": 42,
        "relatedEntityType": "Assessment",
        "isRead": false,
        "createdAt": "2026-02-11T11:00:00Z"
      },
      {
        "notificationId": 2,
        "type": "AssessmentSubmitted",
        "title": "Submission Confirmed",
        "message": "Your Senior Engineer assessment has been submitted",
        "relatedEntityId": 42,
        "relatedEntityType": "Assessment",
        "isRead": true,
        "createdAt": "2026-02-11T11:01:00Z"
      }
    ],
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "totalCount": 2,
      "totalPages": 1
    },
    "unreadCount": 1
  }
}
```

#### PUT /api/v1/notifications/{notificationId}/read
Mark a notification as read.

**Request:** (Bearer token required)
```
PUT /api/v1/notifications/1/read
```

**Response (200):**
```json
{
  "success": true,
  "data": {
    "notificationId": 1,
    "isRead": true
  }
}
```

#### PUT /api/v1/notifications/read-all
Mark all notifications as read.

**Request:** (Bearer token required)
```
PUT /api/v1/notifications/read-all
```

**Response (200):**
```json
{
  "success": true,
  "message": "All notifications marked as read"
}
```

---

## 4. SignalR Hubs (Real-Time Features)

### 4.1 AssessmentHub
Real-time collaboration during assessment editing and review.

**Connection URL:** `wss://api.skillscentral.com/hubs/assessment`

**Server Methods (Client Invokes):**
```csharp
public async Task JoinAssessment(int assessmentId)
public async Task LeaveAssessment(int assessmentId)
public async Task SendComment(int assessmentId, int skillId, string comment)
public async Task NotifyTyping(int assessmentId, int skillId)
```

**Client Events (Server Broadcasts):**
```csharp
// Called when user joins assessment
public async Task ReceiveUserJoined(int userId, string userName)

// Called when user leaves assessment
public async Task ReceiveUserLeft(int userId)

// Called when new comment added
public async Task ReceiveComment(int skillId, string comment, string userName, DateTime timestamp)

// Called when user typing
public async Task ReceiveTypingIndicator(string userName, int skillId)
```

**Example JavaScript Client:**
```javascript
import * as signalR from '@microsoft/signalr';

const connection = new signalR.HubConnectionBuilder()
  .withUrl('wss://api.skillscentral.com/hubs/assessment', {
    accessTokenFactory: () => token
  })
  .withAutomaticReconnect()
  .build();

connection.on('ReceiveUserJoined', (userId, userName) => {
  console.log(`${userName} joined`);
});

connection.on('ReceiveComment', (skillId, comment, userName, timestamp) => {
  updateCommentUI(skillId, comment, userName);
});

await connection.start();
await connection.invoke('JoinAssessment', assessmentId);
```

### 4.2 NotificationHub
Real-time notifications (assessment submitted, review ready, etc.).

**Connection URL:** `wss://api.skillscentral.com/hubs/notifications`

**Server Methods (Client Invokes):**
```csharp
public async Task SubscribeToNotifications()
public async Task UnsubscribeFromNotifications()
```

**Client Events (Server Broadcasts):**
```csharp
// Called when notification created
public async Task ReceiveNotification(Notification notification)

// Called when user's assessment is reviewed
public async Task ReceiveReviewCompleted(int assessmentId, string managerName)
```

**Notification Types:**
- `AssessmentSubmitted` - Employee submitted assessment
- `ReviewRequested` - Manager assessment ready for review
- `ReviewCompleted` - Manager finished review

---

## 5. Standard Response Format

All REST endpoints follow this format:

**Success Response (2xx):**
```json
{
  "success": true,
  "data": {
    // Response-specific fields
  },
  "meta": {
    "timestamp": "2026-02-11T10:00:00Z",
    "version": "1.0"
  }
}
```

**Pagination (List Endpoints):**
```json
{
  "success": true,
  "data": {
    "items": [...],
    "pagination": {
      "page": 1,
      "pageSize": 20,
      "totalCount": 42,
      "totalPages": 3
    }
  }
}
```

**Error Response (4xx, 5xx):**
```json
{
  "success": false,
  "error": {
    "code": "INVALID_REQUEST",
    "message": "User error description",
    "details": {
      "field": "roleId",
      "issue": "Role not found"
    }
  }
}
```

**Common HTTP Status Codes:**
- `200 OK` - Request succeeded
- `201 Created` - Resource created
- `204 No Content` - Success, no response body
- `400 Bad Request` - Invalid input
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - Insufficient permissions
- `404 Not Found` - Resource not found
- `409 Conflict` - Business logic conflict (e.g., duplicate assessment)
- `500 Internal Server Error` - Server error
- `503 Service Unavailable` - Maintenance or overload

---

## 6. API Constraints & Limitations (MVP)

### Rate Limiting
- 1000 requests per hour per user (token-based)
- 10 requests per second per IP (IP-based fallback)
- Burst limit: 50 requests in 10-second window

### Data Validation
- Max request body: 1 MB
- Max page size: 100 items
- String fields: max 1000 characters (except comments: 500)
- All timestamps in UTC ISO 8601 format

### Performance SLAs
- p95 response time: <500ms
- p99 response time: <1000ms
- SignalR latency: <100ms for real-time events
- Database query timeout: 30 seconds

### Future Enhancements (Phase 2+)
- GraphQL endpoint for complex queries
- Webhook integrations (send assessment completion events)
- REST API versioning (v2, v3)
- OpenAPI/Swagger documentation
- Client SDK packages (JavaScript, C#, Python)

---

## 7. Error Codes Reference

| Code | HTTP Status | Meaning | Action |
|------|-------------|---------|--------|
| INVALID_REQUEST | 400 | Malformed request | Check payload format |
| VALIDATION_ERROR | 400 | Field validation failed | Fix validation errors in details |
| UNAUTHORIZED | 401 | Missing/invalid token | Re-authenticate |
| FORBIDDEN | 403 | Insufficient permissions | Check user role |
| NOT_FOUND | 404 | Resource doesn't exist | Verify resource ID |
| CONFLICT | 409 | Business logic conflict | Check current state |
| RATE_LIMIT_EXCEEDED | 429 | Too many requests | Wait before retry |
| INTERNAL_SERVER_ERROR | 500 | Server error | Retry later, contact support |
| SERVICE_UNAVAILABLE | 503 | Server maintenance | Retry later |

---

## 8. Summary: MVP vs. Enhanced

| Aspect | MVP (REST Only) | Enhanced (REST + GraphQL) |
|--------|--------|---------|
| **Endpoints** | ~20 REST | ~28 REST + 20+ GraphQL queries |
| **Real-Time Hubs** | 2 (Assessment, Notification) | 4+ (+ Learning, Chat, Social) |
| **Authentication** | JWT from Azure AD B2C | + SSO, OAuth providers |
| **Rate Limiting** | Simple token-based | + IP-based, per-team quotas |
| **Caching** | HTTP caching headers | + Redis, GraphQL caching |
| **Monitoring** | Basic (Application Insights) | + Custom metrics, APM agents |
| **Documentation** | OpenAPI (manual) | Swagger UI + GraphQL explorer |

---

**This API is optimized for the 6-week MVP pilot.**  
**Phase 2 will add GraphQL, webhooks, and advanced analytics endpoints.**
