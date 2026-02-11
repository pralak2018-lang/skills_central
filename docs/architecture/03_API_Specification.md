# API Specification
## Skills Assessment Platform REST API

**Initiative:** SKILL-CENTRAL-001  
**Version:** 1.0  
**Date:** February 10, 2026  
**Base URL:** `https://skills-api.azurewebsites.net/api/v1`

---

## 1. API Overview

### 1.1 Architecture
- **Style:** RESTful HTTP API
- **Format:** JSON request/response bodies
- **Authentication:** Bearer tokens (Azure AD JWT)
- **Versioning:** URL path versioning (`/api/v1/`, `/api/v2/`)
- **CORS:** Enabled for frontend origin (https://skills.azurewebsites.net)

### 1.2 Common Conventions

**HTTP Methods:**
- `GET` - Retrieve resources (idempotent)
- `POST` - Create new resources
- `PUT` - Replace entire resource
- `PATCH` - Partial update (not used in V1)
- `DELETE` - Remove resource (soft delete in most cases)

**Response Codes:**
- `200 OK` - Successful GET, PUT, DELETE
- `201 Created` - Successful POST (returns Location header)
- `204 No Content` - Successful DELETE with no response body
- `400 Bad Request` - Validation error (returns error details)
- `401 Unauthorized` - Missing or invalid token
- `403 Forbidden` - User lacks permission for action
- `404 Not Found` - Resource doesn't exist
- `409 Conflict` - Duplicate resource (e.g., unique constraint violation)
- `500 Internal Server Error` - Unexpected server error

**Pagination:**
```json
GET /api/v1/users?page=2&pageSize=50

Response:
{
  "data": [...],
  "page": 2,
  "pageSize": 50,
  "totalCount": 237,
  "totalPages": 5
}
```

**Error Response Format:**
```json
{
  "status": 400,
  "title": "Validation Error",
  "detail": "One or more validation errors occurred.",
  "errors": {
    "Email": ["Email is required.", "Email format is invalid."],
    "RoleId": ["RoleId does not exist."]
  },
  "traceId": "00-abc123-def456-00"
}
```

---

## 2. Authentication Endpoints

### 2.1 GET /auth/me

**Description:** Get current user's profile (authenticated user info).

**Authorization:** Requires valid JWT token.

**Response:**
```json
200 OK
{
  "userId": 12,
  "email": "john.doe@company.com",
  "name": "John Doe",
  "azureAdObjectId": "e3f7a8b1-2c9d-4e5f-8a1b-3c6d8e9f0a2b",
  "role": {
    "roleId": 3,
    "name": "Senior Engineer"
  },
  "manager": {
    "userId": 5,
    "name": "Jane Smith",
    "email": "jane.smith@company.com"
  },
  "isActive": true
}
```

**Usage:**
- Frontend calls this on app load to populate user context
- Determines user's role for RBAC checks
- Shows manager info for assessment workflow

---

## 3. User Management Endpoints

### 3.1 GET /users

**Description:** List all users (paginated).

**Authorization:** Admin only.

**Query Parameters:**
- `page` (int, default 1)
- `pageSize` (int, default 50, max 100)
- `roleId` (int, optional) - Filter by role
- `isActive` (bool, optional) - Filter active/inactive users
- `search` (string, optional) - Search by name or email (case-insensitive)

**Response:**
```json
200 OK
{
  "data": [
    {
      "userId": 12,
      "email": "john.doe@company.com",
      "name": "John Doe",
      "roleId": 3,
      "roleName": "Senior Engineer",
      "managerId": 5,
      "managerName": "Jane Smith",
      "isActive": true
    }
  ],
  "page": 1,
  "pageSize": 50,
  "totalCount": 237,
  "totalPages": 5
}
```

### 3.2 GET /users/{userId}

**Description:** Get single user details.

**Authorization:** Admin, or user requesting their own data.

**Response:**
```json
200 OK
{
  "userId": 12,
  "email": "john.doe@company.com",
  "name": "John Doe",
  "azureAdObjectId": "e3f7a8b1-2c9d-4e5f-8a1b-3c6d8e9f0a2b",
  "roleId": 3,
  "roleName": "Senior Engineer",
  "managerId": 5,
  "managerName": "Jane Smith",
  "directReports": [
    { "userId": 20, "name": "Alice Brown", "email": "alice.brown@company.com" }
  ],
  "isActive": true,
  "createdAt": "2026-01-15T10:30:00Z",
  "modifiedAt": "2026-02-01T14:22:00Z"
}
```

### 3.3 POST /users

**Description:** Create new user (sync from Azure AD).

**Authorization:** Admin only.

**Request Body:**
```json
{
  "azureAdObjectId": "e3f7a8b1-2c9d-4e5f-8a1b-3c6d8e9f0a2b",
  "email": "john.doe@company.com",
  "name": "John Doe",
  "roleId": 3,
  "managerId": 5
}
```

**Response:**
```json
201 Created
Location: /api/v1/users/12
{
  "userId": 12,
  "email": "john.doe@company.com",
  "name": "John Doe",
  "roleId": 3,
  "managerId": 5,
  "isActive": true
}
```

**Errors:**
- `409 Conflict` - Email already exists
- `400 Bad Request` - Invalid roleId or managerId (FK violation)

### 3.4 PUT /users/{userId}

**Description:** Update user details.

**Authorization:** Admin only.

**Request Body:**
```json
{
  "name": "Jonathan Doe",
  "roleId": 4,
  "managerId": 5,
  "isActive": true
}
```

**Response:**
```json
200 OK
{
  "userId": 12,
  "email": "john.doe@company.com",  // Email cannot be changed
  "name": "Jonathan Doe",
  "roleId": 4,
  "managerId": 5,
  "isActive": true
}
```

### 3.5 DELETE /users/{userId}

**Description:** Soft delete user (set IsActive = false).

**Authorization:** Admin only.

**Response:**
```json
204 No Content
```

---

## 4. Skills Endpoints

### 4.1 GET /skills

**Description:** List all skills.

**Authorization:** Authenticated users.

**Query Parameters:**
- `isActive` (bool, optional) - Filter active skills (default true)
- `category` (string, optional) - Filter by skill category

**Response:**
```json
200 OK
{
  "data": [
    {
      "skillId": 7,
      "name": "React",
      "description": "JavaScript library for building user interfaces",
      "category": "Frontend",
      "isActive": true
    },
    {
      "skillId": 8,
      "name": "C#",
      "description": "Object-oriented programming language",
      "category": "Backend",
      "isActive": true
    }
  ]
}
```

### 4.2 POST /skills

**Description:** Create new skill.

**Authorization:** Admin only.

**Request Body:**
```json
{
  "name": "TypeScript",
  "description": "Typed superset of JavaScript",
  "category": "Frontend"
}
```

**Response:**
```json
201 Created
Location: /api/v1/skills/15
{
  "skillId": 15,
  "name": "TypeScript",
  "description": "Typed superset of JavaScript",
  "category": "Frontend",
  "isActive": true
}
```

### 4.3 PUT /skills/{skillId}

**Description:** Update skill details.

**Authorization:** Admin only.

**Request Body:**
```json
{
  "name": "TypeScript",
  "description": "Strongly typed superset of JavaScript",
  "category": "Frontend",
  "isActive": true
}
```

**Response:**
```json
200 OK
{
  "skillId": 15,
  "name": "TypeScript",
  "description": "Strongly typed superset of JavaScript",
  "category": "Frontend",
  "isActive": true
}
```

---

## 5. Roles and Targets Endpoints

### 5.1 GET /roles

**Description:** List all roles.

**Authorization:** Authenticated users.

**Response:**
```json
200 OK
{
  "data": [
    {
      "roleId": 3,
      "name": "Senior Engineer",
      "description": "Individual contributor with 3-5 years experience",
      "isActive": true
    }
  ]
}
```

### 5.2 GET /roles/{roleId}/skills

**Description:** Get skills and target levels for a role.

**Authorization:** Authenticated users.

**Response:**
```json
200 OK
{
  "roleId": 3,
  "roleName": "Senior Engineer",
  "skills": [
    {
      "skillId": 7,
      "skillName": "React",
      "targetLevelId": 3,
      "targetLevel": 3,
      "targetLevelLabel": "Advanced"
    },
    {
      "skillId": 8,
      "skillName": "C#",
      "targetLevelId": 3,
      "targetLevel": 3,
      "targetLevelLabel": "Advanced"
    }
  ]
}
```

### 5.3 POST /roles/{roleId}/skills

**Description:** Add skill target to role.

**Authorization:** Admin only.

**Request Body:**
```json
{
  "skillId": 15,
  "targetLevelId": 2  // Intermediate
}
```

**Response:**
```json
201 Created
{
  "roleSkillTargetId": 42,
  "roleId": 3,
  "skillId": 15,
  "targetLevelId": 2,
  "targetLevel": 2,
  "targetLevelLabel": "Intermediate"
}
```

### 5.4 DELETE /roles/{roleId}/skills/{skillId}

**Description:** Remove skill from role.

**Authorization:** Admin only.

**Response:**
```json
204 No Content
```

---

## 6. Assessment Cycles Endpoints

### 6.1 GET /cycles

**Description:** List all assessment cycles.

**Authorization:** Authenticated users.

**Query Parameters:**
- `status` (string) - Filter by status (Draft, Active, Closed)

**Response:**
```json
200 OK
{
  "data": [
    {
      "cycleId": 1,
      "name": "H1 2026",
      "startDate": "2026-01-01T00:00:00Z",
      "endDate": "2026-06-30T23:59:59Z",
      "status": "Active",
      "participantCount": 50
    }
  ]
}
```

### 6.2 GET /cycles/{cycleId}

**Description:** Get cycle details.

**Authorization:** Authenticated users.

**Response:**
```json
200 OK
{
  "cycleId": 1,
  "name": "H1 2026",
  "startDate": "2026-01-01T00:00:00Z",
  "endDate": "2026-06-30T23:59:59Z",
  "status": "Active",
  "participants": [
    { "userId": 12, "name": "John Doe", "email": "john.doe@company.com" }
  ],
  "createdAt": "2025-12-15T10:00:00Z",
  "createdBy": 1
}
```

### 6.3 POST /cycles

**Description:** Create new assessment cycle.

**Authorization:** Admin only.

**Request Body:**
```json
{
  "name": "H2 2026",
  "startDate": "2026-07-01T00:00:00Z",
  "endDate": "2026-12-31T23:59:59Z",
  "status": "Draft"
}
```

**Response:**
```json
201 Created
Location: /api/v1/cycles/2
{
  "cycleId": 2,
  "name": "H2 2026",
  "startDate": "2026-07-01T00:00:00Z",
  "endDate": "2026-12-31T23:59:59Z",
  "status": "Draft"
}
```

### 6.4 POST /cycles/{cycleId}/participants

**Description:** Add participants to cycle (bulk operation).

**Authorization:** Admin only.

**Request Body:**
```json
{
  "userIds": [12, 15, 20, 23, 28]
}
```

**Response:**
```json
201 Created
{
  "cycleId": 1,
  "participantsAdded": 5,
  "duplicates": 0  // Already existed
}
```

### 6.5 PUT /cycles/{cycleId}/status

**Description:** Change cycle status (Draft → Active → Closed).

**Authorization:** Admin only.

**Request Body:**
```json
{
  "status": "Active"
}
```

**Response:**
```json
200 OK
{
  "cycleId": 1,
  "status": "Active"
}
```

**Business Rules:**
- Cannot activate cycle without participants
- Cannot reopen closed cycle
- Only one active cycle at a time (enforced)

---

## 7. Self-Assessment Endpoints

### 7.1 GET /cycles/{cycleId}/self-assessments

**Description:** Get current user's self-assessments for a cycle.

**Authorization:** Employee (can only see own assessments).

**Response:**
```json
200 OK
{
  "cycleId": 1,
  "cycleName": "H1 2026",
  "userId": 12,
  "skills": [
    {
      "skillId": 7,
      "skillName": "React",
      "targetLevel": 3,
      "targetLevelLabel": "Advanced",
      "selfRatingLevelId": 3,
      "selfRating": 3,
      "selfRatingLabel": "Advanced",
      "comments": "Built 3 production React apps this year",
      "submittedAt": "2026-03-15T10:30:00Z"
    },
    {
      "skillId": 8,
      "skillName": "C#",
      "targetLevel": 3,
      "targetLevelLabel": "Advanced",
      "selfRatingLevelId": null,  // Not yet assessed
      "selfRating": null,
      "selfRatingLabel": null,
      "comments": null,
      "submittedAt": null
    }
  ]
}
```

### 7.2 POST /cycles/{cycleId}/self-assessments

**Description:** Submit/update self-assessment for a skill.

**Authorization:** Employee (can only assess themselves).

**Request Body:**
```json
{
  "skillId": 8,
  "selfRatingLevelId": 2,  // Intermediate
  "comments": "Working on improving C# skills through side projects"
}
```

**Response:**
```json
201 Created (or 200 OK if updating)
{
  "selfAssessmentId": 42,
  "cycleId": 1,
  "userId": 12,
  "skillId": 8,
  "selfRatingLevelId": 2,
  "selfRating": 2,
  "selfRatingLabel": "Intermediate",
  "comments": "Working on improving C# skills through side projects",
  "submittedAt": "2026-03-20T14:15:00Z"
}
```

**Business Rules:**
- Employee can only assess skills for their role
- Can update assessment until final submission (future: lock on submit)
- Cannot assess if cycle status is Closed

---

## 8. Manager Assessment Endpoints

### 8.1 GET /cycles/{cycleId}/manager-assessments

**Description:** Get direct reports' assessments for manager to complete.

**Authorization:** Manager (can only see direct reports).

**Response:**
```json
200 OK
{
  "cycleId": 1,
  "managerId": 5,
  "directReports": [
    {
      "userId": 12,
      "name": "John Doe",
      "roleName": "Senior Engineer",
      "skills": [
        {
          "skillId": 7,
          "skillName": "React",
          "targetLevel": 3,
          "selfRating": 3,
          "selfRatingLabel": "Advanced",
          "selfComments": "Built 3 production React apps this year",
          "managerRatingLevelId": null,  // Manager hasn't assessed yet
          "managerRating": null,
          "managerRatingLabel": null,
          "managerComments": null,
          "submittedAt": null
        }
      ]
    }
  ]
}
```

### 8.2 POST /cycles/{cycleId}/manager-assessments

**Description:** Submit/update manager assessment for direct report's skill.

**Authorization:** Manager (can only assess direct reports).

**Request Body:**
```json
{
  "userId": 12,
  "skillId": 7,
  "managerRatingLevelId": 3,
  "comments": "Consistently delivers high-quality React code, mentors junior devs"
}
```

**Response:**
```json
201 Created (or 200 OK if updating)
{
  "managerAssessmentId": 58,
  "cycleId": 1,
  "userId": 12,
  "managerId": 5,
  "skillId": 7,
  "managerRatingLevelId": 3,
  "managerRating": 3,
  "managerRatingLabel": "Advanced",
  "comments": "Consistently delivers high-quality React code, mentors junior devs",
  "submittedAt": "2026-03-22T09:45:00Z"
}
```

**Business Rules:**
- Manager can only assess direct reports (Users.ManagerId = current user)
- Cannot assess until employee submits self-assessment
- Can update assessment until cycle closes

---

## 9. Gap Analysis and Reporting Endpoints

### 9.1 GET /cycles/{cycleId}/gap-analysis

**Description:** Get gap analysis report for a cycle.

**Authorization:**
- Employee: See only their own gaps
- Manager: See direct reports' gaps
- Admin/Leadership: See all gaps

**Query Parameters:**
- `userId` (int, optional) - Filter by specific user (Admin only)
- `gapStatus` (string, optional) - Filter by status (BelowTarget, AtTarget, AboveTarget)
- `minGap` (int, optional) - Filter gaps <= minGap (e.g., -2 or worse)

**Response:**
```json
200 OK
{
  "cycleId": 1,
  "cycleName": "H1 2026",
  "gaps": [
    {
      "userId": 12,
      "userName": "John Doe",
      "roleName": "Senior Engineer",
      "skillId": 8,
      "skillName": "C#",
      "targetLevel": 3,
      "selfRating": 2,
      "managerRating": 2,
      "gap": -1,  // 2 - 3 = -1 (below target)
      "gapStatus": "Below Target"
    },
    {
      "userId": 12,
      "userName": "John Doe",
      "roleName": "Senior Engineer",
      "skillId": 7,
      "skillName": "React",
      "targetLevel": 3,
      "selfRating": 3,
      "managerRating": 3,
      "gap": 0,
      "gapStatus": "At Target"
    }
  ]
}
```

### 9.2 GET /cycles/{cycleId}/progress

**Description:** Get assessment completion progress for a cycle.

**Authorization:** Admin only.

**Response:**
```json
200 OK
{
  "cycleId": 1,
  "cycleName": "H1 2026",
  "totalParticipants": 50,
  "selfAssessmentsComplete": 42,
  "managerAssessmentsComplete": 35,
  "selfCompletionRate": 84.0,  // percentage
  "managerCompletionRate": 70.0,
  "participants": [
    {
      "userId": 12,
      "userName": "John Doe",
      "selfStatus": "Self Complete",
      "managerStatus": "Manager Complete",
      "selfSkillsCompleted": 10,
      "managerSkillsCompleted": 10,
      "totalSkillsForRole": 10
    }
  ]
}
```

### 9.3 GET /cycles/{cycleId}/heatmap

**Description:** Get heat map data for gap visualization.

**Authorization:** Admin/Leadership only.

**Response:**
```json
200 OK
{
  "cycleId": 1,
  "cycleName": "H1 2026",
  "heatmap": [
    {
      "skillId": 7,
      "skillName": "React",
      "category": "Frontend",
      "employees": [
        {
          "userId": 12,
          "userName": "John Doe",
          "roleName": "Senior Engineer",
          "targetLevel": 3,
          "managerRating": 3,
          "gap": 0,
          "gapStatus": "At Target"
        },
        {
          "userId": 15,
          "userName": "Alice Brown",
          "roleName": "Engineer",
          "targetLevel": 2,
          "managerRating": 1,
          "gap": -1,
          "gapStatus": "Below Target"
        }
      ]
    }
  ]
}
```

**Rendering:**
- Frontend renders as matrix: Skills (rows) × Employees (columns)
- Cell color: Green (above), Yellow (at), Red (below target)
- Performance: Paginate by 50 employees or 20 skills per request

---

## 10. Admin Endpoints

### 10.1 GET /admin/proficiency-levels

**Description:** Get proficiency level definitions.

**Authorization:** Authenticated users (read-only).

**Response:**
```json
200 OK
{
  "data": [
    { "levelId": 1, "levelNumber": 1, "labelName": "Beginner", "description": "Learning the skill..." },
    { "levelId": 2, "levelNumber": 2, "labelName": "Intermediate", "description": "Can work independently..." },
    { "levelId": 3, "levelNumber": 3, "labelName": "Advanced", "description": "Proficient, can mentor..." },
    { "levelId": 4, "levelNumber": 4, "labelName": "Expert", "description": "Deep expertise..." }
  ]
}
```

---

## 11. Error Handling Examples

### 11.1 Validation Error (400)

**Request:**
```http
POST /api/v1/skills
{
  "name": "",  // Invalid: empty name
  "category": "Backend"
}
```

**Response:**
```json
400 Bad Request
{
  "status": 400,
  "title": "Validation Error",
  "detail": "One or more validation errors occurred.",
  "errors": {
    "Name": ["Name is required.", "Name must be between 1 and 100 characters."]
  },
  "traceId": "00-abc123-def456-00"
}
```

### 11.2 Authorization Error (403)

**Request:**
```http
POST /api/v1/skills
Authorization: Bearer <employee-jwt>  // Not an admin
```

**Response:**
```json
403 Forbidden
{
  "status": 403,
  "title": "Forbidden",
  "detail": "You do not have permission to perform this action.",
  "traceId": "00-abc123-def456-00"
}
```

### 11.3 Not Found Error (404)

**Request:**
```http
GET /api/v1/users/99999
```

**Response:**
```json
404 Not Found
{
  "status": 404,
  "title": "Not Found",
  "detail": "User with ID 99999 not found.",
  "traceId": "00-abc123-def456-00"
}
```

---

## 12. Rate Limiting

**V1 Policy:**
- No rate limiting implemented (pilot scale doesn't require it)

**Future (Phase 2):**
- 100 requests per minute per user
- 1000 requests per minute per IP
- Response headers: `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`

---

## 13. API Testing Strategy

### Integration Tests
- Test each endpoint with valid, invalid, and edge-case inputs
- Test authorization (401, 403 responses)
- Test business rules (e.g., cannot assess closed cycle)

### Sample Test Case (GET /auth/me):
```csharp
[Fact]
public async Task GetCurrentUser_WithValidToken_ReturnsUserProfile() {
    // Arrange
    var client = _factory.CreateClient();
    client.DefaultRequestHeaders.Authorization = 
        new AuthenticationHeaderValue("Bearer", _validJwt);
    
    // Act
    var response = await client.GetAsync("/api/v1/auth/me");
    
    // Assert
    response.StatusCode.Should().Be(HttpStatusCode.OK);
    var user = await response.Content.ReadFromJsonAsync<UserProfileDto>();
    user.Email.Should().Be("john.doe@company.com");
}
```

---

**END OF API SPECIFICATION DOCUMENT**
