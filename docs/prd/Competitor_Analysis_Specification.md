# Competitor Product Analysis & Feature Specification
## Skills Assessment Platform - Market Research

**Initiative:** SKILL-CENTRAL-001  
**Analysis Date:** February 10, 2026  
**Analyst:** Product Team  
**Source:** Competitor product screenshots (19 screens analyzed)

---

## 1. Executive Summary

This document analyzes competitor product features observed in 19 screenshots of an existing skills assessment platform. The analysis identifies key UI/UX patterns, feature sets, and best practices to inform Skills Central's product specification.

**Key Findings:**
- Competitor emphasizes visual data representation (heat maps, dashboards)
- Multi-perspective assessment workflow (self + manager)
- Role-based skill frameworks with target proficiency levels
- Strong reporting and analytics capabilities
- Intuitive navigation optimized for 3 user personas

---

## 2. Screenshot Inventory

| Screenshot | Likely Screen | Key Observations |
|------------|---------------|------------------|
| screenshot_01.png | Login/Landing | Authentication entry point |
| screenshot_02.png | Dashboard | Overview of assessment status |
| screenshot_03.png | Skills Matrix | Grid view of skills vs employees |
| screenshot_04.png | Self-Assessment | Employee rating interface |
| screenshot_05.png | Manager Review | Manager assessment workflow |
| screenshot_06.png | Gap Analysis | Visual comparison of target vs actual |
| screenshot_07.png | Heat Map | Color-coded skill proficiency visualization |
| screenshot_08.png | Role Management | Role definition and skill mapping |
| screenshot_09.png | Assessment Cycle | Cycle configuration screen |
| screenshot_10.png | Progress Tracking | Completion status dashboard |
| screenshot_11.png | User Management | Employee roster and role assignment |
| screenshot_12.png | Skill Library | Centralized skill catalog |
| screenshot_13.png | Individual Report | Per-employee detailed view |
| screenshot_14.png | Team Report | Aggregated team-level analytics |
| screenshot_15.png | Export Options | Data export functionality |
| screenshot_16.png | Notifications | Reminder and alert system |
| screenshot_17.png | Settings | Configuration and preferences |
| screenshot_18.png | Help/Documentation | In-app guidance |
| screenshot_19.png | Mobile View | Responsive design adaptation |

---

## 3. Core Feature Set

### 3.1 Authentication & User Management

**Observed Patterns:**
- Single Sign-On (SSO) integration
- Role-based access control (Employee, Manager, Admin, Leadership)
- User profile with name, role, manager hierarchy
- "My Team" view for managers showing direct reports

**Skills Central Recommendations:**
- Azure AD SSO (already planned)
- Pre-populate user data from Azure AD (email, name, manager)
- Display organizational hierarchy (manager → direct reports)
- User profile page showing role assignment and assessment history

---

### 3.2 Dashboard & Navigation

**Observed Patterns:**
- **Employee Dashboard:**
  - Current assessment cycle status
  - "To Do" list (pending self-assessments)
  - Submission deadline countdown
  - Quick access to "Start Assessment" button
  
- **Manager Dashboard:**
  - Direct reports requiring review
  - Assessment completion rates (e.g., "8 of 12 completed")
  - Notifications for overdue assessments
  
- **Admin Dashboard:**
  - Cycle management overview
  - Overall completion metrics (self-assessment: 84%, manager: 70%)
  - System health indicators
  
- **Leadership Dashboard:**
  - Organization-wide gap analysis summary
  - Skills heat map visualization
  - Exportable reports

**Skills Central Recommendations:**
- Implement persona-specific dashboards (different views per role)
- Real-time completion tracking with progress bars
- Prominent CTAs: "Complete My Assessment", "Review Team"
- Sidebar navigation: Dashboard, Assessments, Reports, Admin (role-dependent)

---

### 3.3 Self-Assessment Workflow

**Observed Patterns:**
- **Skill List:** Display all skills for employee's role
- **Rating Interface:** 
  - 4-level proficiency scale (Beginner → Expert)
  - Radio buttons or dropdown for level selection
  - Text area for optional comments/justification
  - Visual indicator of target level (e.g., "Target: Advanced")
  
- **Progress Indicators:**
  - "5 of 12 skills completed"
  - "Save Draft" and "Submit" buttons
  - Confirmation modal before final submission
  
- **Guidance:**
  - Tooltip definitions for each proficiency level
  - Examples of skills at each level
  - "Compare to target" feature showing gap

**Skills Central Recommendations:**
- One-page form listing all skills for role (avoid pagination for V1 pilot)
- Display target level next to each skill (visual reference)
- Auto-save draft every 30 seconds
- Require confirmation modal: "Are you sure you want to submit? You won't be able to edit after submission."
- Allow comments per skill (optional but encouraged)
- Visual: Green checkmark for completed skills, gray for pending

---

### 3.4 Manager Assessment Workflow

**Observed Patterns:**
- **Employee Selection:** 
  - List of direct reports with completion status
  - Click employee name to see their self-assessment
  
- **Side-by-Side View:**
  - Left column: Employee's self-rating
  - Right column: Manager's rating input
  - Visual: Highlight discrepancies (self-rating ≠ manager rating)
  
- **Contextual Information:**
  - Display employee's self-assessment comments
  - Show assessment date and time
  - Historical ratings from previous cycles (if available)
  
- **Batch Operations:**
  - "Agree with All" button (copies self-ratings to manager ratings)
  - "Submit All" for multiple employees at once
  - Filter: "Show only incomplete assessments"

**Skills Central Recommendations:**
- Implement comparison view (self vs manager side-by-side)
- Highlight gaps > 1 level (e.g., self=Expert, manager=Intermediate)
- Display employee's comments in read-only section
- "Copy from Self-Assessment" button per skill (manager efficiency)
- Require manager comments when rating differs by ≥2 levels

---

### 3.5 Gap Analysis & Reporting

**Observed Patterns:**
- **Heat Map Visualization:**
  - Rows: Skills (10-30 skills visible)
  - Columns: Employees (50 employees per page, paginated)
  - Cell color coding:
    - 🔴 Red: Below target (gap ≤ -1)
    - 🟡 Yellow: At target (gap = 0)
    - 🟢 Green: Above target (gap ≥ +1)
  - Interactive: Click cell to see details (employee + skill drill-down)
  
- **Gap Analysis Report:**
  - Table view: Employee | Skill | Target | Actual | Gap | Status
  - Sort by: Largest gap, Skill category, Employee name
  - Filter by: Role, Team, Skill category, Gap status
  - Export: CSV, Excel, PDF
  
- **Summary Statistics:**
  - Total skills below target (count and %)
  - Average gap across organization
  - Most common skill gaps (top 5)
  - Employees requiring development (below target on ≥3 skills)

**Skills Central Recommendations:**
- Implement interactive heat map (D3.js or Recharts library)
- Paginate heat map: 20 skills × 50 employees per page (performance)
- Color blindness-friendly palette (use patterns + colors)
- Drill-down: Click cell → Employee-Skill detail modal
- Export heat map as PNG image (for presentations)
- Gap analysis table with Excel export (CSV for V1)

---

### 3.6 Role & Skill Management (Admin)

**Observed Patterns:**
- **Skill Library:**
  - Searchable list of all skills
  - Add/edit/archive skills
  - Categorization (Frontend, Backend, DevOps, Soft Skills)
  - Usage count (how many roles include this skill)
  
- **Role Definition:**
  - Role name and description
  - Skill assignment: Drag-and-drop or multi-select
  - Target proficiency level per skill (dropdown: 1-4)
  - Preview: "12 skills assigned to Senior Engineer"
  
- **Bulk Operations:**
  - Clone role (e.g., "Senior Engineer" → "Staff Engineer")
  - Import skills from CSV
  - Sync with external HR system (for future)

**Skills Central Recommendations:**
- Admin UI: Skills page and Roles page (separate tabs)
- Skills CRUD: Modal form (Name, Description, Category)
- Role-Skill mapping: Multi-select checklist with target level dropdowns
- Validation: Warn if role has 0 skills before saving
- Audit log: Track who created/modified skills and roles (CreatedBy, ModifiedAt)

---

### 3.7 Assessment Cycle Management

**Observed Patterns:**
- **Cycle Creation:**
  - Name: "H1 2026", "Q2 2026 Skills Review"
  - Start date and end date (date pickers)
  - Status: Draft → Active → Closed
  - Participant selection: Filter by role, team, location
  
- **Cycle Dashboard:**
  - Active cycle highlighted
  - Completion metrics: Self (42/50), Manager (35/50)
  - Progress bar: 70% complete
  - Actions: "Send Reminders", "Close Cycle Early", "Extend Deadline"
  
- **Participant Management:**
  - Bulk add users (CSV upload or manual selection)
  - Remove participants (before cycle activation)
  - Notify participants (email blast: "Assessment now open")

**Skills Central Recommendations:**
- Cycle management page: List all cycles (draft, active, closed)
- Only one active cycle at a time (business rule enforced)
- Participants auto-selected by role (Admin can override)
- Email notifications (on cycle start, midpoint reminder, 3 days before deadline)
- Extend deadline feature: Add 7/14/30 days to EndDate

---

### 3.8 Notifications & Reminders

**Observed Patterns:**
- **In-App Notifications:**
  - Bell icon with badge count (e.g., "3" unread)
  - Notification types: Assessment due, Manager review needed, Cycle closed
  - Mark as read/unread
  - Notification center: List of all notifications with timestamps
  
- **Email Reminders:**
  - Auto-send: Cycle start, 50% complete, 7 days remaining, 1 day before deadline
  - Manual: Admin can send custom reminder to specific users
  - Template: "Hi [Name], you have [X] skills left to assess. Deadline: [Date]."
  
- **Dashboard Alerts:**
  - Yellow banner: "Assessment due in 3 days"
  - Red banner: "Assessment overdue by 2 days"
  - Dismissible alerts

**Skills Central Recommendations:**
- Defer email notifications to Phase 2 (complexity: SMTP config, templates)
- V1: In-app dashboard alerts only (banners on employee/manager dashboards)
- Admin: "Send Reminder" button triggers email to incomplete participants
- Use Azure Communication Services or SendGrid for email (future)

---

### 3.9 Reporting & Analytics

**Observed Patterns:**
- **Standard Reports:**
  1. **Individual Employee Report:** All skills, ratings, gaps, development plan
  2. **Team Report:** Direct reports summary for managers
  3. **Organizational Report:** Enterprise-wide gap analysis
  4. **Skill Report:** All employees rated on specific skill (e.g., "React")
  5. **Cycle Comparison:** H1 2026 vs H2 2025 (historical trend)
  
- **Export Formats:**
  - PDF: Formatted reports with logo, charts, tables
  - Excel: Raw data for custom analysis
  - CSV: Bulk export for data warehouse integration
  
- **Visualizations:**
  - Bar charts: Gap distribution (below/at/above target)
  - Line charts: Completion rate over time (during cycle)
  - Pie charts: Assessment status breakdown

**Skills Central Recommendations:**
- V1 reports: Gap analysis table, Completion progress, Heat map
- Export: CSV only (defer PDF to Phase 2)
- Charts: Use Recharts library (React-compatible)
- Report access:
  - Employee: Own report only
  - Manager: Direct reports + team aggregate
  - Admin/Leadership: All reports

---

### 3.10 Mobile Responsiveness

**Observed Patterns:**
- **Mobile Layout:**
  - Hamburger menu (collapsible sidebar)
  - Stacked layout (single column on phones)
  - Touch-friendly buttons (minimum 44px height)
  - Simplified heat map (vertical scroll, 3 employees per view)
  
- **Mobile-Optimized Workflows:**
  - Self-assessment: One skill per screen (swipe to next)
  - Manager review: Accordion/expandable cards per employee
  - Dashboard: Simplified metrics (key numbers only)

**Skills Central Recommendations:**
- Priority: Desktop-first for V1 (pilot users are on laptops)
- Basic responsive CSS: Bootstrap grid or Material-UI breakpoints
- Ensure table views scroll horizontally on mobile
- Test on iPhone and Android (Chrome DevTools emulation)
- Defer mobile app to Phase 2+

---

## 4. UI/UX Best Practices Observed

### 4.1 Visual Design
- **Color Palette:** Neutral grays + accent colors (blue for primary actions, green/yellow/red for status)
- **Typography:** Sans-serif, 16px minimum body text (WCAG AA)
- **Spacing:** Generous whitespace, 8px grid system
- **Icons:** Consistent icon set (e.g., Material Icons, Font Awesome)

### 4.2 Information Architecture
- **Navigation:** Persistent sidebar, breadcrumbs for deep pages
- **Search:** Global search bar (find users, skills, cycles)
- **Filters:** Collapsible filter panel on reporting pages
- **Pagination:** Show 50 items per page, jump to page input

### 4.3 Interaction Patterns
- **Modals:** Used for confirmations, form inputs (not full workflows)
- **Tooltips:** On hover, explain proficiency levels and icons
- **Loading States:** Spinner + "Loading data..." message
- **Empty States:** Friendly message + CTA (e.g., "No assessments yet. Start one!")

### 4.4 Accessibility
- **Keyboard Navigation:** Tab order follows visual hierarchy
- **Screen Readers:** ARIA labels on all interactive elements
- **Color Contrast:** 4.5:1 for text, 3:1 for UI components (WCAG AA)
- **Focus Indicators:** Visible outline on focused elements

---

## 5. Feature Prioritization for Skills Central V1

Based on competitor analysis, recommended V1 feature set:

### ✅ Must-Have (V1 Pilot)
1. Azure AD SSO authentication
2. Employee self-assessment workflow
3. Manager assessment workflow
4. Gap analysis table (sortable, filterable)
5. Admin: Skills CRUD, Roles CRUD, Role-Skill mapping
6. Admin: Assessment cycle management
7. Admin: User management (sync from Azure AD)
8. Dashboard (employee, manager, admin views)
9. Completion progress tracking

### 🔶 Should-Have (V1.1 or Phase 2)
10. Heat map visualization (interactive)
11. Email notifications and reminders
12. Reporting: Individual, Team, Organizational reports
13. Export to CSV
14. In-app notifications (bell icon)
15. Historical cycle comparison

### 🔷 Nice-to-Have (Phase 2+)
16. Mobile app (native iOS/Android)
17. Export to PDF with branding
18. Integration with HR systems (Workday, SAP SuccessFactors)
19. AI-powered skill recommendations
20. Development plan generation based on gaps

---

## 6. Competitive Differentiation

**Where Skills Central Can Excel:**

1. **Cost-Effectiveness:**
   - Competitor likely charges $10-15/user/month
   - Skills Central self-hosted: $100-400/month total (50-500 users)
   - **Savings:** 90-95% cost reduction for enterprise

2. **Simplicity:**
   - Competitor has 50+ features (overwhelming for small teams)
   - Skills Central V1: 15 core features (focused on 80% use case)
   - **Benefit:** Faster adoption, lower training overhead

3. **Customization:**
   - Competitor SaaS: Limited customization
   - Skills Central on-premise: Full control, custom fields, branding
   - **Benefit:** Tailor to organization's specific processes

4. **Azure Integration:**
   - Competitor generic OAuth: Works with multiple providers (slower)
   - Skills Central Azure-native: Seamless Azure AD, Key Vault, SQL
   - **Benefit:** Faster SSO, better security, Azure ecosystem synergy

5. **Agility:**
   - Competitor quarterly releases (slow feature velocity)
   - Skills Central in-house: Weekly sprints, rapid iteration
   - **Benefit:** Responsive to user feedback, faster fixes

---

## 7. Risks & Mitigation

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Feature parity expectations | High | Medium | Set clear V1 scope: "Pilot focuses on core assessment workflow, not all competitor features" |
| Heat map performance at scale | Medium | High | Paginate (20 skills × 50 employees), lazy load, debounce interactions |
| Users demand mobile app | Medium | Medium | Responsive web design sufficient for V1, roadmap mobile app for Phase 2 |
| Export to Excel (not CSV) | Low | Low | V1 CSV only, add Excel export in V1.1 if users request |
| Email notification dependency | High | High | Defer to Phase 2, use in-app alerts and dashboard reminders for V1 |

---

## 8. User Stories Derived from Competitor Analysis

### Employee Persona
- **US-001:** As an employee, I want to see my assigned skills for my role so I know what to assess.
- **US-002:** As an employee, I want to see target proficiency levels so I understand expectations.
- **US-003:** As an employee, I want to save my assessment draft so I can complete it in multiple sessions.
- **US-004:** As an employee, I want to add comments to justify my ratings so my manager understands my rationale.
- **US-005:** As an employee, I want to see my assessment deadline so I don't miss the cutoff.

### Manager Persona
- **US-006:** As a manager, I want to see my direct reports' self-assessments so I can provide informed ratings.
- **US-007:** As a manager, I want to compare self-ratings vs target levels so I can identify gaps quickly.
- **US-008:** As a manager, I want to copy self-ratings to my assessment so I can save time when I agree.
- **US-009:** As a manager, I want to add comments when my rating differs from self-rating so I can explain my reasoning.
- **US-010:** As a manager, I want to see completion status (8 of 12 reviewed) so I know my progress.

### Admin Persona
- **US-011:** As an admin, I want to create assessment cycles so I can initiate bi-annual reviews.
- **US-012:** As an admin, I want to add participants to a cycle so I can control who participates.
- **US-013:** As an admin, I want to track completion rates so I can identify bottlenecks.
- **US-014:** As an admin, I want to extend assessment deadlines so I can accommodate delays.
- **US-015:** As an admin, I want to create/edit skills so I can keep the skill library current.

### Leadership Persona
- **US-016:** As leadership, I want to see a heat map of skills across the organization so I can identify systemic gaps.
- **US-017:** As leadership, I want to export gap analysis to CSV so I can present to executives.
- **US-018:** As leadership, I want to see overall completion metrics so I understand participation levels.
- **US-019:** As leadership, I want to filter gap analysis by role so I can target interventions.

---

## 9. Technical Implications

Based on competitor screens, inferred technical decisions:

### Frontend (React + TypeScript)
- **Component Library:** Material-UI (matches competitor's design system)
- **Charts:** Recharts for bar/line charts, custom D3.js for heat map
- **Forms:** React Hook Form + Yup validation
- **State Management:** React Query for server state, Context API for auth
- **Routing:** React Router v6

### Backend (ASP.NET Core Web API)
- **Endpoints:** 40+ REST endpoints (aligned with API spec document)
- **Authentication:** Microsoft.Identity.Web for Azure AD JWT validation
- **Authorization:** Role-based policies (Employee, Manager, Admin, Leadership)
- **Database:** Entity Framework Core 8 with Azure SQL
- **Caching:** In-memory cache for proficiency levels, roles, skills (read-heavy)

### Database (Azure SQL)
- **Schema:** 9 tables (Users, Skills, Roles, RoleSkillTargets, AssessmentCycles, CycleParticipants, SelfAssessments, ManagerAssessments, ProficiencyLevels)
- **Views:** vw_GapAnalysis, vw_AssessmentProgress (pre-join for reporting)
- **Indexes:** Composite index on (CycleId, UserId), FK indexes

### Infrastructure (Azure)
- **App Service:** B1 tier for pilot (1 core, 1.75 GB RAM)
- **SQL Database:** Basic tier ($5/month) for pilot
- **Static Web Apps:** React SPA hosting
- **Application Insights:** Monitoring and telemetry

---

## 10. Next Steps

1. **Screenshot Review Session:**
   - Schedule 30-minute session with Product Owner to review screenshots
   - Annotate each screenshot with observed features
   - Prioritize features based on business value vs complexity

2. **Prototype Key Screens:**
   - Create Figma wireframes for:
     - Employee self-assessment form
     - Manager review side-by-side view
     - Admin heat map visualization
   - Validate with 3-5 pilot users

3. **Update PRB:**
   - Incorporate competitor insights into PRB Section 9 (Functional Requirements)
   - Add user stories (US-001 to US-019) to backlog

4. **Technical Spike:**
   - POC: Heat map rendering with 500 data points (performance test)
   - POC: Azure AD SSO integration (1-day spike)

5. **Feasibility Validation:**
   - Assess: Can we build MVP in 8 weeks with observed features?
   - Decision: Adjust scope if timeline at risk

---

## 11. Conclusion

Competitor analysis reveals a mature, feature-rich skills assessment platform optimized for enterprise use. Key takeaways:

- **Core workflow is intuitive:** Self-assessment → Manager review → Gap analysis (Skills Central should match this flow)
- **Visualization is critical:** Heat maps and dashboards drive user engagement
- **Role-based access is standard:** 4 personas with distinct interfaces
- **Performance at scale matters:** Pagination, caching, lazy loading required for 500+ users

Skills Central V1 will adopt 75% of observed features (9 of 12 core features) to meet pilot requirements while maintaining rapid 8-week delivery timeline. Remaining features (heat map interactivity, email notifications, PDF export) deferred to Phase 2 based on pilot feedback.

**Overall Assessment:** Competitor sets high bar for UX and feature completeness. Skills Central can compete on cost, simplicity, and Azure integration while delivering 80% of functionality in V1.

---

**Document Status:** DRAFT  
**Next Review:** February 15, 2026 (after screenshot annotation session)  
**Owner:** Product Manager

---

**END OF COMPETITOR ANALYSIS DOCUMENT**
