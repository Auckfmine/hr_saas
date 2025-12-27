# Product Scope Definition

**Last Updated**: 2025-12-26
**Status**: ✅ Approved
**Decision**: HYBRID (HRIS + Work Management)

---

## Strategic Scope Decision

### Why Hybrid?

We are building a **Work-Centric HRIS** — a hybrid platform that combines:

1. **HRIS Core** (employee management, org hierarchy, compliance)
2. **Time & Attendance** (clock in/out, approvals, reporting)
3. **Leave Management** (requests, policies, balance tracking)
4. **Work Management** (tasks, projects, workload visibility)

**Rationale**:
- Pure HRIS solutions (BambooHR, Factorial) are commoditized
- Pure Work Management tools (Asana, Monday.com) ignore HR compliance needs
- **Hybrid positioning allows us to own the "work-centric HR" niche**

---

## In Scope — MVP (Milestone 01-07)

### HRIS Core
- ✅ **Employee Profiles** — Full employee records with custom fields
- ✅ **Document Management** — Store and retrieve employee documents
- ✅ **Organization Hierarchy** — Departments, teams, manager relationships
- ✅ **Role-Based Access Control (RBAC)** — Admin, Manager, Employee roles
- ✅ **Multi-Tenant Architecture** — Complete data isolation per organization

### Authentication & Security
- ✅ **JWT Authentication** — Access tokens + refresh tokens
- ✅ **Password Security** — bcrypt/argon2 hashing
- ✅ **Tenant Isolation** — All queries filtered by tenant_id
- ✅ **Audit Logs** — Track sensitive actions (create, update, delete)

### Time & Attendance
- ✅ **Clock In/Out** — Timestamp-based attendance tracking
- ✅ **Manual Time Entries** — Allow corrections with approval workflow
- ✅ **Manager Approval** — Review and approve timesheets
- ✅ **Attendance Reports** — Export time data for payroll

### Leave Management
- ✅ **Leave Types** — Annual leave, sick leave, unpaid leave, custom types
- ✅ **Leave Policies** — Accrual rules, carryover, max balances
- ✅ **Request Workflow** — Submit → Manager Review → Approve/Reject
- ✅ **Balance Tracking** — Real-time visibility of remaining leave
- ✅ **Team Calendar** — See who's off when

### Work Management
- ✅ **Projects** — Group related tasks
- ✅ **Tasks** — Create, assign, update status

- ✅ **Task Assignment** — Assign to employees, set due dates
- ✅ **Status Tracking** — To Do, In Progress, Done
- ✅ **Workload Visibility** — Manager view of team capacity

### Reporting & Exports
- ✅ **Attendance Reports** — Hours worked by employee, date range
- ✅ **Leave Reports** — Leave taken, balances, upcoming leave
- ✅ **Task Reports** — Completion rates, overdue tasks
- ✅ **CSV/Excel Export** — All reports exportable

---

## Future Roadmap — Post-MVP

### Phase 2 (Milestone 08-10)
- ⏳ **Billing & Subscriptions** — Stripe integration, tiered pricing
- ⏳ **Advanced Reporting** — Custom dashboards, charts, metrics
- ⏳ **Notifications** — Email/in-app alerts for approvals, deadlines
- ⏳ **Mobile-Responsive UI** — Optimized for mobile browsers

### Phase 3 (Milestone 11-13)
- ⏳ **Performance Reviews** — 360 feedback, goal tracking
- ⏳ **Integrations** — Slack, Google Workspace, Microsoft Teams
- ⏳ **API for Partners** — Public REST API with documentation
- ⏳ **SSO (SAML)** — Enterprise single sign-on
- ⏳ **Advanced RBAC** — Custom roles, granular permissions

### Phase 4 (Long-Term)
- ⏳ **Native Mobile Apps** — iOS and Android apps
- ⏳ **Analytics & Insights** — Predictive analytics, trend analysis
- ⏳ **Payroll Integration** — Connect to payroll providers (not calculation)
- ⏳ **Multi-Language Support** — Localization for global markets

---

## Explicitly Out of Scope

For items we will **NEVER** build, see [non_goals.md](./non_goals.md).

**Summary**:
- ❌ Payroll calculation (tax, withholdings, benefits)
- ❌ Tax compliance logic
- ❌ Recruitment / Applicant Tracking System (ATS)
- ❌ Learning Management System (LMS)

---

## Scope Boundaries & Constraints

### What We Are
- A **Work-Centric HRIS** for SMEs (10-500 employees)
- A **hybrid platform** combining HR and work management
- A **compliance-ready** system with audit logs and GDPR support

### What We Are NOT
- Not a full-fledged payroll system
- Not a recruitment platform
- Not a learning/training platform
- Not an enterprise-only solution (too complex)
- Not a consumer app (B2B SaaS only)

---

## Decision-Making Framework

When evaluating new feature requests, ask:

1. **Does it serve our target market?** (SMEs, 10-500 employees)
2. **Does it align with "Work-Centric HRIS"?** (HR + Work Management hybrid)
3. **Is it on the MVP or Future Roadmap?** (Check this document)
4. **Does it violate our Non-Goals?** (Check non_goals.md)
5. **Does it add complexity without proportional value?** (Simplicity principle)

If the answer to #1-3 is YES and #4-5 is NO → **Consider building it**

---

## Scope Change Process

This document defines product scope and may evolve as we learn from customers.

**How to propose a scope change**:
1. Document the customer problem / market need
2. Assess alignment with vision and positioning
3. Estimate effort vs. value
4. Get approval from Product Owner + Engineering Lead
5. Update this document with decision rationale

**Last Major Scope Change**: 2025-12-26 (Initial definition)

---

**Document Owner**: Product Owner
**Stakeholders**: Engineering Lead, Design Lead, Sales/Marketing
**Review Cadence**: After each major milestone (quarterly)
**Related Documents**: [vision.md](./vision.md), [non_goals.md](./non_goals.md), [PRD.md](./PRD.md)
