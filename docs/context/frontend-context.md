# Frontend Context - SKILLS_CENTRAL

**Purpose:** Reference this document ONLY when working on frontend UI, React components, or styling.  
**Last Updated:** February 11, 2026  
**DO NOT load this context for backend or database work.**

---

## Frontend Technology Stack

- **Framework:** React 18.2+ with TypeScript
- **Build Tool:** Vite or Create React App (TBD)
- **State Management:** TBD (Redux Toolkit / Context API / Zustand)
- **UI Library:** TBD (Material-UI / Tailwind CSS / Custom)
- **Forms:** TBD (React Hook Form / Formik)
- **Routing:** React Router v6
- **HTTP Client:** Axios or Fetch API
- **Testing:** Jest, React Testing Library

---

## Project Structure

```
src/
├── components/                    # Reusable components
│   ├── common/                    # Shared components
│   │   ├── Button.tsx
│   │   ├── Card.tsx
│   │   ├── Badge.tsx
│   │   └── RatingButtons.tsx     # Dynamic 1-N rating component
│   ├── layout/                    # Layout components
│   │   ├── Header.tsx
│   │   ├── Sidebar.tsx
│   │   └── Footer.tsx
│   └── assessment/                # Feature-specific components
│       ├── AssessmentCard.tsx
│       ├── SkillRating.tsx
│       └── AssessmentList.tsx
├── pages/                         # Route pages
│   ├── admin/
│   │   ├── ProductsPage.tsx
│   │   ├── SkillsPage.tsx
│   │   └── RolesPage.tsx
│   ├── employee/
│   │   ├── DashboardPage.tsx
│   │   ├── AssessmentPage.tsx
│   │   └── AssessmentHistoryPage.tsx
│   └── manager/
│       ├── ManagerDashboardPage.tsx
│       ├── PendingReviewsPage.tsx
│       └── ReviewAssessmentPage.tsx
├── services/                      # API service layer
│   ├── api.ts                     # Axios instance configuration
│   ├── assessmentService.ts       # Assessment API calls
│   ├── managerService.ts          # Manager API calls
│   └── adminService.ts            # Admin API calls
├── types/                         # TypeScript type definitions
│   ├── Assessment.ts
│   ├── Skill.ts
│   ├── User.ts
│   └── ApiResponse.ts
├── hooks/                         # Custom React hooks
│   ├── useAuth.ts                 # Authentication hook
│   ├── useAssessment.ts           # Assessment data hook
│   └── useApi.ts                  # Generic API hook
├── utils/                         # Utility functions
│   ├── dateFormatter.ts
│   ├── validation.ts
│   └── constants.ts
├── styles/                        # Global styles
│   ├── global.css
│   ├── variables.css
│   └── theme.ts                   # Theme configuration
├── App.tsx                        # Root component
├── router.tsx                     # Route configuration
└── main.tsx                       # Application entry point
```

---

## TypeScript Type Definitions

### Core Types

```typescript
// types/Assessment.ts
export enum AssessmentStatus {
  Draft = 'Draft',
  Submitted = 'Submitted',
  UnderReview = 'UnderReview',
  Reviewed = 'Reviewed'
}

export interface Assessment {
  assessmentId: number;
  userId: number;
  roleId: number;
  roleName: string;
  status: AssessmentStatus;
  submittedDate?: string;
  createdDate: string;
  modifiedDate: string;
  skillCount: number;
  ratedSkillCount: number;
}

export interface AssessmentSkill {
  assessmentSkillId: number;
  assessmentId: number;
  skillId: number;
  skillName: string;
  ratingScaleMax: number;      // Dynamic: 3-10
  selfRating?: number;          // 1 to ratingScaleMax
  employeeComments?: string;
}

export interface CreateAssessmentRequest {
  roleId: number;
}

export interface UpdateSkillRatingRequest {
  selfRating: number;
  employeeComments?: string;
}
```

```typescript
// types/Skill.ts
export interface Skill {
  skillId: number;
  productId: number;
  name: string;
  description?: string;
  ratingScaleMax: number;       // Default 5, can be 3-10
  isActive: boolean;
}

export interface Role {
  roleId: number;
  productId: number;
  name: string;
  description?: string;
  isActive: boolean;
}

export interface RoleSkill {
  roleSkillId: number;
  roleId: number;
  skillId: number;
  skillName: string;
  ratingScaleMax: number;
  isMandatory: boolean;
}
```

```typescript
// types/User.ts
export interface User {
  userId: number;
  email: string;
  firstName: string;
  lastName: string;
  managerId?: number;
  coManagerId?: number;
  isActive: boolean;
  isSystemAdmin: boolean;
}

export interface ManagerReview {
  managerReviewId: number;
  assessmentId: number;
  managerId: number;
  managerName: string;
  employeeName: string;
  status: ReviewStatus;
  overallComments?: string;
  reviewDate?: string;
}

export enum ReviewStatus {
  Pending = 'Pending',
  InProgress = 'InProgress',
  Completed = 'Completed'
}
```

```typescript
// types/ApiResponse.ts
export interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: {
    code: string;
    message: string;
    details?: Array<{
      field: string;
      issue: string;
    }>;
  };
  meta: {
    timestamp: string;
    requestId: string;
  };
}

export interface PaginatedResponse<T> {
  success: boolean;
  data: T[];
  pagination: {
    page: number;
    pageSize: number;
    totalCount: number;
    totalPages: number;
    hasNext: boolean;
    hasPrevious: boolean;
  };
}
```

---

## API Service Layer

### Axios Configuration

```typescript
// services/api.ts
import axios, { AxiosInstance, AxiosError } from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:5001/api';

export const apiClient: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
    'X-API-Version': '1.0'
  }
});

// Request interceptor (add auth token when available)
apiClient.interceptors.request.use(
  (config) => {
    // TODO: Add JWT token from auth context
    const userId = localStorage.getItem('userId'); // Temporary dev
    if (userId) {
      config.headers['X-User-Id'] = userId;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Response interceptor (handle errors globally)
apiClient.interceptors.response.use(
  (response) => response.data, // Return only data portion
  (error: AxiosError<ApiResponse<unknown>>) => {
    if (error.response?.data?.error) {
      // API returned structured error
      throw new Error(error.response.data.error.message);
    }
    throw new Error('An unexpected error occurred');
  }
);
```

### Assessment Service

```typescript
// services/assessmentService.ts
import { apiClient } from './api';
import {
  Assessment,
  AssessmentSkill,
  CreateAssessmentRequest,
  UpdateSkillRatingRequest,
  ApiResponse
} from '../types';

export const assessmentService = {
  // Get user's assessments
  async getMyAssessments(): Promise<Assessment[]> {
    const response = await apiClient.get<ApiResponse<Assessment[]>>('/assessments');
    return response.data || [];
  },

  // Get specific assessment
  async getAssessmentById(assessmentId: number): Promise<Assessment> {
    const response = await apiClient.get<ApiResponse<Assessment>>(
      `/assessments/${assessmentId}`
    );
    return response.data!;
  },

  // Create new assessment
  async createAssessment(request: CreateAssessmentRequest): Promise<Assessment> {
    const response = await apiClient.post<ApiResponse<Assessment>>(
      '/assessments',
      request
    );
    return response.data!;
  },

  // Get assessment skills
  async getAssessmentSkills(assessmentId: number): Promise<AssessmentSkill[]> {
    const response = await apiClient.get<ApiResponse<AssessmentSkill[]>>(
      `/assessments/${assessmentId}/skills`
    );
    return response.data || [];
  },

  // Update skill rating
  async updateSkillRating(
    assessmentId: number,
    skillId: number,
    request: UpdateSkillRatingRequest
  ): Promise<AssessmentSkill> {
    const response = await apiClient.put<ApiResponse<AssessmentSkill>>(
      `/assessments/${assessmentId}/skills/${skillId}`,
      request
    );
    return response.data!;
  },

  // Submit assessment
  async submitAssessment(assessmentId: number): Promise<Assessment> {
    const response = await apiClient.post<ApiResponse<Assessment>>(
      `/assessments/${assessmentId}/submit`
    );
    return response.data!;
  },

  // Delete assessment (draft only)
  async deleteAssessment(assessmentId: number): Promise<void> {
    await apiClient.delete(`/assessments/${assessmentId}`);
  }
};
```

### Manager Service

```typescript
// services/managerService.ts
import { apiClient } from './api';
import { Assessment, User, ManagerReview, ApiResponse } from '../types';

export const managerService = {
  // Get direct reports (primary + co-manager)
  async getDirectReports(): Promise<User[]> {
    const response = await apiClient.get<ApiResponse<User[]>>(
      '/manager/direct-reports'
    );
    return response.data || [];
  },

  // Get pending reviews
  async getPendingReviews(): Promise<Assessment[]> {
    const response = await apiClient.get<ApiResponse<Assessment[]>>(
      '/manager/pending-reviews'
    );
    return response.data || [];
  },

  // Create review
  async createReview(
    assessmentId: number,
    overallComments?: string
  ): Promise<ManagerReview> {
    const response = await apiClient.post<ApiResponse<ManagerReview>>(
      `/manager/assessments/${assessmentId}/reviews`,
      { overallComments }
    );
    return response.data!;
  },

  // Update manager rating for skill
  async updateSkillRating(
    reviewId: number,
    skillId: number,
    managerRating: number,
    managerComments?: string
  ): Promise<void> {
    await apiClient.put(
      `/manager/reviews/${reviewId}/skills/${skillId}`,
      { managerRating, managerComments }
    );
  },

  // Submit review
  async submitReview(reviewId: number): Promise<ManagerReview> {
    const response = await apiClient.post<ApiResponse<ManagerReview>>(
      `/manager/reviews/${reviewId}/submit`
    );
    return response.data!;
  }
};
```

---

## Custom React Hooks

### useAssessment Hook

```typescript
// hooks/useAssessment.ts
import { useState, useEffect } from 'react';
import { Assessment, AssessmentSkill } from '../types';
import { assessmentService } from '../services/assessmentService';

export const useAssessment = (assessmentId: number) => {
  const [assessment, setAssessment] = useState<Assessment | null>(null);
  const [skills, setSkills] = useState<AssessmentSkill[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const [assessmentData, skillsData] = await Promise.all([
          assessmentService.getAssessmentById(assessmentId),
          assessmentService.getAssessmentSkills(assessmentId)
        ]);
        setAssessment(assessmentData);
        setSkills(skillsData);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load assessment');
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, [assessmentId]);

  const updateSkillRating = async (
    skillId: number,
    selfRating: number,
    employeeComments?: string
  ) => {
    try {
      const updatedSkill = await assessmentService.updateSkillRating(
        assessmentId,
        skillId,
        { selfRating, employeeComments }
      );

      // Update local state
      setSkills(prev =>
        prev.map(s => (s.skillId === skillId ? updatedSkill : s))
      );
    } catch (err) {
      throw err;
    }
  };

  const submitAssessment = async () => {
    try {
      const updated = await assessmentService.submitAssessment(assessmentId);
      setAssessment(updated);
    } catch (err) {
      throw err;
    }
  };

  return {
    assessment,
    skills,
    loading,
    error,
    updateSkillRating,
    submitAssessment
  };
};
```

### useApi Hook (Generic)

```typescript
// hooks/useApi.ts
import { useState, useEffect } from 'react';

interface UseApiOptions<T> {
  immediate?: boolean;
  onSuccess?: (data: T) => void;
  onError?: (error: Error) => void;
}

export const useApi = <T>(
  apiFunc: () => Promise<T>,
  options: UseApiOptions<T> = {}
) => {
  const { immediate = true, onSuccess, onError } = options;
  const [data, setData] = useState<T | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<Error | null>(null);

  const execute = async () => {
    try {
      setLoading(true);
      setError(null);
      const result = await apiFunc();
      setData(result);
      onSuccess?.(result);
    } catch (err) {
      const error = err instanceof Error ? err : new Error('Unknown error');
      setError(error);
      onError?.(error);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (immediate) {
      execute();
    }
  }, []);

  return { data, loading, error, refetch: execute };
};
```

---

## Reusable Components

### Dynamic Rating Buttons

```typescript
// components/common/RatingButtons.tsx
import React from 'react';

interface RatingButtonsProps {
  value?: number;                    // Current rating (1-max)
  max: number;                       // Max rating scale (3-10)
  onChange: (rating: number) => void;
  disabled?: boolean;
  labels?: string[];                 // Optional custom labels
}

export const RatingButtons: React.FC<RatingButtonsProps> = ({
  value,
  max,
  onChange,
  disabled = false,
  labels
}) => {
  // Default labels for different scales
  const getDefaultLabels = (max: number): string[] => {
    const labelMaps: Record<number, string[]> = {
      3: ['Basic', 'Intermediate', 'Advanced'],
      5: ['Beginner', 'Basic', 'Intermediate', 'Advanced', 'Expert'],
      10: ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
    };
    return labelMaps[max] || Array.from({ length: max }, (_, i) => `${i + 1}`);
  };

  const displayLabels = labels || getDefaultLabels(max);

  return (
    <div className="rating-buttons">
      {Array.from({ length: max }, (_, index) => {
        const rating = index + 1;
        const isSelected = value === rating;

        return (
          <button
            key={rating}
            type="button"
            className={`rating-btn ${isSelected ? 'selected' : ''}`}
            onClick={() => onChange(rating)}
            disabled={disabled}
            aria-label={`Rate ${displayLabels[index]}`}
          >
            <span className="rating-number">{rating}</span>
            <span className="rating-label">{displayLabels[index]}</span>
          </button>
        );
      })}
    </div>
  );
};
```

```css
/* Styles for dynamic rating buttons */
.rating-buttons {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.rating-btn {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 12px 16px;
  border: 2px solid #e0e0e0;
  border-radius: 8px;
  background: white;
  cursor: pointer;
  transition: all 0.2s ease;
  min-width: 80px;
}

.rating-btn:hover:not(:disabled) {
  border-color: #1976d2;
  background: #f5f5f5;
}

.rating-btn.selected {
  border-color: #1976d2;
  background: #1976d2;
  color: white;
}

.rating-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.rating-number {
  font-size: 20px;
  font-weight: bold;
  margin-bottom: 4px;
}

.rating-label {
  font-size: 12px;
  text-transform: uppercase;
}
```

### Assessment Card Component

```typescript
// components/assessment/AssessmentCard.tsx
import React from 'react';
import { Assessment, AssessmentStatus } from '../../types';

interface AssessmentCardProps {
  assessment: Assessment;
  onView: (id: number) => void;
  onContinue?: (id: number) => void;
  onDelete?: (id: number) => void;
}

export const AssessmentCard: React.FC<AssessmentCardProps> = ({
  assessment,
  onView,
  onContinue,
  onDelete
}) => {
  const statusBadgeClass = {
    [AssessmentStatus.Draft]: 'badge-warning',
    [AssessmentStatus.Submitted]: 'badge-info',
    [AssessmentStatus.UnderReview]: 'badge-primary',
    [AssessmentStatus.Reviewed]: 'badge-success'
  }[assessment.status];

  const isDraft = assessment.status === AssessmentStatus.Draft;
  const completionPercent = assessment.skillCount > 0
    ? Math.round((assessment.ratedSkillCount / assessment.skillCount) * 100)
    : 0;

  return (
    <div className="assessment-card">
      <div className="card-header">
        <h3>{assessment.roleName}</h3>
        <span className={`badge ${statusBadgeClass}`}>
          {assessment.status}
        </span>
      </div>

      <div className="card-body">
        <div className="progress-section">
          <div className="progress-bar">
            <div
              className="progress-fill"
              style={{ width: `${completionPercent}%` }}
            />
          </div>
          <span className="progress-text">
            {assessment.ratedSkillCount} / {assessment.skillCount} skills rated
          </span>
        </div>

        <div className="card-meta">
          <span>Created: {new Date(assessment.createdDate).toLocaleDateString()}</span>
          {assessment.submittedDate && (
            <span>Submitted: {new Date(assessment.submittedDate).toLocaleDateString()}</span>
          )}
        </div>
      </div>

      <div className="card-actions">
        {isDraft && onContinue && (
          <button className="btn btn-primary" onClick={() => onContinue(assessment.assessmentId)}>
            Continue
          </button>
        )}
        <button className="btn btn-outline" onClick={() => onView(assessment.assessmentId)}>
          View
        </button>
        {isDraft && onDelete && (
          <button className="btn btn-danger" onClick={() => onDelete(assessment.assessmentId)}>
            Delete
          </button>
        )}
      </div>
    </div>
  );
};
```

### Skill Rating Component

```typescript
// components/assessment/SkillRating.tsx
import React, { useState } from 'react';
import { AssessmentSkill } from '../../types';
import { RatingButtons } from '../common/RatingButtons';

interface SkillRatingProps {
  skill: AssessmentSkill;
  onUpdate: (skillId: number, rating: number, comments?: string) => Promise<void>;
  readonly?: boolean;
}

export const SkillRating: React.FC<SkillRatingProps> = ({
  skill,
  onUpdate,
  readonly = false
}) => {
  const [rating, setRating] = useState(skill.selfRating);
  const [comments, setComments] = useState(skill.employeeComments || '');
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleRatingChange = async (newRating: number) => {
    if (readonly) return;

    try {
      setSaving(true);
      setError(null);
      setRating(newRating);
      await onUpdate(skill.skillId, newRating, comments);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update rating');
      setRating(skill.selfRating); // Revert on error
    } finally {
      setSaving(false);
    }
  };

  const handleCommentsBlur = async () => {
    if (readonly || !rating) return;

    try {
      setSaving(true);
      await onUpdate(skill.skillId, rating, comments);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update comments');
    } finally {
      setSaving(false);
    }
  };

  return (
    <div className="skill-rating-card">
      <div className="skill-header">
        <h4>{skill.skillName}</h4>
        {skill.isMandatory && <span className="badge badge-required">Required</span>}
        {saving && <span className="badge badge-info">Saving...</span>}
      </div>

      <div className="rating-section">
        <label>Your Rating:</label>
        <RatingButtons
          value={rating}
          max={skill.ratingScaleMax}
          onChange={handleRatingChange}
          disabled={readonly || saving}
        />
      </div>

      <div className="comments-section">
        <label htmlFor={`comments-${skill.skillId}`}>Comments:</label>
        <textarea
          id={`comments-${skill.skillId}`}
          value={comments}
          onChange={(e) => setComments(e.target.value)}
          onBlur={handleCommentsBlur}
          placeholder="Share your experience with this skill..."
          rows={3}
          disabled={readonly || saving}
          maxLength={2000}
        />
        <span className="char-count">{comments.length} / 2000</span>
      </div>

      {error && <div className="error-message">{error}</div>}
    </div>
  );
};
```

---

## Page Examples

### Employee Dashboard

```typescript
// pages/employee/DashboardPage.tsx
import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Assessment } from '../../types';
import { assessmentService } from '../../services/assessmentService';
import { AssessmentCard } from '../../components/assessment/AssessmentCard';

export const DashboardPage: React.FC = () => {
  const [assessments, setAssessments] = useState<Assessment[]>([]);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const fetchAssessments = async () => {
      try {
        const data = await assessmentService.getMyAssessments();
        setAssessments(data);
      } catch (err) {
        console.error('Failed to load assessments:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchAssessments();
  }, []);

  const handleContinue = (id: number) => {
    navigate(`/assessment/${id}`);
  };

  const handleView = (id: number) => {
    navigate(`/assessment/${id}`);
  };

  const handleDelete = async (id: number) => {
    if (window.confirm('Are you sure you want to delete this assessment?')) {
      try {
        await assessmentService.deleteAssessment(id);
        setAssessments(prev => prev.filter(a => a.assessmentId !== id));
      } catch (err) {
        console.error('Failed to delete assessment:', err);
      }
    }
  };

  if (loading) return <div>Loading...</div>;

  return (
    <div className="dashboard-page">
      <header>
        <h1>My Assessments</h1>
        <button className="btn btn-primary" onClick={() => navigate('/assessment/new')}>
          Start New Assessment
        </button>
      </header>

      <div className="assessments-grid">
        {assessments.length === 0 ? (
          <div className="empty-state">
            <p>No assessments yet. Start your first assessment to track your skills!</p>
          </div>
        ) : (
          assessments.map(assessment => (
            <AssessmentCard
              key={assessment.assessmentId}
              assessment={assessment}
              onView={handleView}
              onContinue={handleContinue}
              onDelete={handleDelete}
            />
          ))
        )}
      </div>
    </div>
  );
};
```

### Assessment Page

```typescript
// pages/employee/AssessmentPage.tsx
import React from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { useAssessment } from '../../hooks/useAssessment';
import { SkillRating } from '../../components/assessment/SkillRating';
import { AssessmentStatus } from '../../types';

export const AssessmentPage: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const assessmentId = parseInt(id!);

  const {
    assessment,
    skills,
    loading,
    error,
    updateSkillRating,
    submitAssessment
  } = useAssessment(assessmentId);

  const handleSubmit = async () => {
    if (!window.confirm('Are you sure you want to submit this assessment?')) {
      return;
    }

    try {
      await submitAssessment();
      alert('Assessment submitted successfully!');
      navigate('/dashboard');
    } catch (err) {
      alert('Failed to submit assessment. Please try again.');
    }
  };

  if (loading) return <div>Loading assessment...</div>;
  if (error) return <div>Error: {error}</div>;
  if (!assessment) return <div>Assessment not found</div>;

  const isDraft = assessment.status === AssessmentStatus.Draft;
  const completionPercent = assessment.skillCount > 0
    ? Math.round((assessment.ratedSkillCount / assessment.skillCount) * 100)
    : 0;

  return (
    <div className="assessment-page">
      <header className="assessment-header">
        <div>
          <h1>{assessment.roleName} Assessment</h1>
          <span className="badge">{assessment.status}</span>
        </div>
        <div className="progress-section">
          <div className="progress-bar">
            <div className="progress-fill" style={{ width: `${completionPercent}%` }} />
          </div>
          <span>{assessment.ratedSkillCount} / {assessment.skillCount} skills rated</span>
        </div>
      </header>

      <div className="skills-list">
        {skills.map(skill => (
          <SkillRating
            key={skill.skillId}
            skill={skill}
            onUpdate={updateSkillRating}
            readonly={!isDraft}
          />
        ))}
      </div>

      <div className="assessment-actions">
        <button className="btn btn-outline" onClick={() => navigate('/dashboard')}>
          Back to Dashboard
        </button>
        {isDraft && (
          <button
            className="btn btn-primary"
            onClick={handleSubmit}
            disabled={assessment.ratedSkillCount < assessment.skillCount}
          >
            Submit Assessment
          </button>
        )}
      </div>
    </div>
  );
};
```

---

## Routing Configuration

```typescript
// router.tsx
import React from 'react';
import { createBrowserRouter, Navigate } from 'react-router-dom';
import { RootLayout } from './components/layout/RootLayout';
import { DashboardPage } from './pages/employee/DashboardPage';
import { AssessmentPage } from './pages/employee/AssessmentPage';
import { ManagerDashboardPage } from './pages/manager/ManagerDashboardPage';
import { ProductsPage } from './pages/admin/ProductsPage';

export const router = createBrowserRouter([
  {
    path: '/',
    element: <RootLayout />,
    children: [
      {
        index: true,
        element: <Navigate to="/dashboard" replace />
      },
      // Employee routes
      {
        path: 'dashboard',
        element: <DashboardPage />
      },
      {
        path: 'assessment/:id',
        element: <AssessmentPage />
      },
      // Manager routes
      {
        path: 'manager',
        children: [
          {
            index: true,
            element: <ManagerDashboardPage />
          },
          {
            path: 'review/:assessmentId',
            element: <ReviewAssessmentPage />
          }
        ]
      },
      // Admin routes
      {
        path: 'admin',
        children: [
          {
            path: 'products',
            element: <ProductsPage />
          },
          {
            path: 'skills',
            element: <SkillsPage />
          },
          {
            path: 'roles',
            element: <RolesPage />
          }
        ]
      }
    ]
  }
]);
```

---

## Styling Guidelines

### CSS Variables (Design System)

```css
/* styles/variables.css */
:root {
  /* Colors */
  --color-primary: #1976d2;
  --color-primary-dark: #1565c0;
  --color-secondary: #9c27b0;
  --color-success: #4caf50;
  --color-warning: #ff9800;
  --color-error: #f44336;
  --color-info: #2196f3;
  
  /* Neutrals */
  --color-gray-50: #fafafa;
  --color-gray-100: #f5f5f5;
  --color-gray-200: #eeeeee;
  --color-gray-300: #e0e0e0;
  --color-gray-400: #bdbdbd;
  --color-gray-500: #9e9e9e;
  --color-gray-600: #757575;
  --color-gray-700: #616161;
  --color-gray-800: #424242;
  --color-gray-900: #212121;
  
  /* Spacing (8px grid) */
  --space-1: 8px;
  --space-2: 16px;
  --space-3: 24px;
  --space-4: 32px;
  --space-5: 40px;
  --space-6: 48px;
  
  /* Typography */
  --font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  --font-size-sm: 14px;
  --font-size-base: 16px;
  --font-size-lg: 18px;
  --font-size-xl: 20px;
  --font-size-2xl: 24px;
  --font-size-3xl: 30px;
  
  /* Shadows */
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);
  --shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);
  --shadow-lg: 0 10px 15px rgba(0, 0, 0, 0.1);
  
  /* Border radius */
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 12px;
}
```

### Component Styles (Example)

```css
/* Button component */
.btn {
  padding: var(--space-2) var(--space-3);
  border-radius: var(--radius-md);
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s ease;
  border: none;
  font-size: var(--font-size-base);
}

.btn-primary {
  background: var(--color-primary);
  color: white;
}

.btn-primary:hover {
  background: var(--color-primary-dark);
}

.btn-outline {
  background: transparent;
  border: 2px solid var(--color-primary);
  color: var(--color-primary);
}

/* Badge component */
.badge {
  display: inline-block;
  padding: 4px 12px;
  border-radius: var(--radius-sm);
  font-size: var(--font-size-sm);
  font-weight: 600;
  text-transform: uppercase;
}

.badge-success {
  background: var(--color-success);
  color: white;
}

.badge-warning {
  background: var(--color-warning);
  color: white;
}

/* Card component */
.card {
  background: white;
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-md);
  padding: var(--space-3);
}
```

---

## Testing Examples

### Component Test

```typescript
// components/common/RatingButtons.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { RatingButtons } from './RatingButtons';

describe('RatingButtons', () => {
  it('renders correct number of buttons based on max prop', () => {
    const onChange = jest.fn();
    render(<RatingButtons value={undefined} max={5} onChange={onChange} />);
    
    const buttons = screen.getAllByRole('button');
    expect(buttons).toHaveLength(5);
  });

  it('calls onChange with correct value when button clicked', () => {
    const onChange = jest.fn();
    render(<RatingButtons value={undefined} max={5} onChange={onChange} />);
    
    const thirdButton = screen.getByRole('button', { name: /3/ });
    fireEvent.click(thirdButton);
    
    expect(onChange).toHaveBeenCalledWith(3);
  });

  it('highlights selected button', () => {
    const onChange = jest.fn();
    render(<RatingButtons value={3} max={5} onChange={onChange} />);
    
    const thirdButton = screen.getByRole('button', { name: /3/ });
    expect(thirdButton).toHaveClass('selected');
  });
});
```

---

## Performance Optimization

### Code Splitting

```typescript
// Lazy load pages
import { lazy, Suspense } from 'react';

const DashboardPage = lazy(() => import('./pages/employee/DashboardPage'));
const AssessmentPage = lazy(() => import('./pages/employee/AssessmentPage'));

// In router
{
  path: 'dashboard',
  element: (
    <Suspense fallback={<div>Loading...</div>}>
      <DashboardPage />
    </Suspense>
  )
}
```

### Memoization

```typescript
import { memo, useMemo, useCallback } from 'react';

// Memoize expensive computations
const completionPercent = useMemo(() => {
  return assessment.skillCount > 0
    ? Math.round((assessment.ratedSkillCount / assessment.skillCount) * 100)
    : 0;
}, [assessment.ratedSkillCount, assessment.skillCount]);

// Memoize callbacks
const handleUpdate = useCallback(async (skillId: number, rating: number) => {
  await updateSkillRating(skillId, rating);
}, [updateSkillRating]);

// Memoize components
export const SkillRating = memo(SkillRatingComponent);
```

---

**End of Frontend Context**

*Only reference this document when working on frontend UI, React components, or styling.*
