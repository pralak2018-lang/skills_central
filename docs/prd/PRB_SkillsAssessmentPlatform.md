# Product Requirement Baseline (PRB)
## Skills Assessment Platform

---

## 1. Document Control

| Field | Value |
|-------|-------|
| **Initiative Name** | Skills Assessment Platform |
| **Initiative ID** | SKILL-CENTRAL-001 |
| **Version** | 0.1 - DRAFT |
| **Status** | Pending Approval |
| **Owner** | Technology Leadership Team |
| **Date** | February 10, 2026 |

---

## 2. Executive Summary

The Skills Assessment Platform is a new enterprise system designed to provide comprehensive visibility into employee skills and proficiency levels across the Technology function. The platform will enable bi-annual skill assessments through a structured self-review and manager validation process, producing actionable insights through individual skill profiles, team gap analysis, and role fit recommendations.

**Business Value:** Enable data-driven resource allocation, optimize training investments, identify hidden talent, and ensure employees are mapped to appropriate roles based on validated skill assessments.

**Scope:** V1 Pilot targeting 1-2 project teams (10-50 employees) with individual-level gap analysis. Full rollout to 500 employees planned for subsequent phases.

**Strategic Importance:** Addresses critical visibility gap in talent management, supporting optimal project staffing and strategic workforce planning across globally distributed technology organization.

---

## 3. Business Context

### Background

The Technology function operates as a globally distributed organization with approximately 500 technical employees. Currently, there is no systematic process for assessing employee skills at a granular level. The annual performance review process exists but operates at a high level and does not capture detailed skill proficiency data.

### Drivers

- Lack of visibility into who has what skills and at what proficiency level
- Uncertainty about whether employees are in roles that match their capabilities
- Inability to identify skill gaps at individual, team, and organizational levels
- Inefficient resource allocation based on informal knowledge and networks
- Training investment decisions lacking data foundation

### Current Challenges

Leadership cannot answer fundamental questions such as "Do we have React expertise to staff Project X?" or "Where should we invest in training?" Teams across different locations operate as silos with unknown capabilities. When specific skills are needed for projects, the search process is inefficient, sometimes discovering required skills existed internally only after the fact. This results in time wasted, delays in project staffing, and suboptimal resource allocation.

---

## 4. Objectives

### Primary Objective

Complete first bi-annual assessment cycle for pilot group, producing individual-level gap analysis (manager rating vs. role target) that identifies highest/lowest gap individuals and enables at least 2 specific training or staffing decisions by leadership.

### Secondary Objectives

1. Validate that the assessment workflow (self-rate → manager-rate → store) is operationally feasible at small scale
2. Create reusable skill framework and role mapping that can scale to 500 employees
3. Establish bi-annual assessment cadence as standard practice
4. Build foundation for enterprise-wide rollout (Phase 2) and potential SaaS offering (Phase 3)

---

## 5. Target Users

### Primary Users

**Employees in Technology Function (Pilot: 10-50 people, Future: 500 people)**
- Technical roles (engineering focus for pilot)
- Geographically distributed
- General computer skills proficiency
- Usage: Bi-annual assessment participation

### Secondary Users

**Managers**
- Review and validate team members' self-ratings
- Provide manager assessments for direct reports
- Usage: Bi-annual assessment cycle

**HR and Leadership**
- View overall skills availability across organization
- Access individual gap analysis and heat maps
- Make data-driven training and staffing decisions
- Usage: Post-assessment cycle analysis

**Central Admin Team**
- Define and manage skill frameworks from scratch
- Define and manage role definitions
- Create and manage assessment cycles
- Usage: Ongoing framework management and cycle administration

---

## 6. Problem Statement

The Technology function lacks visibility into employee skills at a granular level, resulting in inefficient resource allocation, uncertainty about role fit, and undetected skill gaps across teams. This prevents optimal project staffing and strategic workforce planning. Historical examples include searching for specific skills, being unable to locate them, and discovering later that employees with those skills were available internally.

---

## 7. Solution Overview

The Skills Assessment Platform is a web-based enterprise application that enables:

**Skill Framework Management:** Central admin team creates and manages skills, proficiency levels, roles, and role-to-skill mappings with target proficiency levels.

**Assessment Cycle Management:** Admin creates bi-annual assessment cycles, selects participants, and manages workflow from initiation through completion.

**Self-Assessment Workflow:** Employees rate themselves against role-defined skills using standardized proficiency scale.

**Manager Assessment Workflow:** Managers review employee self-ratings and provide independent manager ratings for each skill.

**Gap Analysis & Reporting:** Leadership accesses individual skill profiles, team skill gap analysis, role fit recommendations, and visual heat maps showing individuals and skills color-coded by performance against role targets.

**Security & Access Control:** Role-based access control (employees see own data, managers see direct reports, admin/leadership see all), data encryption at rest, single sign-on authentication.

---

## 8. Scope Definition

### In Scope (V1 - Pilot)

**Framework Management:**
- Admin can define skills (name, description)
- Admin can define proficiency levels on numeric scale with labels
- Admin can define roles
- Admin can map skills to roles with target proficiency levels
- Admin can assign roles to employees

**Assessment Cycle Management:**
- Admin can create assessment cycles (name, start date, end date)
- Admin can select employee participants
- System notifies employees when cycle opens
- System notifies managers when employee submissions complete

**Employee Self-Assessment:**
- View list of skills associated with assigned role
- Rate self on each skill using defined scale
- Save partial progress and return later
- Submit completed assessment (no editing after submission)
- View own self-ratings after submission

**Manager Assessment:**
- View list of direct reports with submitted self-assessments
- View employee self-ratings alongside each skill
- Rate employee on each skill using standardized scale
- Save partial progress and return later
- Submit completed assessment (no editing after submission)
- View own ratings for reports after submission

**Gap Analysis & Reporting:**
- Individual gap analysis: Show skills where (Manager Rating - Role Target) is negative
- Heat map visualization: Rows = people, columns = skills, cells color-coded by manager rating vs. target
- Export gap analysis data to CSV

**Security & Access:**
- Single Sign-On (SSO) authentication
- Role-based access control (Employee, Manager, Admin roles)
- Data encryption at rest
- HTTPS for all connections

**Technical Scope:**
- Web application (desktop browser only)
- Assessment pages load within 2 seconds
- Heat map renders within 5 seconds for up to 50 people × 50 skills
- Browser support: Latest 2 versions of Chrome, Firefox, Safari, Edge

**Pilot Parameters:**
- 1-2 project teams (target: 10-50 people)
- Single assessment cycle completion within 8 weeks
- 10-30 skills for pilot
- Geographic distribution supported

### Out of Scope (V1 - Pilot)

- Full 500-person rollout (deferred to V2)
- Reconciliation/calibration workflow (no "final agreed rating" process)
- Team-level aggregations (which teams have gaps in skill X)
- Org-level aggregations (company-wide skill gap summary)
- Skills progression tracking over time (across multiple cycles)
- Training recommendations or resource allocation automation
- Advanced analytics (predictive models, trend analysis, benchmarking)
- Mobile applications
- Integration with HRIS/LMS systems
- Anonymous or 360-degree feedback
- Real-time skill tracking or continuous assessment
- External skill validation or certification tracking
- Heat map filtering by role/team/individual (TBD: may include in V1 if technically feasible)

### Deferred Items (V2+)

**Phase 2 - Full Rollout:**
- All 500 employees in technology function
- Team-level and org-level skill gap aggregations
- Skills progression tracking across multiple assessment cycles
- Automated notifications and reminders
- Role comparison features
- Advanced heat map filtering and sorting

**Phase 3 - SaaS Preparation:**
- Multi-tenancy for external organizations
- Custom branding
- HRIS integrations (Workday, BambooHR, etc.)
- LMS integrations with training recommendations
- Advanced analytics and benchmarking
- Mobile applications (iOS/Android)

---

## 9. Business Value

### Quantitative Benefits

- **Resource Allocation Efficiency:** Reduce time spent searching for internal skills (baseline: unmeasured delays, target: eliminate discovery failures observed in past)
- **Assessment Completion:** 90% completion rate for both employee self-assessments and manager assessments within 4 weeks
- **Decision Impact:** Enable at least 2 specific data-driven training or staffing decisions within 2 weeks of cycle completion
- **Admin Efficiency:** Complete cycle administration (setup, monitoring, closing) in <4 hours
- **User Efficiency:** Employee self-assessment in <30 minutes, manager assessment in <15 minutes per direct report

### Qualitative Benefits

- Data-driven training investment decisions replacing informal approaches
- Visibility into hidden talent across global locations
- Improved role-to-employee matching
- Foundation for strategic workforce planning
- Reduced retention risk from underdeveloped talent
- Elimination of siloed team capabilities information
- Scalable framework supporting future enterprise rollout and SaaS business model

---

## 10. Success Criteria (KPIs)

### Pilot Completion (Process Validation)

**Metric 1: Assessment Completion Rate**
- Target: 90% of pilot participants complete self-assessment, 90% of managers complete manager assessment
- Timeframe: Within 4 weeks of cycle launch
- Measurement: System tracking of submission status

### Actionability (Leadership Use)

**Metric 2: Decision Impact**
- Target: At least 2 specific decisions made based on gap analysis within 2 weeks of cycle close
- Timeframe: 6 weeks post-launch
- Measurement: Follow-up interview with tech leadership

### Operational Feasibility

**Metric 3: Admin Time Per Cycle**
- Target: <4 hours total (setup, monitoring, closing cycle)
- Timeframe: First cycle
- Measurement: Time tracking by admin

**Metric 4: Average Time to Complete Assessments**
- Target: <30 minutes for employee self-assessment, <15 minutes per direct report for manager
- Timeframe: First cycle
- Measurement: System timestamps (submission time - start time)

---

## 11. Constraints

### Budget
- Status: Not yet determined
- Impact: Budget allocation required before development commitment

### Timeline
- Target: Immediate (≤3 months to pilot launch)
- Reality: 8 weeks to first cycle completion is aggressive given enterprise-wide scope
- Mitigation: Pilot-first approach reduces initial scope

### Technical Constraints
- Must support Single Sign-On (SSO) authentication
- Must provide data encryption at rest
- Must implement role-based access control
- Web-only (no mobile) for V1
- Performance requirements: 2-second page loads, 5-second heat map rendering

### Legal/Regulatory
- Data must be encrypted
- Proper access control required
- Employee data privacy considerations
- Data retention requirements to be clarified

### Resource Constraints
- Requires existing auth infrastructure or 1 week to implement standalone
- Requires UI/UX design resources (1 week estimated)
- Requires cloud hosting infrastructure (AWS/GCP/Azure)

### Organizational Constraints
- Skill framework must be defined by tech leadership before development starts (1 week)
- Pilot teams must be identified and committed
- No WCAG 2.1 AA strict requirement confirmed (best-effort for pilot)

---

## 12. Risks and Mitigation

### Risk 1: Low Completion Rate
- **Description:** Employees/managers perceive assessment as "just another HR exercise" leading to incomplete data
- **Severity:** HIGH
- **Impact:** Cannot validate hypothesis, incomplete data invalidates gap analysis
- **Mitigation:** Strong communication from tech leadership on purpose and data usage; keep assessment short (<30 min); executive sponsorship visibility

### Risk 2: Skill Framework Definition Delays
- **Description:** Analysis paralysis on skill selection and proficiency level definitions
- **Severity:** HIGH
- **Impact:** Delays pilot launch, timeline slippage
- **Mitigation:** Time-box framework definition to 1 week; start with 10-15 critical skills only; iterate in future cycles; use 4-level proficiency scale

### Risk 3: Rating Divergence Undermines Trust
- **Description:** Self-ratings and manager-ratings diverge significantly, undermining data validity
- **Severity:** MEDIUM
- **Impact:** Data perceived as invalid, resistance to future cycles
- **Mitigation:** Clear guidance on rating scale with examples; optional calibration conversation (not system-enforced); transparency model (both parties know ratings are visible)

### Risk 4: Heat Map Complexity
- **Description:** Heat map becomes overwhelming with too many skills/people, preventing insight extraction
- **Severity:** MEDIUM
- **Impact:** Leadership cannot extract actionable insights, feature fails to drive decisions
- **Mitigation:** Limit pilot to 10-15 skills maximum; provide basic sorting capability; consider filtering addition if technically feasible

### Risk 5: Technical Complexity Blows Timeline
- **Description:** Auth, RBAC, data model complexity exceeds estimates
- **Severity:** HIGH
- **Impact:** Delays pilot, potential budget overrun
- **Mitigation:** Use existing auth infrastructure if available; simplify RBAC to 3 roles only (Admin, Manager, Employee); prioritize core workflow over advanced features

### Risk 6: Aggressive Timeline vs. Enterprise Scope
- **Description:** 3-month immediate timeline conflicts with enterprise-wide platform requirements
- **Severity:** CRITICAL
- **Impact:** Unrealistic delivery expectations, project failure
- **Mitigation:** Pilot-first approach (10-50 people) before full rollout; phased delivery strategy; manage stakeholder expectations

### Risk 7: Missing Success Metrics Definition
- **Description:** No defined KPIs or business acceptance criteria at project inception
- **Severity:** HIGH (addressed in PRB)
- **Impact:** Cannot measure success or justify continued investment
- **Mitigation:** Success criteria now defined in Section 10; requires stakeholder validation

### Risk 8: Incomplete Stakeholder Input
- **Description:** Business and end-user stakeholder interviews not yet conducted
- **Severity:** MEDIUM (acknowledged limitation)
- **Impact:** Requirements based on single perspective, potential misalignment
- **Mitigation:** Pilot approach allows validation with real users; iterate based on feedback

---

## 13. Dependencies

### Critical Path Dependencies

**Dependency 1: Skill Framework Definition**
- Owner: Tech Leadership
- Required: Skills list, proficiency levels (4 or 5 levels), role definitions, role-to-skill mappings
- Timeline: Must complete by Week 1
- Blocker For: Development start, data model design

**Dependency 2: Pilot Team Identification**
- Owner: Tech Leadership
- Required: Specific 1-2 teams, participant count, manager hierarchy
- Timeline: End of current week
- Blocker For: Scope estimation, timeline validation, user roster

**Dependency 3: Authentication System**
- Owner: Engineering
- Required: Determine existing auth system integration vs. standalone implementation
- Timeline: Week 1
- Blocker For: Architecture design, development start

**Dependency 4: Hosting Infrastructure**
- Owner: IT / Engineering
- Required: Cloud hosting account (AWS/GCP/Azure) or internal provisioning
- Timeline: Week 2
- Blocker For: Deployment, testing environments

**Dependency 5: UI/UX Design Resources**
- Owner: Design Team
- Required: Assessment form designs, heat map visualization mockups
- Timeline: Week 1-2 (can run parallel to framework definition)
- Blocker For: Frontend development

### External Dependencies
- None identified (no integration with external systems in V1)

---

## 14. Assumptions

1. **Framework Definition:** Tech leadership can define skills framework (10-30 skills, proficiency levels, roles) within 1 week without extensive cross-department negotiation

2. **Pilot Team Readiness:** Pilot teams have already been identified by tech leadership and are prepared to participate

3. **Assessment Cadence:** Bi-annual frequency is sufficient (vs. quarterly or annual) for organizational needs

4. **Honest Self-Assessment:** Employees will provide honest self-ratings despite transparency (manager visibility)

5. **Manager Skill Visibility:** Managers have sufficient visibility into employee work to rate skills accurately

6. **Leadership Engagement:** Tech leadership will actively use gap analysis data to make decisions (not data for data's sake)

7. **Web-Only Acceptable:** Web application only (no mobile) is acceptable for pilot population

8. **Pilot Success Justifies Investment:** Successful pilot will justify full rollout investment and eventual SaaS development

9. **No HRIS Integration Required:** Manual data entry (CSV import) acceptable for pilot; HRIS integration not required for V1

10. **Employee Roster Availability:** Employee roster with role and manager hierarchy can be provided or manually entered

11. **Standard Business Hours Support:** No formal SLA required for pilot; standard support acceptable

12. **Scalable Architecture:** V1 architecture will support eventual scale to 500 employees without major rework

---

## 15. Open Issues

| # | Question | Owner | Deadline | Status |
|---|----------|-------|----------|--------|
| 1 | Which specific 1-2 project teams for pilot? Exact participant count? | Tech Leadership | End of Week 1 | OPEN |
| 2 | How many proficiency levels (4 or 5)? What are the exact labels? | Tech Leadership | Week 1 | OPEN |
| 3 | Which 10-30 skills for pilot? Provide specific skill names. | Tech Leadership | Week 1 | OPEN |
| 4 | Which roles for pilot (e.g., Senior Engineer, Staff Engineer, Tech Lead)? | Tech Leadership | Week 1 | OPEN |
| 5 | Does heat map need filtering in V1, or acceptable to show all pilot participants at once? | PM + Leadership | Week 2 | OPEN |
| 6 | Is WCAG 2.1 AA strict requirement or best-effort for pilot? | Tech Leadership | Week 2 | OPEN |
| 7 | Existing auth/user management system available for integration, or build standalone? | Engineering | Week 1 | OPEN |
| 8 | What is the allocated budget for pilot development? | Tech Leadership / Finance | Week 1 | OPEN |
| 9 | What is the approved development timeline? (8 weeks aggressive, 12 weeks feasible?) | Tech Leadership | Week 1 | OPEN |
| 10 | Are there existing skill taxonomies from HR or industry standards to leverage? | HR / Tech Leadership | Week 2 | OPEN |
| 11 | What are specific data retention requirements for employee skill data? | Legal / Compliance | Week 2 | OPEN |
| 12 | How will employee consent for skill data collection be handled? | HR / Legal | Week 2 | OPEN |
| 13 | What happens to employees who don't participate in bi-annual assessments? | HR / Tech Leadership | Week 3 | OPEN |
| 14 | Who owns ongoing maintenance and evolution of skill frameworks post-pilot? | Tech Leadership | Week 3 | OPEN |

---

## 16. Governance and Approval

### Approval Authorities

**Primary Approval:** Technology Leadership Team (Business Sponsor)
- Scope approval
- Budget allocation
- Go/No-Go decision

**Secondary Approval:** Product Owner
- Requirements validation
- Trade-off resolution
- PRB sign-off

**Technical Approval:** Solution Architect / Engineering Lead
- Feasibility confirmation
- Architecture approach
- Technical risk assessment

**Compliance Approval:** Legal / Security (if required)
- Data privacy compliance
- Security requirements validation

### Review Checkpoints

1. **PRB Approval Gate:** This document requires formal sign-off before proceeding (Week 1)
2. **Feasibility Validation (If Required):** Technical validation of architecture, timeline, and delivery risks
3. **Value Validation (If Required):** Business case validation with ROI analysis
4. **Design Review:** UI/UX and architecture design approval (Week 3)
5. **Pilot Go-Live:** Approval to launch first assessment cycle (Week 8)
6. **Pilot Review:** Post-cycle review to assess success and determine Phase 2 (Week 13)

### Change Control Mechanism

Any post-approval change to scope, timeline, or budget must:
1. Be formally requested with business justification
2. Be impact-assessed by Product Owner and Engineering
3. Be approved by Technology Leadership Team
4. Update PRB version number
5. Be recorded in Change Log

Uncontrolled changes are prohibited per Product MCP governance.

---

## 17. Sign-Off Section

This Product Requirement Baseline represents the agreed scope, objectives, and constraints for the Skills Assessment Platform V1 Pilot. Approval signatures indicate commitment to proceed based on this baseline.

| Role | Name | Signature | Date |
|------|------|-----------|------|
| **Business Sponsor** | [Tech Leadership Team Representative] | _________________ | ________ |
| **Product Owner** | [Product Owner Name] | _________________ | ________ |
| **Engineering Lead** | [Engineering Lead Name] | _________________ | ________ |
| **IT/Infrastructure Lead** | [IT Lead Name] | _________________ | ________ |
| **HR Representative** | [HR Lead Name] | _________________ | ________ |

---

## Appendix A: Next Steps

Upon PRB approval, the following governance decisions must be made:

1. **Feasibility Validation Required?** (Yes/No)
   - Technical uncertainty assessment
   - Delivery risk evaluation
   - Dependency complexity analysis

2. **Value Validation Required?** (Yes/No)
   - Investment size justification
   - ROI analysis
   - Strategic alignment confirmation

3. **Proceed to PRD Generation?** (If no validations required)

---

**END OF PRB**
