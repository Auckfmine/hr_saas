# Terminology Glossary

**Last Updated**: 2025-12-26
**Purpose**: Ensure consistent terminology across all documentation and codebase

---

## Product & Positioning

### Product Name
**"Work Management & HR SaaS"** (formal product name in PRD)

### Product Positioning
**"Work-Centric HRIS"** (marketing tagline and strategic positioning)

### Product Type
**"Hybrid HRIS + Work Management"** (scope decision and competitive differentiation)

---

## Core Concepts

### Organization vs Tenant

**Organization**:
- **Definition**: A customer entity (company, business, non-profit) using the platform
- **Usage**: User-facing term, business context
- **Example**: "ABC Company is an organization with 50 employees"

**Tenant**:
- **Definition**: Technical architecture concept for multi-tenancy and data isolation
- **Usage**: Engineering context, architecture discussions
- **Example**: "Each tenant has isolated data via tenant_id"

**Rule**: Use "organization" in user-facing docs and UI. Use "tenant" in technical docs and code.

---

## User Roles

### HR Admin
- **Definition**: Primary administrator with full access to org settings, employee management, and system configuration
- **Permissions**: Full CRUD on all resources within their organization
- **Also called**: Admin (acceptable shorthand)

### Manager
- **Definition**: Team lead or department head with permissions to view and approve for their direct reports
- **Permissions**: View team members, approve timesheets/leave, assign tasks

### Employee
- **Definition**: Standard user with access to their own data and self-service features
- **Permissions**: View own profile, log time, request leave, view assigned tasks
- **Also called**: Individual Contributor, End User (in persona descriptions only)

---

## Technical Terms

### Multi-Tenancy
- **Definition**: Architecture where a single application instance serves multiple customers (tenants) with complete data isolation
- **Implementation**: tenant_id field in all database tables

### Tenant Isolation
- **Definition**: Ensuring one organization's data is never visible to or accessible by another organization
- **Implementation**: All database queries must filter by tenant_id

### RBAC (Role-Based Access Control)
- **Definition**: Security model where permissions are assigned to roles, and roles are assigned to users
- **Implementation**: Admin, Manager, Employee roles with predefined permissions

### Audit Log
- **Definition**: Immutable record of who did what, when, and why for compliance and security
- **Usage**: "audit log" (preferred) or "audit trail" (acceptable)
- **Scope**: Track all sensitive actions (create, update, delete) on core resources

---

## Feature Categories

### HRIS Core
Employee profiles, organization hierarchy, document management, role-based access control

### Time & Attendance
Clock in/out, manual time entries, manager approval, attendance reports

### Leave Management
Leave types, policies, request workflow, balance tracking, team calendar

### Work Management
Projects, tasks, assignments, status tracking, workload visibility

### Reporting
Attendance reports, leave reports, task reports, CSV/Excel export

---

## Business & Metrics

### SME (Small to Medium Enterprise)
- **Definition**: Organizations with 10-500 employees
- **Segments**: Startups (10-50), Mid-Market (50-200), Regional Enterprises (200-500)

### MRR (Monthly Recurring Revenue)
Total predictable revenue per month from active subscriptions

### ARR (Annual Recurring Revenue)
MRR × 12, or total annual contract value

### Churn Rate
Percentage of customers who cancel their subscription per period (monthly or annual)

### North Star Metric
**Active Users per Organization** — measures platform adoption across entire team

---

## Scope Terms

### MVP (Minimum Viable Product)
Core features required for initial launch (Milestones 01-07)

### Future Roadmap
Features planned for post-MVP phases (Milestones 08-13)

### Non-Goals
Features we will NEVER build (see non_goals.md)

### In Scope
Features and capabilities we are committed to building

### Out of Scope
Features we are explicitly NOT building (either never or not in current phase)

---

## Compliance & Security

### GDPR (General Data Protection Regulation)
EU privacy law requiring data protection, right to deletion, data portability

### SOC 2 (Service Organization Control 2)
Security compliance standard for SaaS companies (Type I: point in time, Type II: over period)

### SSO (Single Sign-On)
Enterprise authentication method (SAML, LDAP) - future roadmap item

### JWT (JSON Web Token)
Token-based authentication mechanism used in MVP

---

## Consistency Rules

### Capitalization
- ✅ "Work-Centric HRIS" (when used as positioning/tagline)
- ✅ "HRIS" (always uppercase, stands for Human Resources Information System)
- ✅ "SaaS" (always uppercase, stands for Software as a Service)
- ✅ "RBAC" (always uppercase)
- ✅ "GDPR" (always uppercase)
- ✅ "Organization" (capitalize when referring to database entity, lowercase in general text)

### Spelling (US English)
- ✅ "organization" (not "organisation")
- ✅ "optimize" (not "optimise")
- ✅ "analyze" (not "analyse")

### Code/Database Naming
- ✅ `tenant_id` (snake_case for database fields)
- ✅ `organization_id` (snake_case for database fields)
- ✅ Use singular table names per SQLAlchemy conventions (to be confirmed in Milestone 03)

---

## Terms to AVOID

### Ambiguous Terms
- ❌ "Company" (too vague, use "organization" or "tenant" depending on context)
- ❌ "User" when referring to roles (use specific: "HR Admin", "Manager", "Employee")
- ❌ "Client" (ambiguous - customer organization or frontend client?)

### Deprecated Terms
- ❌ "Workspace" (not part of our terminology, use "organization")
- ❌ "Account" (use "organization" for entity, "user" for individual)

---

## Related Documents

- [vision.md](./vision.md) - Product vision and positioning
- [PRD.md](./PRD.md) - Product requirements
- [TECH_RULES.md](./TECH_RULES.md) - Technical stack and rules
- [product_scope.md](./product_scope.md) - Scope boundaries
- [non_goals.md](./non_goals.md) - Explicit non-goals

---

**Document Owner**: Product & Engineering Leadership
**Review Cadence**: Update as needed when new terms are introduced
**Usage**: Reference this document when writing code, docs, or user-facing content
