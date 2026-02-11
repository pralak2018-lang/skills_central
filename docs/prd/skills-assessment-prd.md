# PRD: Skills Assessment Platform (V1 - Pilot)

**Status:** Draft - Discovery Phase  
**Owner:** Tech Leadership Team  
**Last Updated:** Feb 10, 2026

---

## Problem Statement

**Who:** Tech leadership team managing a globally distributed 500-person technical organization

**What:** No systematic way to identify skill gaps across the organization. Leadership cannot answer questions like "Do we have React expertise to staff Project X?" or "Where should we invest in training?" Teams in different locations operate as silos with unknown capabilities.

**Evidence:** 
- Currently no skills assessment process exists
- Resource allocation decisions made on informal knowledge/networks
- Training investment decisions lack data foundation
- Unable to identify hidden talent across global locations

**Impact:** Sub-optimal project staffing, inefficient training spend, retention risk from underdeveloped talent

---

## Hypothesis

If we build a bi-annual skills assessment system that captures employee and manager ratings against role-defined skill targets, tech leadership will be able to identify skill gaps at the individual level, which will enable data-driven decisions on training investment and resource allocation. We'll measure success by completing the first pilot assessment cycle within 8 weeks and producing an individual gap analysis (heat map) that leadership uses to make at least 2 specific training or staffing decisions.

---

## User Segment

**V1 Pilot:**
- 1-2 project teams (size TBD - **OPEN QUESTION**)
- Technical roles (engineering, likely)
- Geographically distributed

**Future (Post-Pilot):**
- All 500 employees in technical organization
- Eventually: External organizations as SaaS customers

---

## Goals

1. **Primary:** Complete first bi-annual assessment cycle for pilot group, producing individual-level gap analysis (manager rating vs. role target) that identifies highest/lowest gap individuals
2. **Secondary:** Validate that the assessment workflow (self-rate → manager-rate → store) is operationally feasible at small scale
3. **Tertiary:** Create reusable skill framework and role mapping that can scale to 500 people

---

## Non-Goals (V1 Pilot)

1. **Full 500-person rollout** — Piloting with 1-2 teams first to validate approach (likely 10-50 people)
2. **Reconciliation/calibration workflow** — No discussion or "final agreed rating" process; both ratings are simply stored
3. **Team-level or org-level aggregations** — V1 focuses on individual gap analysis only; team/org views deferred to V2
4. **Skills progression tracking over time** — V1 is one snapshot; tracking changes across multiple cycles is V2
5. **Training recommendations or resource allocation features** — V1 produces data; decision-making workflows are manual
6. **Advanced analytics** — No predictive models, trend analysis, or benchmarking in V1
7. **Mobile apps** — Web-only for V1
8. **Integration with HRIS/LMS systems** — Manual data entry for pilot
9. **Anonymous or 360-degree feedback** — Transparency model: employee and manager both know ratings are visible to leadership

---

## Functional Requirements

### Skill Framework Management (Admin)
1. Admin can define skills with name and description
2. Admin can define proficiency levels on numeric scale with labels (e.g., 1=Beginner, 2=Intermediate, 3=Advanced, 4=Expert) — **OPEN QUESTION: How many levels?**
3. Admin can define roles (e.g., "Senior Engineer," "Tech Lead")
4. Admin can map skills to roles with target proficiency levels (e.g., "Senior Engineer should have React at level 3")
5. Admin can assign roles to employees

### Assessment Cycle Management (Admin)
6. Admin can create an assessment cycle with name, start date, end date
7. Admin can select which employees participate in a cycle
8. System notifies employees when cycle opens
9. System notifies managers when employee self-assessment is complete

### Self-Assessment (Employee)
10. Employee sees list of skills associated with their role
11. Employee rates themselves on each skill using the defined scale
12. Employee can save partial progress and return later
13. Employee can submit completed self-assessment
14. Employee cannot edit after submission
15. Employee can view their own self-ratings after submission

### Manager Assessment (Manager)
16. Manager sees list of their direct reports who have submitted self-assessments
17. Manager views employee's self-ratings alongside each skill
18. Manager rates employee on each skill using the same scale
19. Manager can save partial progress and return later
20. Manager can submit completed manager assessment
21. Manager cannot edit after submission
22. Manager can view their own ratings for each report after submission

### Gap Analysis (Leadership/Admin)
23. Admin can view individual gap analysis: for each person, show skills where (Manager Rating - Role Target) is negative (below target)
24. Admin can view heat map: rows = people, columns = skills, cells color-coded by manager rating (e.g., red = below target, yellow = at target, green = above target)
25. Admin can filter heat map by role, team, or individual — **OPEN QUESTION: Filtering in V1 or V2?**
26. Admin can export gap analysis data to CSV

### Edge Cases
27. If employee has not submitted self-assessment, manager cannot start assessment (enforced sequence)
28. If manager has not completed assessment by cycle end date, system flags as incomplete
29. Skills added to a role mid-cycle do not appear in active assessments (only apply to future cycles)

---

## Non-Functional Requirements

1. **Platform:** Web application only (desktop browser), no mobile apps in V1
2. **Performance:** Assessment pages load within 2 seconds; heat map renders within 5 seconds for up to 50 people × 50 skills
3. **Accessibility:** WCAG 2.1 AA compliance (keyboard navigation, screen reader support) — **OPEN QUESTION: Strict requirement or best-effort for V1?**
4. **Security:** 
   - Role-based access: Employees see only their own data, Managers see direct reports, Admins see all
   - Data stored encrypted at rest
   - HTTPS for all connections
5. **Browser support:** Latest 2 versions of Chrome, Firefox, Safari, Edge
6. **Availability:** No formal SLA for pilot; standard business hours support

---

## Success Metrics

### Pilot Completion (Process Validation)
1. **Assessment completion rate**
   - Baseline: N/A (new)
   - Target: 90% of pilot participants complete self-assessment, 90% of managers complete manager assessment
   - Timeframe: Within 4 weeks of cycle launch
   - Measurement: System tracking of submission status

### Actionability (Leadership Use)
2. **Decision impact**
   - Baseline: 0 data-driven staffing/training decisions
   - Target: At least 2 specific decisions made based on gap analysis within 2 weeks of cycle close
   - Timeframe: 6 weeks post-launch
   - Measurement: Follow-up interview with tech leadership

### Operational Feasibility
3. **Admin time per cycle**
   - Baseline: Unknown
   - Target: <4 hours total (setup, monitoring, closing cycle)
   - Timeframe: First cycle
   - Measurement: Time tracking by admin

4. **Average time to complete assessments**
   - Baseline: Unknown
   - Target: <30 minutes for employee self-assessment, <15 minutes per direct report for manager
   - Timeframe: First cycle
   - Measurement: System timestamps (submission time - start time)

---

## Assumptions

1. Tech leadership has already identified pilot teams — **OPEN QUESTION: Which teams?**
2. Skills framework can be defined centrally without extensive negotiation across departments (assume 10-30 skills for pilot)
3. Bi-annual cadence is sufficient (vs quarterly or annual)
4. Employees will be honest in self-assessment despite knowing manager will see it
5. Managers have enough visibility into employee work to rate skills accurately
6. Leadership will actually use the gap analysis to make decisions (not just data for data's sake)
7. Web-only (no mobile) is acceptable for pilot population
8. Pilot success will justify investment in full rollout and eventual SaaS development

---

## Risks

1. **Risk:** Low completion rate if employees/managers see this as "just another HR exercise"
   - **Impact:** Incomplete data, cannot validate hypothesis
   - **Mitigation:** Strong communication from tech leadership on purpose and how data will be used; keep assessment short (<30 min)

2. **Risk:** Skill framework definition takes too long (analysis paralysis on "what skills" and "how many levels")
   - **Impact:** Delays pilot launch
   - **Mitigation:** Time-box framework definition to 1 week; start with 10-15 critical skills only; iterate in future cycles

3. **Risk:** Self-ratings and manager-ratings diverge wildly, undermining trust
   - **Impact:** Data perceived as invalid, resistance to future cycles
   - **Mitigation:** Clear guidance on rating scale (with examples); optional: brief calibration conversation before manager submits (not enforced by system)

4. **Risk:** Heat map becomes overwhelming with too many skills/people
   - **Impact:** Leadership can't extract insights, feature doesn't drive decisions
   - **Mitigation:** Limit pilot to 10-15 skills max; provide filtering/sorting in UI

5. **Risk:** Technical complexity (auth, RBAC, data model) blows timeline
   - **Impact:** Delays pilot, budget overrun
   - **Mitigation:** Use existing auth infrastructure if available; simplify RBAC (3 roles only: Admin, Manager, Employee)

---

## Dependencies

1. **Skill framework definition** — Tech leadership must define skills, levels, and role mappings before development starts (estimated 1 week, must complete by Week 1)
2. **Pilot team identification** — Must select specific teams/people (estimated decision by end of this week)
3. **Authentication/user management** — Requires employee roster with role and manager hierarchy; if no existing system, manual CSV import acceptable for pilot
4. **Hosting infrastructure** — Cloud hosting account (AWS/GCP/Azure) or internal IT provisioning
5. **Design resources** — UI/UX design for assessment forms and heat map (estimated 1 week, can run parallel to framework definition)

---

## Scope Cuts (V1 vs V2+)

### V1 - Pilot (8 weeks to first cycle completion)
- 1-2 project teams (10-50 people estimate)
- Single assessment cycle
- Individual gap analysis + heat map only
- Web only
- Manual data entry (no integrations)
- 3 user roles (Admin, Manager, Employee)

### Deferred to V2 - Full Rollout (Post-Pilot)
- All 500 employees
- Team-level aggregations (which teams have gaps in skill X)
- Org-level aggregations (company-wide skill gap summary)
- Skills progression tracking across multiple cycles
- Automated notifications/reminders
- Role comparison (compare individuals in same role)

### Deferred to V3+ - SaaS Preparation
- Multi-tenancy (separate orgs)
- Custom branding
- HRIS integrations (Workday, BambooHR, etc.)
- LMS integrations (training recommendations)
- Advanced analytics (benchmarking, predictive models)
- Mobile apps

---

## Open Questions

| # | Question | Owner | Deadline | Blocker For |
|---|----------|-------|----------|-------------|
| 1 | Which 1-2 project teams for pilot? How many people total? | Tech Leadership | End of this week | Scope estimation, timeline |
| 2 | How many proficiency levels (1-4, 1-5, other)? What are the labels? | Tech Leadership | Week 1 | Data model, UI design |
| 3 | Which skills for pilot (list of 10-30 skills)? | Tech Leadership | Week 1 | Framework definition, dev start |
| 4 | Which roles for pilot (e.g., Senior Engineer, Staff Engineer, Tech Lead)? | Tech Leadership | Week 1 | Framework definition |
| 5 | Does heat map need filtering in V1, or acceptable to show all pilot participants at once? | PM + Leadership | Week 2 | UI complexity, timeline |
| 6 | Is WCAG 2.1 AA strict requirement or best-effort for pilot? | Tech Leadership | Week 2 | Dev effort, timeline |
| 7 | Existing auth/user management system we can integrate, or build standalone? | Engineering | Week 1 | Architecture decision |
| 8 | Budget and timeline constraints for pilot development? | Tech Leadership | This week | Feasibility, staffing |

---

## Next Steps (Post-PRD Review)

1. **Finalize open questions** (Weeks 1-2)
2. **Define skill framework** — Tech leadership workshop (Week 1)
3. **Technical design** — Architecture, data model, auth approach (Week 2)
4. **UI/UX design** — Assessment forms, heat map mockups (Weeks 2-3)
5. **Development** — 4-5 weeks estimated (Weeks 3-7)
6. **Testing & pilot launch** — Week 8
7. **First assessment cycle** — 4 weeks (Weeks 8-12)
8. **Gap analysis & review** — Week 13

---

## Appendix: Rating Scale (Example - TBD)

**Option A: 4-Level Scale**
1. **Beginner** — Learning the skill, requires significant guidance
2. **Intermediate** — Can work independently with occasional guidance
3. **Advanced** — Proficient, can mentor others
4. **Expert** — Deep expertise, thought leader, defines best practices

**Option B: 5-Level Scale**
0. **No Experience** — No exposure to this skill
1. **Beginner** — Basic knowledge, requires close supervision
2. **Intermediate** — Can work independently on routine tasks
3. **Advanced** — Proficient across most scenarios, can mentor
4. **Expert** — Recognized authority, drives strategy and standards

**Decision required:** Which scale? (Question #2 above)

---

**END OF PRD**
