# Product Non-Goals

**Last Updated**: 2025-12-26
**Status**: ✅ Approved
**Purpose**: Define what we will NEVER build to maintain focus and avoid scope creep

---

## Philosophy

Saying "no" is as important as saying "yes." This document defines features and directions we will **permanently** exclude from our product scope.

**Why this matters**:
- Prevents feature bloat
- Maintains product focus
- Reduces complexity
- Clarifies positioning
- Helps with customer expectation management

---

## What We Will NOT Build

### 1. Payroll Calculation & Processing

**We will NEVER**:
- ❌ Calculate gross-to-net pay
- ❌ Handle tax withholdings (federal, state, local)
- ❌ Manage benefit deductions (health insurance, 401k, etc.)
- ❌ Generate pay stubs
- ❌ File payroll taxes
- ❌ Process direct deposits

**Rationale**:
- Payroll is extremely region-specific (50 US states, EU countries, etc.)
- Requires constant updates for tax law changes
- High compliance risk and liability
- Existing providers (Gusto, ADP, QuickBooks) do this well
- Not differentiated — would be table stakes

**What We WILL Do Instead**:
- ✅ Export attendance and leave data in payroll-ready formats (CSV, Excel)
- ✅ Integrate with payroll providers via API (future roadmap)
- ✅ Partner with payroll providers for referrals

---

### 2. Tax Compliance & Regulations

**We will NEVER**:
- ❌ Provide tax advice or compliance guidance
- ❌ Generate tax forms (W-2, 1099, T4, P60, etc.)
- ❌ Calculate country-specific tax liabilities
- ❌ Manage statutory reporting requirements

**Rationale**:
- Requires legal and accounting expertise
- Varies dramatically by jurisdiction
- High legal liability
- Better handled by specialized providers

**What We WILL Do Instead**:
- ✅ Provide audit logs for compliance audits
- ✅ Support data export for accountants
- ✅ Design GDPR-ready architecture (data privacy ≠ tax compliance)

---

### 3. Recruitment & Applicant Tracking (ATS)

**We will NEVER**:
- ❌ Build a job posting platform
- ❌ Manage candidate pipelines
- ❌ Track interview stages
- ❌ Provide resume parsing
- ❌ Build a careers page builder

**Rationale**:
- Crowded market (Greenhouse, Lever, Workable, BambooHR Hiring)
- Different buyer persona (Recruiters vs. HR Ops)
- Recruitment is episodic (hiring phases), not continuous like HR ops
- Would dilute our "Work-Centric HRIS" positioning

**What We WILL Do Instead**:
- ✅ Allow manual addition of new employees once hired
- ✅ Support employee onboarding workflows (future)
- ✅ Partner with ATS providers for referrals

---

### 4. Learning Management System (LMS)

**We will NEVER**:
- ❌ Host training courses or content
- ❌ Track certifications and learning paths
- ❌ Provide e-learning / course creation tools
- ❌ Manage compliance training tracking

**Rationale**:
- Specialized domain (instructional design, content delivery)
- Different buyer (L&D teams, not HR Ops)
- High maintenance (content libraries, SCORM compliance)
- Not aligned with our "Work-Centric HRIS" focus

**What We WILL Do Instead**:
- ✅ Allow document storage for training materials
- ✅ Integrate with LMS providers (future) if customers request it

---

### 5. Enterprise-Only Features (Initial Phase)

**We will NOT build for enterprise in MVP**:
- ❌ Advanced SSO (SAML, LDAP) — **Future: Phase 3**
- ❌ SOC 2 Type II compliance — **Future: Phase 4**
- ❌ Custom SLAs and dedicated support — **Future: Enterprise tier**
- ❌ On-premise / private cloud deployment — **Forever out of scope**
- ❌ White-label / reseller options — **Future: Evaluate in Year 2**

**Rationale**:
- Target market is SMEs (10-500 employees), not enterprises (1000+)
- Enterprise sales require long cycles, custom contracts, high support costs
- Would delay MVP and distract from core product
- Can add selectively in future phases

**What We WILL Do Instead**:
- ✅ Build multi-tenant SaaS architecture (scalable to enterprise later)
- ✅ Include basic RBAC in MVP
- ✅ Support JWT authentication (simpler than SSO)
- ✅ Plan for future enterprise tier (Milestone 13)

---

### 6. Industry-Specific Customizations

**We will NOT**:
- ❌ Build healthcare-specific features (shift scheduling, certifications)
- ❌ Build retail-specific features (POS integration, commission tracking)
- ❌ Build manufacturing-specific features (equipment tracking, safety compliance)
- ❌ Support non-standard work arrangements out of the box (gig workers, contractors as core users)

**Rationale**:
- Horizontal product (all industries) is larger addressable market
- Industry-specific features require deep domain expertise
- Would fragment product roadmap
- Risk of building features only 10% of customers use

**What We WILL Do Instead**:
- ✅ Build flexible, configurable core (custom fields, leave types, task statuses)
- ✅ Allow customers to adapt our platform to their workflows
- ✅ Evaluate verticals only after achieving horizontal PMF (Product-Market Fit)

---

### 7. Consumer / B2C Features

**We will NEVER**:
- ❌ Target individual users (freelancers, solopreneurs)
- ❌ Build a free-forever tier for individuals
- ❌ Gamification or social features
- ❌ Public profiles or networking

**Rationale**:
- We are a **B2B SaaS platform** for organizations
- Consumer pricing and support models are different
- Network effects don't apply to our use case
- Would confuse positioning and GTM strategy

**What We WILL Do Instead**:
- ✅ Offer a free trial (14 days, 10 users)
- ✅ Potentially offer a very limited free tier for tiny teams (future consideration)
- ✅ Focus 100% on B2B sales and marketing

---

### 8. Native Mobile Apps (MVP)

**We will NOT build in MVP**:
- ❌ iOS native app
- ❌ Android native app
- ❌ Mobile app features (push notifications, offline mode)

**Rationale**:
- Doubles development effort (web + 2 mobile platforms)
- Delays MVP by 6+ months
- Web-first with responsive design covers 80% of use cases
- Can build mobile apps in Phase 4 if validated

**What We WILL Do Instead**:
- ✅ Build a mobile-responsive web application (works on phones/tablets)
- ✅ Optimize critical flows for mobile (clock in/out, leave requests)
- ✅ Add to future roadmap (Milestone 13) if customers demand it

---

## How to Use This Document

### When to Reference Non-Goals

1. **Feature Request Evaluation**: "Is this on our non-goals list?"
2. **Customer Asks**: "We don't build [X], but here's how you can achieve your goal with [Y]"
3. **Roadmap Planning**: "Before adding [X], confirm it's not a non-goal"
4. **Hiring & Onboarding**: Share this doc with new team members to align on focus

### Non-Goals Can Evolve

This is not an immutable document. Non-goals can move to "Future Roadmap" if:
- Market conditions change significantly
- Customer demand is overwhelming and validated
- Strategic positioning shifts (approved by leadership)

**Process to Change a Non-Goal**:
1. Document the customer problem and market evidence
2. Assess impact on current roadmap and resources
3. Get approval from Product Owner + Engineering Lead
4. Update this document with new rationale
5. Communicate change to team and stakeholders

---

## Summary Table

| Category | Non-Goal | Forever? | Rationale |
|----------|----------|----------|-----------|
| **Payroll** | Payroll calculation, tax withholding | ✅ Forever | Too complex, region-specific, high liability |
| **Tax & Compliance** | Tax forms, statutory reporting | ✅ Forever | Requires legal expertise, varies by jurisdiction |
| **Recruitment** | ATS, job boards, candidate tracking | ✅ Forever | Crowded market, different buyer persona |
| **Learning** | LMS, course creation, certification tracking | ✅ Forever | Specialized domain, not our focus |
| **Enterprise** | SSO, SOC 2, on-premise | ⏳ Future (Phase 3-4) | Not MVP priority, can add later |
| **Vertical** | Industry-specific customizations | ✅ Forever (MVP) | Horizontal focus until PMF |
| **Consumer** | B2C, freelancer tools, social features | ✅ Forever | We are B2B SaaS only |
| **Mobile Apps** | Native iOS/Android | ⏳ Future (Phase 4) | Web-first, mobile-responsive |

---

**Document Owner**: Product Owner
**Stakeholders**: Engineering Lead, Sales, Customer Success
**Review Cadence**: Quarterly (or when major feature requests arise)
**Related Documents**: [vision.md](./vision.md), [product_scope.md](./product_scope.md), [PRD.md](./PRD.md)

---

**Last Updated**: 2025-12-26
**Next Review**: 2025-03-26 (after MVP launch)
