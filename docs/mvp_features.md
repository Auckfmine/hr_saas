# MVP Features

**Last Updated**: 2025-12-26
**Status**: ✅ Approved
**Milestone**: 01 - Requirements & MVP Definition

---

## Purpose

This document provides an exhaustive, deterministic list of ALL features required for the MVP launch. Each feature is defined with sufficient detail to be implemented without interpretation.

---

## Feature Categories

1. [Organization & Tenant Management](#1-organization--tenant-management)
2. [Authentication & Authorization](#2-authentication--authorization)
3. [Employee Management](#3-employee-management)
4. [Time & Attendance](#4-time--attendance)
5. [Leave Management](#5-leave-management)
6. [Work Management](#6-work-management)
7. [Reporting & Export](#7-reporting--export)
8. [Audit Logging](#8-audit-logging)

---

## 1. Organization & Tenant Management

### 1.1 Organization Registration

**Description**: Allow a new organization to register and create their tenant in the system.

**Actor**: Organization Administrator (during signup)

**Preconditions**:
- User has a valid email address
- Organization name is unique in the system

**Success Outcome**:
- Organization record created in database with unique tenant_id
- First user created as HR Admin role
- User receives email verification link
- User can log in after email verification

**Functional Requirements**:
- Capture: organization name, admin email, admin password, organization domain (optional)
- Generate unique tenant_id (UUID)
- Hash password using bcrypt/argon2
- Send verification email with token (valid for 24 hours)
- Create default leave types (Annual Leave, Sick Leave)
- Create default task statuses (To Do, In Progress, Done)

---

### 1.2 Organization Profile Management

**Description**: HR Admin can view and update organization details.

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin
- Organization exists

**Success Outcome**:
- Organization name, domain, and settings updated
- Changes are tenant-isolated
- Audit log entry created

**Functional Requirements**:
- Update: organization name, domain, timezone, date format
- Cannot change tenant_id
- Validate organization name uniqueness within system
- Log all changes to audit log

---

### 1.3 Organization Hierarchy

**Description**: Define departments and teams within an organization.

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin
- Organization exists

**Success Outcome**:
- Departments and teams created
- Hierarchy can be viewed and modified
- Employees can be assigned to departments/teams

**Functional Requirements**:
- Create, read, update, delete departments
- Create, read, update, delete teams (teams belong to departments)
- Assign manager to department/team
- View organization chart (tree structure)
- Prevent circular references in hierarchy
- Prevent deletion of department/team with active employees (require reassignment first)

---

## 2. Authentication & Authorization

### 2.1 User Registration (Invitation-Based)

**Description**: HR Admin invites new users to join the organization.

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin
- Email address not already in use within tenant

**Success Outcome**:
- Invitation email sent to user
- User can set password and activate account
- User assigned appropriate role

**Functional Requirements**:
- HR Admin enters: email, first name, last name, role (Manager or Employee)
- Generate invitation token (valid for 7 days)
- Send invitation email with registration link
- User sets password (min 8 chars, 1 uppercase, 1 lowercase, 1 number)
- Account activated after password set
- Invitation token consumed after use

---

### 2.2 User Login

**Description**: Users authenticate with email and password to access the system.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- User account exists and is active
- Email is verified

**Success Outcome**:
- User receives access token (JWT) and refresh token
- User is redirected to dashboard appropriate for their role
- Login attempt logged

**Functional Requirements**:
- Accept email and password
- Verify credentials against hashed password
- Return JWT access token (expires in 15 minutes)
- Return refresh token (expires in 7 days, stored in httpOnly cookie)
- Include in JWT: user_id, tenant_id, role, email
- Log successful and failed login attempts
- Lock account after 5 failed attempts within 15 minutes
- Send email notification on account lock

---

### 2.3 Token Refresh

**Description**: Users can obtain a new access token using their refresh token.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- Valid refresh token exists

**Success Outcome**:
- New access token issued
- User remains authenticated

**Functional Requirements**:
- Accept refresh token from httpOnly cookie
- Validate refresh token signature and expiration
- Issue new access token (15 min expiry)
- Optionally rotate refresh token
- Reject if refresh token is revoked

---

### 2.4 User Logout

**Description**: Users can terminate their session.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- User is authenticated

**Success Outcome**:
- Access token invalidated
- Refresh token revoked
- User redirected to login page

**Functional Requirements**:
- Revoke refresh token (add to blocklist or mark in database)
- Clear access token from client
- Clear refresh token cookie
- Log logout event

---

### 2.5 Password Reset

**Description**: Users can reset their password if forgotten.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- User account exists

**Success Outcome**:
- User receives password reset email
- User can set new password
- Old password invalidated

**Functional Requirements**:
- User enters email address
- Generate reset token (valid for 1 hour)
- Send reset email with link containing token
- User sets new password (same validation as registration)
- Invalidate all existing sessions (revoke all refresh tokens)
- Log password reset event

---

### 2.6 Role-Based Access Control (RBAC)

**Description**: Enforce permissions based on user roles.

**Actor**: System (middleware)

**Preconditions**:
- User is authenticated
- Request includes valid JWT with role

**Success Outcome**:
- Authorized requests proceed
- Unauthorized requests return 403 Forbidden

**Functional Requirements**:
- Three roles: HR Admin, Manager, Employee
- **HR Admin** permissions:
  - Full CRUD on employees, departments, teams
  - Full CRUD on leave types and policies
  - View all time entries, approve all
  - View all leave requests, approve all
  - Full CRUD on projects and tasks
  - Access all reports
  - Manage organization settings
- **Manager** permissions:
  - View employees in their department/team
  - View and approve time entries for direct reports
  - View and approve leave requests for direct reports
  - Create and assign tasks to direct reports
  - View workload for their team
  - Access reports for their team
- **Employee** permissions:
  - View own profile (read-only for most fields)
  - Create own time entries
  - Create own leave requests
  - View own leave balance
  - View tasks assigned to them
  - Update status of assigned tasks
- Tenant isolation enforced at query level (all queries filter by tenant_id)

---

## 3. Employee Management

### 3.1 Create Employee Profile

**Description**: HR Admin creates a new employee record.

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin
- Email address unique within tenant

**Success Outcome**:
- Employee record created
- User account created (if invitation sent)
- Employee can be assigned to department/team
- Leave balances initialized

**Functional Requirements**:
- Required fields: first name, last name, email, hire date, role (Manager/Employee)
- Optional fields: phone, department, team, manager, job title, employee ID
- Generate employee record with tenant_id
- Optionally send invitation to create user account
- Initialize leave balances based on organization policies
- Prevent duplicate email within tenant
- Audit log entry created

---

### 3.2 View Employee Profile

**Description**: Users can view employee profiles based on permissions.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- User is authenticated
- Employee exists within tenant

**Success Outcome**:
- Employee profile displayed
- Permissions enforced (HR Admin sees all, Manager sees direct reports, Employee sees own)

**Functional Requirements**:
- Display all profile fields
- Display department, team, manager hierarchy
- Display leave balances
- Display current tasks (if any)
- HR Admin can view any employee
- Manager can view direct reports only
- Employee can view own profile only
- Enforce tenant isolation

---

### 3.3 Update Employee Profile

**Description**: HR Admin updates employee information.

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin
- Employee exists within tenant

**Success Outcome**:
- Employee record updated
- Changes reflected immediately
- Audit log entry created

**Functional Requirements**:
- Allow update of all fields except: tenant_id, employee_id (primary key)
- Validate email uniqueness within tenant
- Allow changing manager (update hierarchy)
- Allow changing department/team
- Log all changes with old and new values
- Prevent setting employee as their own manager (circular reference)

---

### 3.4 Deactivate Employee

**Description**: HR Admin deactivates an employee account (soft delete).

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin
- Employee exists and is currently active

**Success Outcome**:
- Employee marked as inactive
- User account disabled (cannot log in)
- Employee data retained for audit purposes
- Employee excluded from active employee lists

**Functional Requirements**:
- Set is_active = false on employee record
- Disable associated user account
- Revoke all active sessions (refresh tokens)
- Prevent future time entries or leave requests
- Retain all historical data
- Audit log entry created
- Cannot delete employee (hard delete not allowed)

---

### 3.5 Document Management

**Description**: Upload and manage documents for employees (contracts, ID, certificates).

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin
- Employee exists

**Success Outcome**:
- Document uploaded and associated with employee
- Document can be downloaded by authorized users
- Document metadata stored

**Functional Requirements**:
- Upload file (PDF, DOCX, JPG, PNG, max 10MB)
- Store file in blob storage or filesystem with unique filename
- Store metadata: original filename, document type, upload date, uploaded_by
- Associate document with employee via employee_id
- Allow download by HR Admin and the employee (owner)
- Allow deletion by HR Admin only
- List all documents for an employee
- Enforce tenant isolation (cannot access documents from other tenants)
- Audit log entry for upload and delete

---

## 4. Time & Attendance

### 4.1 Clock In

**Description**: Employee records start of work shift.

**Actor**: Employee

**Preconditions**:
- User is authenticated as Employee
- No active clock-in exists for today

**Success Outcome**:
- Time entry created with clock-in timestamp
- Status set to "clocked_in"

**Functional Requirements**:
- Record clock_in_time (UTC timestamp)
- Create time_entry record with: employee_id, tenant_id, date, clock_in_time, status="clocked_in"
- Prevent multiple clock-ins on same day (must clock out first)
- Validate user is an active employee
- Display confirmation message with clock-in time

---

### 4.2 Clock Out

**Description**: Employee records end of work shift.

**Actor**: Employee

**Preconditions**:
- User is authenticated as Employee
- Active clock-in exists for today

**Success Outcome**:
- Time entry updated with clock-out timestamp
- Total hours calculated
- Status set to "pending_approval"

**Functional Requirements**:
- Record clock_out_time (UTC timestamp)
- Update time_entry record with clock_out_time
- Calculate total_hours = clock_out_time - clock_in_time (in decimal hours)
- Set status="pending_approval"
- Prevent clock-out without clock-in
- Prevent clock-out time before clock-in time
- Display confirmation with total hours worked

---

### 4.3 Manual Time Entry

**Description**: Employee creates a manual time entry for a past date (requires approval).

**Actor**: Employee

**Preconditions**:
- User is authenticated as Employee
- No time entry exists for the specified date

**Success Outcome**:
- Time entry created with manual flag
- Status set to "pending_approval"
- Manager notified for approval

**Functional Requirements**:
- Input: date, clock_in_time, clock_out_time, notes (optional)
- Create time_entry with: employee_id, tenant_id, date, clock_in_time, clock_out_time, is_manual=true, status="pending_approval"
- Calculate total_hours
- Require notes field (mandatory for manual entries)
- Prevent creating entry for future dates
- Prevent duplicate entries for same date
- Send notification to manager (future: email or in-app)

---

### 4.4 View Time Entries

**Description**: Users can view time entries based on permissions.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- User is authenticated

**Success Outcome**:
- List of time entries displayed
- Permissions enforced

**Functional Requirements**:
- **Employee**: View own time entries only (filter by employee_id)
- **Manager**: View time entries for direct reports
- **HR Admin**: View all time entries within tenant
- Display: date, clock_in_time, clock_out_time, total_hours, status, is_manual, notes
- Allow filtering by: date range, employee, status
- Sort by date descending (most recent first)
- Enforce tenant isolation

---

### 4.5 Approve Time Entry

**Description**: Manager or HR Admin approves a time entry.

**Actor**: Manager, HR Admin

**Preconditions**:
- User is authenticated as Manager or HR Admin
- Time entry exists and status is "pending_approval"
- Manager can only approve for direct reports

**Success Outcome**:
- Time entry status updated to "approved"
- Employee notified
- Audit log entry created

**Functional Requirements**:
- Update status to "approved"
- Record approved_by (user_id) and approved_at (timestamp)
- Prevent re-approval of already approved entries
- Manager can only approve direct reports' entries
- HR Admin can approve any entry within tenant
- Audit log entry created
- (Future: Send notification to employee)

---

### 4.6 Reject Time Entry

**Description**: Manager or HR Admin rejects a time entry (manual entries only).

**Actor**: Manager, HR Admin

**Preconditions**:
- User is authenticated as Manager or HR Admin
- Time entry is manual (is_manual=true) and status is "pending_approval"

**Success Outcome**:
- Time entry status updated to "rejected"
- Rejection reason recorded
- Employee notified

**Functional Requirements**:
- Update status to "rejected"
- Require rejection_reason (text field, mandatory)
- Record rejected_by (user_id) and rejected_at (timestamp)
- Can only reject manual entries (clock in/out cannot be rejected, only edited)
- Manager can only reject direct reports' entries
- HR Admin can reject any manual entry within tenant
- Audit log entry created
- (Future: Send notification to employee with reason)

---

### 4.7 Edit Time Entry

**Description**: HR Admin can edit any time entry (clock times or notes).

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin
- Time entry exists

**Success Outcome**:
- Time entry updated
- Total hours recalculated
- Audit log entry with old and new values

**Functional Requirements**:
- Allow editing: clock_in_time, clock_out_time, notes
- Recalculate total_hours after edit
- Set is_manual=true if not already
- Reset status to "pending_approval" if was "approved"
- Log old and new values in audit log
- Prevent invalid times (clock_out before clock_in)

---

## 5. Leave Management

### 5.1 Create Leave Type

**Description**: HR Admin creates a leave type (e.g., Annual Leave, Sick Leave, Parental Leave).

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin

**Success Outcome**:
- Leave type created
- Can be used in leave requests and policies

**Functional Requirements**:
- Input: name (e.g., "Annual Leave"), is_paid (boolean), requires_approval (boolean), color (hex code for calendar display)
- Create leave_type record with tenant_id
- Validate name uniqueness within tenant
- Default leave types created on organization registration: "Annual Leave" (paid, requires approval), "Sick Leave" (paid, requires approval)
- Audit log entry created

---

### 5.2 Create Leave Policy

**Description**: HR Admin creates a leave policy defining accrual rules and balances.

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin
- Leave type exists

**Success Outcome**:
- Leave policy created
- Defines how leave accrues and max balances
- Can be assigned to employees

**Functional Requirements**:
- Input: leave_type_id, accrual_rate (days per year), max_balance (days), carryover_days (days that roll over to next year)
- Create leave_policy record with tenant_id
- Example: Annual Leave = 20 days/year, max 25 days, carryover 5 days
- One policy per leave type per organization (for MVP, no employee-specific policies)
- Audit log entry created

---

### 5.3 Initialize Employee Leave Balances

**Description**: System initializes leave balances for new employees based on policies.

**Actor**: System (triggered on employee creation)

**Preconditions**:
- Employee created
- Leave policies exist for organization

**Success Outcome**:
- Leave balance records created for employee
- Balance calculated pro-rata based on hire date

**Functional Requirements**:
- For each leave policy, create leave_balance record: employee_id, leave_type_id, tenant_id, balance (days)
- Calculate initial balance pro-rata: (accrual_rate / 365) * days_remaining_in_year
- Round to 1 decimal place
- Update balances annually on anniversary of hire date (automated job, out of scope for MVP manual trigger)

---

### 5.4 View Leave Balance

**Description**: Users can view leave balances.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- User is authenticated

**Success Outcome**:
- Leave balances displayed
- Permissions enforced

**Functional Requirements**:
- **Employee**: View own leave balances only
- **Manager**: View leave balances for direct reports
- **HR Admin**: View leave balances for any employee
- Display: leave type name, current balance (days), days pending approval, days used this year
- Calculate pending balance: current_balance - sum(pending_leave_requests)
- Enforce tenant isolation

---

### 5.5 Request Leave

**Description**: Employee submits a leave request.

**Actor**: Employee

**Preconditions**:
- User is authenticated as Employee
- Leave type exists
- Sufficient leave balance available (including pending requests)

**Success Outcome**:
- Leave request created with status "pending"
- Manager notified for approval
- Balance reserved (not deducted until approved)

**Functional Requirements**:
- Input: leave_type_id, start_date, end_date, notes (optional)
- Calculate total_days (inclusive, excluding weekends for MVP simplicity)
- Validate: start_date <= end_date, start_date >= today
- Validate sufficient balance: current_balance >= total_days + sum(pending_requests for same leave type)
- Create leave_request record: employee_id, leave_type_id, tenant_id, start_date, end_date, total_days, status="pending"
- Prevent overlapping leave requests (same employee, overlapping dates)
- (Future: Send notification to manager)
- Display confirmation message

---

### 5.6 View Leave Requests

**Description**: Users can view leave requests.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- User is authenticated

**Success Outcome**:
- List of leave requests displayed
- Permissions enforced

**Functional Requirements**:
- **Employee**: View own leave requests only
- **Manager**: View leave requests for direct reports
- **HR Admin**: View all leave requests within tenant
- Display: employee name, leave type, start_date, end_date, total_days, status, created_at
- Filter by: date range, leave type, status, employee
- Sort by created_at descending (most recent first)
- Show color-coded status: pending (yellow), approved (green), rejected (red)
- Enforce tenant isolation

---

### 5.7 Approve Leave Request

**Description**: Manager or HR Admin approves a leave request.

**Actor**: Manager, HR Admin

**Preconditions**:
- User is authenticated as Manager or HR Admin
- Leave request status is "pending"
- Manager can only approve for direct reports

**Success Outcome**:
- Leave request status updated to "approved"
- Leave balance deducted
- Employee notified
- Appears on team calendar

**Functional Requirements**:
- Update leave_request status to "approved"
- Record approved_by (user_id) and approved_at (timestamp)
- Deduct total_days from employee's leave_balance for that leave type
- Prevent balance going negative (re-validate at approval time)
- Manager can only approve direct reports' requests
- HR Admin can approve any request within tenant
- Audit log entry created
- (Future: Send notification to employee)

---

### 5.8 Reject Leave Request

**Description**: Manager or HR Admin rejects a leave request.

**Actor**: Manager, HR Admin

**Preconditions**:
- User is authenticated as Manager or HR Admin
- Leave request status is "pending"

**Success Outcome**:
- Leave request status updated to "rejected"
- Rejection reason recorded
- Balance not deducted
- Employee notified

**Functional Requirements**:
- Update leave_request status to "rejected"
- Require rejection_reason (text field, mandatory)
- Record rejected_by (user_id) and rejected_at (timestamp)
- Do not deduct from leave balance
- Manager can only reject direct reports' requests
- HR Admin can reject any request within tenant
- Audit log entry created
- (Future: Send notification to employee with reason)

---

### 5.9 Cancel Leave Request

**Description**: Employee cancels their own pending or approved leave request.

**Actor**: Employee

**Preconditions**:
- User is authenticated as Employee
- Leave request belongs to user
- Leave request is "pending" or "approved"
- start_date is in the future (cannot cancel ongoing or past leave)

**Success Outcome**:
- Leave request status updated to "cancelled"
- If was approved, balance refunded
- Manager notified

**Functional Requirements**:
- Update leave_request status to "cancelled"
- Record cancelled_at (timestamp)
- If previous status was "approved", refund total_days to leave_balance
- Validate start_date > today
- Audit log entry created
- (Future: Send notification to manager)

---

### 5.10 Team Leave Calendar

**Description**: View a calendar showing who is on leave and when.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- User is authenticated

**Success Outcome**:
- Calendar view displayed showing approved leave
- Permissions enforced

**Functional Requirements**:
- Display calendar (month view or list view)
- Show all approved leave requests
- **Employee**: See all approved leave in organization (team visibility)
- **Manager**: See leave for direct reports + all organization leave (for planning)
- **HR Admin**: See all leave in organization
- Color-code by leave type
- Filter by: date range, department, team, employee
- Display employee name, leave type, dates
- Enforce tenant isolation

---

## 6. Work Management

### 6.1 Create Project

**Description**: HR Admin or Manager creates a project to group related tasks.

**Actor**: HR Admin, Manager

**Preconditions**:
- User is authenticated as HR Admin or Manager

**Success Outcome**:
- Project created
- Can contain tasks
- Visible to team members

**Functional Requirements**:
- Input: name, description (optional), start_date (optional), end_date (optional)
- Create project record with tenant_id
- Record created_by (user_id)
- Validate name uniqueness within tenant
- Manager can only create projects for their team/department (MVP: no enforcement, future enhancement)
- HR Admin can create projects for any team
- Audit log entry created

---

### 6.2 View Projects

**Description**: Users can view projects.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- User is authenticated

**Success Outcome**:
- List of projects displayed
- Permissions enforced

**Functional Requirements**:
- **Employee**: View projects that contain tasks assigned to them
- **Manager**: View all projects within their team/department
- **HR Admin**: View all projects within tenant
- Display: project name, description, start_date, end_date, task count, created_by
- Filter by: date range, created_by, status (active/completed)
- Sort by created_at descending
- Enforce tenant isolation

---

### 6.3 Update Project

**Description**: HR Admin or Manager updates project details.

**Actor**: HR Admin, Manager

**Preconditions**:
- User is authenticated as HR Admin or Manager
- Project exists

**Success Outcome**:
- Project details updated
- Audit log entry created

**Functional Requirements**:
- Allow update: name, description, start_date, end_date
- Manager can only update projects they created (MVP: no enforcement)
- HR Admin can update any project within tenant
- Audit log entry created

---

### 6.4 Delete Project

**Description**: HR Admin deletes a project.

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin
- Project exists
- Project has no tasks (must delete tasks first)

**Success Outcome**:
- Project deleted
- Audit log entry created

**Functional Requirements**:
- Soft delete: set is_active=false
- Prevent deletion if project contains active tasks
- Only HR Admin can delete projects
- Audit log entry created

---

### 6.5 Create Task

**Description**: HR Admin or Manager creates a task and assigns it to an employee.

**Actor**: HR Admin, Manager

**Preconditions**:
- User is authenticated as HR Admin or Manager
- Project exists (optional, tasks can exist without project)
- Assignee is an active employee

**Success Outcome**:
- Task created
- Assigned employee can view and update task
- Appears on employee's task list

**Functional Requirements**:
- Input: title, description (optional), project_id (optional), assignee_id, due_date (optional), priority (Low/Medium/High)
- Create task record with: tenant_id, created_by, status="To Do"
- Validate assignee exists and is active within tenant
- Manager can assign tasks to direct reports only
- HR Admin can assign tasks to any employee
- Default status: "To Do"
- Audit log entry created
- (Future: Send notification to assignee)

---

### 6.6 View Tasks

**Description**: Users can view tasks.

**Actor**: HR Admin, Manager, Employee

**Preconditions**:
- User is authenticated

**Success Outcome**:
- List of tasks displayed
- Permissions enforced

**Functional Requirements**:
- **Employee**: View tasks assigned to them (assignee_id = user.employee_id)
- **Manager**: View tasks assigned to direct reports
- **HR Admin**: View all tasks within tenant
- Display: title, description, project name, assignee name, due_date, priority, status, created_by
- Filter by: project, assignee, status, priority, due_date range
- Sort by: due_date, priority, created_at
- Highlight overdue tasks (due_date < today and status != "Done")
- Enforce tenant isolation

---

### 6.7 Update Task Status

**Description**: Assigned employee updates task status (To Do → In Progress → Done).

**Actor**: Employee (assignee), Manager, HR Admin

**Preconditions**:
- User is authenticated
- Task exists
- Employee is the assignee OR user is Manager (of assignee) OR HR Admin

**Success Outcome**:
- Task status updated
- Status change logged

**Functional Requirements**:
- Allow status change: "To Do" → "In Progress" → "Done"
- Employee can update status of tasks assigned to them
- Manager can update status of tasks assigned to direct reports
- HR Admin can update status of any task within tenant
- Record status_updated_at (timestamp)
- Audit log entry created

---

### 6.8 Update Task Details

**Description**: Manager or HR Admin updates task details (title, description, due date, assignee).

**Actor**: Manager, HR Admin

**Preconditions**:
- User is authenticated as Manager or HR Admin
- Task exists

**Success Outcome**:
- Task details updated
- Assignee notified if changed
- Audit log entry created

**Functional Requirements**:
- Allow update: title, description, due_date, priority, assignee_id
- Manager can only update tasks they created or tasks for direct reports
- HR Admin can update any task within tenant
- If assignee changed, notify new assignee (Future)
- Audit log entry created

---

### 6.9 Delete Task

**Description**: Manager or HR Admin deletes a task.

**Actor**: Manager, HR Admin

**Preconditions**:
- User is authenticated as Manager or HR Admin
- Task exists

**Success Outcome**:
- Task deleted (soft delete)
- Audit log entry created

**Functional Requirements**:
- Soft delete: set is_active=false
- Manager can only delete tasks they created
- HR Admin can delete any task within tenant
- Audit log entry created

---

### 6.10 Workload View (Manager Dashboard)

**Description**: Manager views workload and task distribution for their team.

**Actor**: Manager, HR Admin

**Preconditions**:
- User is authenticated as Manager or HR Admin

**Success Outcome**:
- Dashboard displays team workload
- Shows tasks per employee, overdue tasks, completion rates

**Functional Requirements**:
- **Manager**: View workload for direct reports only
- **HR Admin**: View workload for entire organization or filtered by department/team
- Display metrics:
  - Total tasks per employee (by status: To Do, In Progress, Done)
  - Overdue tasks count
  - Tasks due this week
  - Completion rate (Done / Total)
- Group by employee
- Filter by: date range, department, team
- Enforce tenant isolation

---

## 7. Reporting & Export

### 7.1 Attendance Report

**Description**: Generate a report of attendance (time entries) for a date range.

**Actor**: HR Admin, Manager

**Preconditions**:
- User is authenticated as HR Admin or Manager

**Success Outcome**:
- Report generated showing time entries
- Can be filtered and exported

**Functional Requirements**:
- Input: date range (start_date, end_date), employee filter (optional), status filter (optional)
- **Manager**: Report includes direct reports only
- **HR Admin**: Report includes all employees within tenant
- Display columns: employee name, date, clock_in_time, clock_out_time, total_hours, status
- Calculate totals: total hours per employee, total hours overall
- Sort by date descending, then employee name
- Enforce tenant isolation

---

### 7.2 Leave Report

**Description**: Generate a report of leave requests and balances.

**Actor**: HR Admin, Manager

**Preconditions**:
- User is authenticated as HR Admin or Manager

**Success Outcome**:
- Report generated showing leave data
- Can be filtered and exported

**Functional Requirements**:
- Input: date range (optional), employee filter (optional), leave type filter (optional), status filter (optional)
- **Manager**: Report includes direct reports only
- **HR Admin**: Report includes all employees within tenant
- Display columns: employee name, leave type, start_date, end_date, total_days, status, current balance
- Calculate totals: total days requested, total days approved
- Sort by start_date descending
- Enforce tenant isolation

---

### 7.3 Task Report

**Description**: Generate a report of tasks and completion metrics.

**Actor**: HR Admin, Manager

**Preconditions**:
- User is authenticated as HR Admin or Manager

**Success Outcome**:
- Report generated showing task data
- Can be filtered and exported

**Functional Requirements**:
- Input: date range (optional), project filter (optional), assignee filter (optional), status filter (optional)
- **Manager**: Report includes tasks for direct reports only
- **HR Admin**: Report includes all tasks within tenant
- Display columns: task title, project name, assignee name, due_date, priority, status, created_at
- Calculate metrics: total tasks, tasks by status, overdue tasks, completion rate
- Sort by created_at descending
- Enforce tenant isolation

---

### 7.4 Export to CSV/Excel

**Description**: Export any report to CSV or Excel format.

**Actor**: HR Admin, Manager

**Preconditions**:
- User is authenticated as HR Admin or Manager
- Report has been generated

**Success Outcome**:
- File downloaded with report data
- Format: CSV or Excel

**Functional Requirements**:
- Export attendance, leave, or task reports
- CSV format: UTF-8 encoding, comma-separated
- Excel format: .xlsx, single sheet
- Include column headers
- Include all filtered/displayed data
- Filename format: report_type_YYYYMMDD.csv or .xlsx
- Enforce tenant isolation (only export data user has permission to view)

---

## 8. Audit Logging

### 8.1 Log Sensitive Actions

**Description**: System automatically logs all sensitive actions for compliance and security.

**Actor**: System (automatic)

**Preconditions**:
- Any CRUD operation on sensitive entities

**Success Outcome**:
- Audit log entry created
- Log is immutable and queryable

**Functional Requirements**:
- Log the following actions:
  - Employee: create, update, deactivate
  - Time entry: create, update, approve, reject
  - Leave request: create, approve, reject, cancel
  - Task: create, update, delete
  - Project: create, update, delete
  - Leave type/policy: create, update, delete
  - User: login, logout, password reset
  - Organization: update settings
- Log fields: timestamp (UTC), user_id, tenant_id, action (enum), entity_type, entity_id, old_value (JSON), new_value (JSON), ip_address
- Logs are append-only (no updates or deletes)
- Retention: minimum 7 years (configurable)
- Enforce tenant isolation

---

### 8.2 View Audit Logs

**Description**: HR Admin can view audit logs for compliance and troubleshooting.

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin

**Success Outcome**:
- Audit logs displayed
- Can be filtered and searched

**Functional Requirements**:
- Display columns: timestamp, user (email), action, entity_type, entity_id, changes (summary)
- Filter by: date range, user, action, entity_type
- Sort by timestamp descending (most recent first)
- Display in read-only mode (no edit/delete)
- Show diff view for old_value vs new_value (JSON comparison)
- Enforce tenant isolation
- Pagination: 50 entries per page

---

### 8.3 Export Audit Logs

**Description**: HR Admin can export audit logs to CSV for external audit.

**Actor**: HR Admin

**Preconditions**:
- User is authenticated as HR Admin

**Success Outcome**:
- Audit logs exported to CSV file

**Functional Requirements**:
- Export filtered audit logs (respecting current filters)
- CSV format: UTF-8, comma-separated
- Include all columns: timestamp, user_id, user_email, tenant_id, action, entity_type, entity_id, old_value, new_value, ip_address
- Filename: audit_log_YYYYMMDD_HHMMSS.csv
- Enforce tenant isolation

---

## MVP Scope Summary

**Total Features**: 47 distinct features across 8 categories

**Categories**:
1. Organization & Tenant Management: 3 features
2. Authentication & Authorization: 6 features
3. Employee Management: 5 features
4. Time & Attendance: 7 features
5. Leave Management: 10 features
6. Work Management: 10 features
7. Reporting & Export: 4 features
8. Audit Logging: 3 features

---

## Non-MVP Features (Explicitly Excluded)

The following are NOT included in MVP and are documented in [non_goals.md](./non_goals.md):
- Payroll calculation
- Tax compliance
- Recruitment/ATS
- Learning Management
- Native mobile apps
- Advanced notifications (email/in-app are placeholders, not implemented in MVP)
- SSO/SAML
- Custom roles (only 3 fixed roles)
- Performance reviews
- Integrations (Slack, Google Workspace, etc.)

---

## Related Documents

- [PRD.md](./PRD.md) - Product requirements overview
- [product_scope.md](./product_scope.md) - Scope definition
- [user_flows.md](./user_flows.md) - Detailed user flows
- [acceptance_criteria.md](./acceptance_criteria.md) - Feature acceptance criteria
- [TECH_RULES.md](./TECH_RULES.md) - Technical constraints

---

**Document Owner**: Product Owner + Engineering Lead
**Review Cadence**: After each milestone
**Last Updated**: 2025-12-26
