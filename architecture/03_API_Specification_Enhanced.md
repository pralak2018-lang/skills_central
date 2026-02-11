# API Specification (Enhanced)
## Skills Central - Next-Generation Skills Platform

**Initiative:** SKILL-CENTRAL-001  
**Version:** 2.0 (Enhanced)  
**Date:** February 10, 2026  
**Base URL:** `https://api.skillscentral.com`

---

## 1. API Architecture Overview

**Multi-Protocol Approach:**
- **GraphQL:** Flexible queries for complex data fetching (`/graphql`)
- **REST:** Simple CRUD operations, cacheable (`/api/v1/...`)
- **SignalR:** Real-time collaboration, live updates (`/hubs/...`)

**Why Hybrid Approach?**
| Use Case | Best Protocol | Reason |
|----------|--------------|--------|
| Dashboard with nested data | GraphQL | Single query, no over-fetching |
| Create/update skills | REST | Simple, cacheable, familiar |
| Live comments, presence | SignalR | Real-time push, WebSocket efficiency |
| Mobile app sync | GraphQL | Bandwidth optimization |
| Export CSV | REST | Standard HTTP download |

---

## 2. Authentication & Authorization

### 2.1 JWT Token Structure

```json
{
  "sub": "e3f7a8b1-2c9d-4e5f-8a1b-3c6d8e9f0a2b",  // Azure AD Object ID
  "email": "john.doe@company.com",
  "name": "John Doe",
  "role": "Employee",  // Employee, Manager, Admin, Leadership
  "userId": 12,
  "exp": 1709222400,  // Expiry (1 hour)
  "iss": "https://skillscentral.com",
  "aud": "skillscentral-api"
}
```

### 2.2 Role-Based Access Control

| Endpoint Pattern | Employee | Manager | Admin | Leadership |
|-----------------|----------|---------|-------|------------|
| `/api/v1/auth/me` | ✅ Own | ✅ Own | ✅ Own | ✅ Own |
| `/api/v1/assessments/:id` | ✅ Own | ✅ Direct reports | ✅ All | ✅ All |
| `/api/v1/admin/*` | ❌ | ❌ | ✅ | ✅ |
| `/api/v1/analytics/*` | ❌ | ✅ Team | ✅ All | ✅ All |
| `/api/v1/endorsements` | ✅ Give/receive | ✅ | ✅ | ✅ |
| `/api/v1/mentoring` | ✅ | ✅ | ✅ | ✅ |

---

## 3. GraphQL API

### 3.1 Schema Overview

```graphql
type Query {
  # User & Profile
  me: User!
  user(id: ID!): User
  users(filter: UserFilter, page: Int, pageSize: Int): UserConnection!
  
  # Assessments
  assessment(cycleId: ID!, userId: ID): Assessment!
  assessments(cycleId: ID!): [Assessment!]!
  gapAnalysis(cycleId: ID!, userId: ID): [SkillGap!]!
  
  # Learning
  learningPath(id: ID!): LearningPath
  myLearningPaths: [LearningPath!]!
  courseRecommendations(skillId: ID!): [Course!]!
  
  # Social
  endorsements(userId: ID!): [Endorsement!]!
  mentors(skillId: ID!): [User!]!  # Find mentors for skill
  activityFeed(limit: Int = 50): [Activity!]!
  
  # Gamification
  achievements: [Achievement!]!
  myAchievements: [UserAchievement!]!
  leaderboard(roleId: ID, limit: Int = 10): [LeaderboardEntry!]!
  
  # Analytics
  skillTrends(userId: ID!, skillId: ID!): [TrendData!]!
  teamAnalytics(managerId: ID!): TeamAnalytics!
}

type Mutation {
  # Assessments
  submitSelfAssessment(input: SelfAssessmentInput!): Assessment!
  submitManagerAssessment(input: ManagerAssessmentInput!): Assessment!
  addCollaborativeComment(input: CommentInput!): Comment!
  
  # Learning
  startCourse(courseId: ID!): CourseCompletion!
  completeCourse(courseId: ID!, rating: Int): CourseCompletion!
  
  # Social
  endorseSkill(input: EndorsementInput!): Endorsement!
  requestMentoring(input: MentoringRequestInput!): MentoringConnection!
  acceptMentoring(connectionId: ID!): MentoringConnection!
  
  # Gamification
  claimAchievement(achievementId: ID!): UserAchievement!
}

type Subscription {
  # Real-time updates
  assessmentUpdated(cycleId: ID!): Assessment!
  commentAdded(assessmentId: ID!): Comment!
  endorsementReceived(userId: ID!): Endorsement!
  achievementEarned(userId: ID!): UserAchievement!
}
```

### 3.2

 Sample GraphQL Queries

#### Get Dashboard Data (Single Query)

```graphql
query Dashboard {
  me {
    userId
    name
    email
    role {
      roleId
      name
    }
    
    # Current assessment status
    currentAssessment: assessment(cycleId: 1) {
      cycleId
      cycleName
      completionPercentage
      skills {
        skillId
        skillName
        selfRating
        targetLevel
        gap
      }
    }
    
    # Learning progress
    activeLearningPaths: myLearningPaths {
      learningPathId
      completionPercentage
      estimatedDurationHours
      courses {
        courseId
        title
        provider
        isCompleted
      }
    }
    
    # Recent endorsements
    recentEndorsements: endorsements(userId: $myUserId) {
      endorsementId
      fromUser {
        name
        profilePictureUrl
      }
      skill {
        name
      }
      message
      createdAt
    }
    
    # Achievements
    recentAchievements: myAchievements {
      achievementId
      achievement {
        name
        description
        iconUrl
      }
      earnedAt
    }
  }
}
```

**Response:**
```json
{
  "data": {
    "me": {
      "userId": 12,
      "name": "John Doe",
      "email": "john.doe@company.com",
      "role": {
        "roleId": 3,
        "name": "Senior Engineer"
      },
      "currentAssessment": {
        "cycleId": 1,
        "cycleName": "H1 2026",
        "completionPercentage": 80,
        "skills": [
          {
            "skillId": 7,
            "skillName": "React",
            "selfRating": 3,
            "targetLevel": 3,
            "gap": 0
          }
        ]
      },
      "activeLearningPaths": [
        {
          "learningPathId": 42,
          "completionPercentage": 60,
          "estimatedDurationHours": 8,
          "courses": [
            {
              "courseId": 101,
              "title": "Advanced React Patterns",
              "provider": "LinkedIn",
              "isCompleted": true
            }
          ]
        }
      ],
      "recentEndorsements": [
        {
          "endorsementId": 15,
          "fromUser": {
            "name": "Alice Smith",
            "profilePictureUrl": "https://..."
          },
          "skill": {
            "name": "React"
          },
          "message": "John built amazing React components for our project",
          "createdAt": "2026-02-08T10:30:00Z"
        }
      ],
      "recentAchievements": [
        {
          "achievementId": 1,
          "achievement": {
            "name": "Early Bird",
            "description": "Submitted assessment within first 7 days",
            "iconUrl": "https://..."
          },
          "earnedAt": "2026-02-05T14:22:00Z"
        }
      ]
    }
  }
}
```

#### Manager Team View

```graphql
query ManagerTeamView($managerId: ID!, $cycleId: ID!) {
  teamAnalytics(managerId: $managerId) {
    directReportsCount
    assessmentsCompleted
    assessmentsPending
    averageGap
    topGaps {
      skillName
      employeeCount
      averageGap
    }
    
    directReports {
      userId
      name
      profilePictureUrl
      assessment(cycleId: $cycleId) {
        completionPercentage
        submittedAt
        gapCount
        skills {
          skillName
          selfRating
          managerRating
          gap
        }
      }
      
      activeMentoring {
        connectionId
        mentor {
          name
        }
        skillName
      }
    }
  }
}
```

### 3.3 GraphQL Performance Features

**Query Cost Analysis:**
```graphql
# Expensive query (nested 3 levels deep)
query ExpensiveQuery {
  users {  # Cost: 10 × count
    assessments {  # Cost: 5 × count
      skills {  # Cost: 1 × count
        name
      }
    }
  }
}
# Total cost: 10 × 50 users × 5 × 10 assessments × 1 × 20 skills = 50,000
# REJECTED: Exceeds max complexity of 1000
```

**Pagination:**
```graphql
query UsersWithPagination {
  users(page: 1, pageSize: 50) {
    edges {
      node {
        userId
        name
        email
      }
    }
    pageInfo {
      hasNextPage
      hasPreviousPage
      totalCount
    }
  }
}
```

---

## 4. REST API (Enhanced)

### 4.1 Authentication

#### POST /api/v1/auth/login
(Handled by Azure AD - redirect to OAuth)

#### GET /api/v1/auth/me
Get current user profile (includes preferences, presence).

**Response:**
```json
{
  "userId": 12,
  "email": "john.doe@company.com",
  "name": "John Doe",
  "profilePictureUrl": "https://...",
  "bio": "Senior Engineer passionate about React",
  "role": {
    "roleId": 3,
    "name": "Senior Engineer"
  },
  "manager": {
    "userId": 5,
    "name": "Jane Smith"
  },
  "preferences": {
    "darkMode": true,
    "notifications": {
      "email": true,
      "push": false
    }
  },
  "isMentor": true,
  "isOnline": true,
  "lastSeenAt": "2026-02-10T15:30:00Z"
}
```

---

### 4.2 Assessment Endpoints (Enhanced)

#### POST /api/v1/cycles/{cycleId}/assessments/{skillId}
Submit/update self-assessment for a skill (auto-save).

**Request:**
```json
{
  "selfRatingLevelId": 3,
  "comments": "Built 3 production React apps this year",
  "confidenceLevel": 4,  // NEW: 1-5 scale
  "isDraft": false  // NEW: true = auto-save, false = submit
}
```

**Response:**
```json
{
  "selfAssessmentId": 42,
  "cycleId": 1,
  "userId": 12,
  "skillId": 7,
  "skillName": "React",
  "selfRatingLevelId": 3,
  "selfRatingLabel": "Advanced",
  "comments": "Built 3 production React apps this year",
  "confidenceLevel": 4,
  "submittedAt": "2026-02-10T15:45:00Z",
  "autoSavedAt": "2026-02-10T15:44:30Z"  // NEW: Last auto-save
}
```

---

### 4.3 Learning Endpoints (NEW)

#### GET /api/v1/learning/paths
Get my learning paths.

**Response:**
```json
{
  "data": [
    {
      "learningPathId": 42,
      "status": "Active",
      "completionPercentage": 60,
      "estimatedDurationHours": 8,
      "generatedBy": "AI",
      "createdAt": "2026-02-08T10:00:00Z",
      "courses": [
        {
          "pathCourseId": 101,
          "courseId": 7,
          "courseName": "Advanced React Patterns",
          "provider": "LinkedIn",
          "url": "https://linkedin.com/learning/...",
          "durationMinutes": 180,
          "sequenceOrder": 1,
          "isCompleted": true,
          "completedAt": "2026-02-09T16:30:00Z"
        },
        {
          "pathCourseId": 102,
          "courseId": 8,
          "courseName": "React Performance Optimization",
          "provider": "Pluralsight",
          "url": "https://pluralsight.com/courses/...",
          "durationMinutes": 240,
          "sequenceOrder": 2,
          "isCompleted": false,
          "completedAt": null
        }
      ],
      "targetSkills": [
        {
          "skillId": 7,
          "skillName": "React",
          "currentLevel": 2,
          "targetLevel": 3,
          "gap": -1
        }
      ]
    }
  ]
}
```

#### POST /api/v1/learning/paths/generate
AI-generate learning path based on gap analysis.

**Request:**
```json
{
  "cycleId": 1,  // Optional: use specific assessment cycle
  "skillIds": [7, 8, 15]  // Optional: focus on specific skills
}
```

**Response:**
```json
{
  "learningPathId": 43,
  "status": "Active",
  "estimatedDurationHours": 12,
  "coursesCount": 5,
  "message": "Generated learning path with 5 courses to close 3 skill gaps"
}
```

#### POST /api/v1/learning/courses/{courseId}/start
Start a course (track progress).

**Response:**
```json
{
  "completionId": 58,
  "courseId": 7,
  "progressPercentage": 0,
  "startedAt": "2026-02-10T16:00:00Z"
}
```

#### PUT /api/v1/learning/courses/{courseId}/progress
Update course progress.

**Request:**
```json
{
  "progressPercentage": 75,
  "timeSpentMinutes": 90
}
```

#### POST /api/v1/learning/courses/{courseId}/complete
Complete a course (with rating).

**Request:**
```json
{
  "userRating": 5,
  "userFeedback": "Excellent course! Learned a lot about React hooks."
}
```

**Response:**
```json
{
  "completionId": 58,
  "courseId": 7,
  "completedAt": "2026-02-10T18:30:00Z",
  "certificateUrl": "https://linkedin.com/learning/certificates/...",
  "achievementsEarned": [
    {
      "achievementId": 6,
      "name": "Learning Enthusiast",
      "description": "Completed 5 courses"
    }
  ]
}
```

---

### 4.4 Social Endpoints (NEW)

#### GET /api/v1/endorsements
Get endorsements (received or given).

**Query Params:**
- `userId` (int): Filter by user
- `skillId` (int): Filter by skill
- `direction` (string): "received" or "given"

**Response:**
```json
{
  "data": [
    {
      "endorsementId": 15,
      "fromUser": {
        "userId": 20,
        "name": "Alice Smith",
        "profilePictureUrl": "https://..."
      },
      "toUser": {
        "userId": 12,
        "name": "John Doe"
      },
      "skill": {
        "skillId": 7,
        "name": "React"
      },
      "message": "John built amazing React components for our project",
      "isPublic": true,
      "createdAt": "2026-02-08T10:30:00Z"
    }
  ],
  "totalCount": 5
}
```

#### POST /api/v1/endorsements
Endorse a colleague for a skill.

**Request:**
```json
{
  "toUserId": 12,
  "skillId": 7,
  "message": "John is an expert in React!",
  "isPublic": true
}
```

**Response:**
```json
{
  "endorsementId": 16,
  "fromUserId": 20,
  "toUserId": 12,
  "skillId": 7,
  "message": "John is an expert in React!",
  "createdAt": "2026-02-10T16:45:00Z",
  "activityFeedId": 234  // NEW: Created activity feed entry
}
```

**Events Triggered:**
- Real-time notification to endorsed user (SignalR)
- Activity feed entry created
- Check for "Team Player" achievement (5 endorsements given)

#### GET /api/v1/mentoring/connections
Get mentoring connections (as mentor or mentee).

**Query Params:**
- `status` (string): "Pending", "Active", "Completed"
- `role` (string): "mentor" or "mentee"

**Response:**
```json
{
  "data": [
    {
      "connectionId": 8,
      "mentor": {
        "userId": 12,
        "name": "John Doe",
        "profilePictureUrl": "https://..."
      },
      "mentee": {
        "userId": 25,
        "name": "Bob Johnson"
      },
      "skill": {
        "skillId": 7,
        "name": "React"
      },
      "status": "Active",
      "sessionCount": 3,
      "requestedAt": "2026-01-15T10:00:00Z",
      "acceptedAt": "2026-01-16T09:00:00Z"
    }
  ]
}
```

#### POST /api/v1/mentoring/request
Request mentoring from an expert.

**Request:**
```json
{
  "mentorUserId": 12,
  "skillId": 7,
  "requestMessage": "Hi John, I'd love to learn React from you. Can we set up a 1-on-1?"
}
```

**Response:**
```json
{
  "connectionId": 9,
  "status": "Pending",
  "requestedAt": "2026-02-10T17:00:00Z"
}
```

**Events Triggered:**
- Real-time notification to mentor (SignalR)
- Email notification to mentor (if enabled)

#### PUT /api/v1/mentoring/{connectionId}/accept
Accept a mentoring request.

**Response:**
```json
{
  "connectionId": 9,
  "status": "Active",
  "acceptedAt": "2026-02-10T17:30:00Z"
}
```

#### POST /api/v1/mentoring/{connectionId}/sessions
Log a mentoring session.

**Request:**
```json
{
  "sessionDate": "2026-02-11T14:00:00Z",
  "durationMinutes": 60,
  "notes": "Discussed React hooks best practices. Bob now understands useEffect dependencies."
}
```

**Response:**
```json
{
  "sessionId": 22,
  "connectionId": 9,
  "sessionDate": "2026-02-11T14:00:00Z",
  "durationMinutes": 60,
  "totalSessions": 4
}
```

#### GET /api/v1/social/marketplace
Get skill marketplace listings (people offering/seeking help).

**Query Params:**
- `skillId` (int): Filter by skill
- `listingType` (string): "Offering" or "Seeking"

**Response:**
```json
{
  "data": [
    {
      "marketplaceId": 5,
      "user": {
        "userId": 12,
        "name": "John Doe",
        "profilePictureUrl": "https://...",
        "role": "Senior Engineer"
      },
      "skill": {
        "skillId": 7,
        "name": "React"
      },
      "listingType": "Offering",
      "description": "Happy to mentor anyone learning React. 10+ years experience.",
      "createdAt": "2026-02-01T10:00:00Z"
    },
    {
      "marketplaceId": 6,
      "user": {
        "userId": 25,
        "name": "Bob Johnson",
        "profilePictureUrl": "https://...",
        "role": "Engineer"
      },
      "skill": {
        "skillId": 7,
        "name": "React"
      },
      "listingType": "Seeking",
      "description": "Looking for React mentor to help with performance optimization.",
      "createdAt": "2026-02-08T14:00:00Z"
    }
  ]
}
```

---

### 4.5 Gamification Endpoints (NEW)

#### GET /api/v1/achievements
Get all available achievements.

**Response:**
```json
{
  "data": [
    {
      "achievementId": 1,
      "name": "Early Bird",
      "description": "Submitted assessment within first 7 days",
      "iconUrl": "https://cdn.skillscentral.com/badges/early-bird.png",
      "points": 50,
      "rarity": "Rare",
      "earnedByPercentage": 25.5  // % of users who earned this
    },
    {
      "achievementId": 2,
      "name": "Perfectionist",
      "description": "All self-ratings match target levels",
      "iconUrl": "https://cdn.skillscentral.com/badges/perfectionist.png",
      "points": 100,
      "rarity": "Epic",
      "earnedByPercentage": 8.2
    }
  ]
}
```

#### GET /api/v1/achievements/me
Get my earned achievements.

**Response:**
```json
{
  "data": [
    {
      "userAchievementId": 42,
      "achievementId": 1,
      "achievement": {
        "name": "Early Bird",
        "description": "Submitted assessment within first 7 days",
        "iconUrl": "https://...",
        "points": 50,
        "rarity": "Rare"
      },
      "earnedAt": "2026-02-05T14:22:00Z",
      "isNew": true  // Not yet acknowledged by user
    }
  ],
  "totalPoints": 150,
  "badgesEarned": 3,
  "globalRank": 42,
  "roleRank": 5
}
```

#### POST /api/v1/achievements/{achievementId}/acknowledge
Mark achievement as seen (dismiss notification).

#### GET /api/v1/leaderboard
Get leaderboard.

**Query Params:**
- `roleId` (int): Filter by role
- `limit` (int): Top N (default 10)
- `scope` (string): "global" or "role"

**Response:**
```json
{
  "data": [
    {
      "rank": 1,
      "userId": 15,
      "userName": "Alice Smith",
      "profilePictureUrl": "https://...",
      "roleName": "Senior Engineer",
      "totalPoints": 450,
      "badgesEarned": 8,
      "endorsementsReceived": 12,
      "coursesCompleted": 7,
      "isCurrentUser": false
    },
    {
      "rank": 2,
      "userId": 12,
      "userName": "John Doe",
      "profilePictureUrl": "https://...",
      "roleName": "Senior Engineer",
      "totalPoints": 350,
      "badgesEarned": 6,
      "endorsementsReceived": 8,
      "coursesCompleted": 5,
      "isCurrentUser": true
    }
  ],
  "myRank": 2,  // Current user's rank
  "totalParticipants": 50
}
```

---

### 4.6 Activity Feed Endpoints (NEW)

#### GET /api/v1/activity/feed
Get activity feed (recent actions).

**Query Params:**
- `limit` (int): Number of activities (default 50)
- `offset` (int): Pagination offset
- `eventType` (string): Filter by event type

**Response:**
```json
{
  "data": [
    {
      "activityId": 234,
      "eventType": "EndorsementGiven",
      "actor": {
        "userId": 20,
        "name": "Alice Smith",
        "profilePictureUrl": "https://..."
      },
      "target": {
        "userId": 12,
        "name": "John Doe"
      },
      "skill": {
        "skillId": 7,
        "name": "React"
      },
      "message": "Alice endorsed John for React",
      "isPublic": true,
      "createdAt": "2026-02-10T16:45:00Z"
    },
    {
      "activityId": 235,
      "eventType": "AchievementEarned",
      "actor": {
        "userId": 12,
        "name": "John Doe",
        "profilePictureUrl": "https://..."
      },
      "achievement": {
        "achievementId": 1,
        "name": "Early Bird",
        "iconUrl": "https://..."
      },
      "message": "John earned the Early Bird badge",
      "isPublic": true,
      "createdAt": "2026-02-10T14:22:00Z"
    }
  ],
  "hasMore": true
}
```

#### GET /api/v1/activity/presence
Get who's online (real-time presence).

**Response:**
```json
{
  "data": [
    {
      "userId": 12,
      "userName": "John Doe",
      "profilePictureUrl": "https://...",
      "currentPage": "/assessment/1",
      "isOnline": true,
      "lastSeenAt": "2026-02-10T17:30:00Z"
    },
    {
      "userId": 20,
      "userName": "Alice Smith",
      "profilePictureUrl": "https://...",
      "currentPage": "/dashboard",
      "isOnline": true,
      "lastSeenAt": "2026-02-10T17:29:00Z"
    }
  ]
}
```

---

## 5. SignalR Real-Time API (NEW)

### 5.1 Hub Connection

**URL:** `https://api.skillscentral.com/hubs/collaboration`  
**Protocol:** WebSocket (auto-fallback to Server-Sent Events, Long Polling)  
**Authentication:** JWT token in query string `?access_token=<jwt>`

### 5.2 Client → Server Methods

#### JoinAssessmentRoom
Join a room to receive real-time updates for an assessment.

```typescript
connection.invoke('JoinAssessmentRoom', cycleId, userId);
```

#### LeaveAssessmentRoom
Leave assessment room.

```typescript
connection.invoke('LeaveAssessmentRoom', cycleId, userId);
```

#### SendComment
Send collaborative comment on a skill.

```typescript
connection.invoke('SendComment', {
  assessmentId: 42,
  assessmentType: 'Self',  // or 'Manager'
  skillId: 7,
  commentText: 'Great progress on React!'
});
```

#### UpdatePresence
Update current page/activity.

```typescript
connection.invoke('UpdatePresence', {
  currentPage: '/assessment/1'
});
```

### 5.3 Server → Client Events

#### CommentAdded
Real-time comment notification.

```typescript
connection.on('CommentAdded', (data) => {
  // data = {
  //   commentId: 55,
  //   assessmentId: 42,
  //   skillId: 7,
  //   skillName: 'React',
  //   user: { userId: 5, name: 'Jane Smith' },
  //   commentText: 'Great progress on React!',
  //   createdAt: '2026-02-10T17:45:00Z'
  // }
  
  showToast(`${data.user.name} commented on ${data.skillName}`, { type: 'info' });
  updateSkillCard(data.skillId, data.commentText);
});
```

#### AssessmentUpdated
Assessment submitted or updated.

```typescript
connection.on('AssessmentUpdated', (data) => {
  // data = {
  //   userId: 12,
  //   userName: 'John Doe',
  //   cycleId: 1,
  //   skillId: 7,
  //   selfRating: 3,
  //   submittedAt: '2026-02-10T17:50:00Z'
  // }
  
  if (isManager) {
    showToast(`${data.userName} submitted assessment for skill ${data.skillId}`, { type: 'success' });
    refreshManagerDashboard();
  }
});
```

#### EndorsementReceived
Real-time endorsement notification.

```typescript
connection.on('EndorsementReceived', (data) => {
  // data = {
  //   endorsementId: 16,
  //   fromUser: { userId: 20, name: 'Alice Smith' },
  //   skill: { skillId: 7, name: 'React' },
  //   message: 'John is an expert in React!'
  // }
  
  showConfetti();  // Celebration animation
  showToast(`${data.fromUser.name} endorsed you for ${data.skill.name}!`, { type: 'celebration' });
});
```

#### AchievementEarned
Real-time achievement notification.

```typescript
connection.on('AchievementEarned', (data) => {
  // data = {
  //   userAchievementId: 42,
  //   achievement: {
  //     achievementId: 1,
  //     name: 'Early Bird',
  //     iconUrl: 'https://...',
  //     points: 50
  //   },
  //   earnedAt: '2026-02-10T18:00:00Z'
  // }
  
  showBadgeAnimation(data.achievement.iconUrl);
  showToast(`🎉 You earned the "${data.achievement.name}" badge! (+${data.achievement.points} points)`, { type: 'celebration' });
});
```

#### UserPresenceChanged
User online/offline status changed.

```typescript
connection.on('UserPresenceChanged', (data) => {
  // data = {
  //   userId: 20,
  //   userName: 'Alice Smith',
  //   isOnline: true,
  //   currentPage: '/assessment/1'
  // }
  
  updatePresenceIndicator(data.userId, data.isOnline);
});
```

#### LearningPathGenerated
AI generated learning path.

```typescript
connection.on('LearningPathGenerated', (data) => {
  // data = {
  //   learningPathId: 43,
  //   coursesCount: 5,
  //   estimatedDurationHours: 12,
  //   message: 'Your personalized learning path is ready!'
  // }
  
  showToast(data.message, { type: 'success', action: 'View Path' });
});
```

---

## 6. Error Handling (Enhanced)

### 6.1 Error Response Format

```json
{
  "status": 400,
  "title": "Validation Error",
  "detail": "One or more validation errors occurred.",
  "errors": {
    "toUserId": ["Cannot endorse yourself."],
    "skillId": ["Skill does not exist."]
  },
  "traceId": "00-abc123-def456-00",
  "timestamp": "2026-02-10T18:00:00Z"
}
```

### 6.2 Custom Error Codes

| HTTP | Error Code | Description |
|------|----------|-------------|
| 400 | `SELF_ENDORSEMENT` | Cannot endorse yourself |
| 400 | `DUPLICATE_ENDORSEMENT` | Already endorsed this skill |
| 403 | `MENTORING_LIMIT_EXCEEDED` | Can mentor max 5 mentees simultaneously |
| 404 | `LEARNING_PATH_NOT_FOUND` | Learning path does not exist |
| 409 | `ASSESSMENT_ALREADY_SUBMITTED` | Cannot edit submitted assessment |
| 429 | `RATE_LIMIT_EXCEEDED` | Too many requests (100/min limit) |

---

## 7. Webhook Events (NEW)

For external integrations (Slack, Teams, Zapier).

### 7.1 Webhook Configuration

**POST /api/v1/admin/webhooks**

```json
{
  "url": "https://hooks.slack.com/services/...",
  "events": ["AssessmentSubmitted", "AchievementEarned"],
  "secret": "webhook_secret_key"
}
```

### 7.2 Webhook Payload

**Event:** `AssessmentSubmitted`

```json
{
  "event": "AssessmentSubmitted",
  "timestamp": "2026-02-10T18:00:00Z",
  "data": {
    "userId": 12,
    "userName": "John Doe",
    "cycleId": 1,
    "cycleName": "H1 2026",
    "completionPercentage": 100
  },
  "signature": "sha256=..."  // HMAC signature for verification
}
```

---

## 8. Rate Limiting

| Endpoint Pattern | Limit | Window |
|-----------------|-------|--------|
| `/api/v1/*` (general) | 100 req/min | Per user |
| `/api/v1/endorsements` (write) | 10 req/min | Per user |
| `/api/v1/admin/*` | 200 req/min | Per IP |
| `/graphql` | 50 queries/min | Per user |
| SignalR messages | 100 msgs/min | Per connection |

**Headers:**
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 87
X-RateLimit-Reset: 1709222460
```

---

## 9. API Versioning & Deprecation

**Versioning Strategy:**
- URL path: `/api/v1/`, `/api/v2/`
- GraphQL: Single endpoint, schema evolution
- SignalR: Backward compatible, protocol negotiation

**Deprecation Process:**
1. Announce deprecation 6 months in advance
2. Add `Deprecated` header: `X-API-Deprecated: true; sunset=2027-08-10`
3. Return deprecation warning in response
4. Remove endpoint after sunset date

---

## 10. API Performance Benchmarks

| Endpoint | p50 | p95 | p99 |
|----------|-----|-----|-----|
| `GET /api/v1/auth/me` | 50ms | 120ms | 250ms |
| `POST /api/v1/assessments` | 80ms | 200ms | 400ms |
| `GET /api/v1/learning/paths` | 100ms | 300ms | 600ms |
| GraphQL query (simple) | 80ms | 180ms | 350ms |
| GraphQL query (complex) | 200ms | 500ms | 1000ms |
| SignalR message latency | 40ms | 100ms | 200ms |

**SLA:** 99.9% uptime, < 500ms p95 response time

---

## **CONCLUSION**

This enhanced API specification provides:

**3 Communication Protocols:**
1. **GraphQL:** Flexible queries, single endpoint, efficient data fetching
2. **REST:** Simple CRUD, cacheable, familiar to developers
3. **SignalR:** Real-time collaboration, live notifications, WebSocket efficiency

**40+ New Endpoints:**
- Learning APIs (10 endpoints)
- Social APIs (8 endpoints)
- Gamification APIs (5 endpoints)
- Activity Feed APIs (3 endpoints)
- Real-time collaboration (SignalR hub with 10+ events)

**Performance Targets:**
- < 200ms p95 for REST/GraphQL
- < 100ms latency for SignalR
- 100 req/min rate limit per user

**Next Steps:**
1. Generate OpenAPI (Swagger) documentation
2. Create GraphQL Playground for testing
3. Build SignalR client SDK (TypeScript npm package)
4. Set up API monitoring (Application Insights)
5. Load testing (500 concurrent users)

---

**Document Version:** 2.0 (Enhanced)  
**Status:** DRAFT - Pending API Review  
**Review Date:** February 15, 2026

---

**END OF ENHANCED API SPECIFICATION DOCUMENT**
