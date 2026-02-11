# MVP Scope Revision Summary

## What Changed

### Original Scope (Full Product)
- 12 features
- 15 database tables
- 8+ weeks development
- ~$200-250/month infrastructure
- GraphQL + REST + SignalR
- Azure OpenAI integration
- Complex gamification & social features

### MVP Scope (Revised)
- **8 core features** (33% reduction)
- **8 database tables** (47% reduction)
- **6 weeks development** (25% faster)
- **~$185/month infrastructure** (15% cheaper)
- **REST only** (simplified API)
- **No AI integration** (Phase 2)
- **Core workflows only** (highest ROI features)

---

## MVP Features (In Scope)

### ✅ Included (8 Features)
1. **Self-Assessment & Skill Management** - Rate skills, track gaps
2. **Manager Review & Feedback** - Review assessments, provide ratings
3. **Dashboard & Analytics** - Employee/Manager/HR dashboards
4. **Mobile Experience** - Touch-optimized, responsive design
5. **Notifications System** - Alert users to key events (3 types)
6. **Role-Based Access & Security** - Employee/Manager/HR/Admin
7. **Organization Visibility** - Skills catalog, gap reporting
8. **Real-Time Collaboration** - Live presence, comments (SignalR)

### ❌ Excluded (4 Features - Phase 2+)
- AI-Powered Learning Paths (Feature #3 in original)
- Learning Hub & Course Tracking (Feature #4 in original)
- Social & Peer Recognition (Feature #5 in original)
- Gamification & Achievements (Feature #6 in original)

---

## Database Schema Comparison

### Full Schema (15 tables)
```
Users, Skills, Assessments, AssessmentSkills, 
ManagerReviews, LearningPaths, Courses, UserCourses,
Endorsements, Achievements, UserAchievements,
MentoringConnections, ActivityFeed, Notifications, AuditLogs
```

### MVP Schema (8 tables)
```
Users, Skills, Assessments, AssessmentSkills,
ManagerReviews, Notifications, AuditLogs, ActivityFeed
```

**Removed from MVP:**
- LearningPaths, Courses, UserCourses (learning features → Phase 2)
- Endorsements, Achievements, UserAchievements, MentoringConnections (social features → Phase 2)

---

## Technology Stack Simplification

| Component | Full | MVP | Benefit |
|-----------|------|-----|---------|
| **API** | REST + GraphQL | REST only | Simpler, faster development |
| **AI Services** | Azure OpenAI | None | Lower cost, Phase 2 |
| **Real-time** | SignalR (4 hubs) | SignalR (2 hubs) | Fewer moving parts |
| **Database Tables** | 15 | 8 | Less schema complexity |
| **Features** | 12 | 8 | Focus on core value |
| **Timeline** | 8 weeks | 6 weeks | Faster to market |
| **Cost** | $200-250/mo | $185/mo | 15% cheaper |

---

## API Endpoint Comparison

### Full API (~28 endpoints)
- Authentication (2)
- Assessments (7)
- Manager Reviews (6)
- Learning Paths (4)
- Social (4)
- Gamification (3)
- Other (2)

### MVP API (~16 endpoints)
- Authentication (2) - same
- Assessments (5) - simplified
- Manager Reviews (4) - core only
- Dashboards (3) - new
- Notifications (3) - simplified
- Skills (2) - same
- **Total: 19 endpoints** (vs 28)

---

## Timeline Comparison

### Full Product (8 weeks)
```
Week 1-2: Foundation
Week 3-4: Core Features
Week 5: Manager Review
Week 6: Learning Hub
Week 7: Social & Gamification
Week 7-8: Real-Time Features
Week 8: Polish & Testing
Week 8: Launch
```

### MVP (6 weeks)
```
Week 1-2: Foundation (same)
Week 3: Core Features (compressed)
Week 4: Manager Review (same)
Week 5: Polish & Real-Time (compressed)
Week 6: Testing & Launch (new focus)
```

**2 weeks saved by:**
- Removing learning path generation (Week 6)
- Removing social & gamification (Week 7)
- Consolidating real-time & polish (Weeks 5-6)

---

## Success Metrics (MVP)

### Primary KPIs (same rigor as full product)
1. Assessment Completion Rate: **>90%**
2. Manager Review Turnaround: **<3 business days**
3. System Uptime: **99%**
4. User Satisfaction: **>4.0/5**
5. API Performance: **p95 <500ms**

### Go/No-Go Decision
**GO to Phase 2 if:**
- ≥4 of 5 KPIs met
- User satisfaction ≥4.0/5
- 0 critical bugs
- Product Owner approval

---

## Phase 2 Roadmap

If MVP succeeds, Phase 2 will add:

**Phase 2A (Weeks 7-8):** Social & Engagement
- Endorsement system
- Activity feed
- Badges & leaderboard

**Phase 2B (Weeks 9-10):** AI & Learning
- Azure OpenAI integration
- Learning path generation
- Course recommendations

**Phase 2C (Weeks 11+):** Advanced
- GraphQL API
- Mentoring marketplace
- Advanced analytics

---

## Why This Scope Works

### Benefits of MVP Approach
1. **Faster feedback:** Learn from real users in 6 weeks vs 8
2. **Lower risk:** Smaller scope = fewer unknowns
3. **Higher quality:** Focus effort on core features
4. **Lower cost:** No AI service bills until Phase 2
5. **Clearer roadmap:** Know exactly what's Phase 2
6. **Team momentum:** Ship working product sooner
7. **Easier UAT:** Simpler product = easier for users to test

### Core Value Preserved
- ✅ Employees can assess skills
- ✅ Managers can review & align
- ✅ Organization sees skill gaps
- ✅ Real-time collaboration (managers see assessments live)
- ✅ Mobile access
- ✅ Security & compliance

### What We Defer (Not Forgotten)
- ⏸️ AI learning paths (high cost, can wait)
- ⏸️ Gamification (engagement driver, can validate need first)
- ⏸️ Social features (nice-to-have, can add post-validation)
- ⏸️ GraphQL (REST is sufficient for MVP)

---

## Files Created

1. **mvp-scope.md** - This comprehensive MVP scope document (sections 1-15)
2. **agents.md** - Original full product scope (for reference/Phase 2 planning)

---

## Next Steps

1. **Share with stakeholders** for feedback
2. **Update PRD** (Product Requirements Brief) to reference MVP scope
3. **Update wireframes** to show only 5 screens (not 9)
4. **Update database schema** to 8 tables
5. **Update API spec** to 19 endpoints (REST only)
6. **Kickoff Week 1** with foundation tasks
7. **Weekly check-ins** to track against timeline

---

## Questions to Validate

Before starting Week 1, confirm:

- [ ] Product Owner agrees with 6-week timeline?
- [ ] Manager review workflow is essential (not Phase 2)?
- [ ] Real-time collaboration worth the SignalR complexity?
- [ ] OK to defer AI learning paths to Phase 2?
- [ ] OK to defer gamification to Phase 2?
- [ ] Pilot users understand MVP scope?
- [ ] Success metrics are realistic?

---

**Created:** February 11, 2026  
**MVP Scope Version:** 1.0  
**Ready for:** Stakeholder review & development kickoff
