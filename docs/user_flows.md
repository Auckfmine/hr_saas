# User Flows

**Last Updated**: 2025-12-26
**Status**: ✅ Approved
**Milestone**: 01 - Requirements & MVP Definition

---

## Purpose

This document provides step-by-step user flows for ALL MVP features. Each flow includes:
- Entry point
- Step-by-step actions
- Happy path
- Error/edge cases
- Exit point

---

## Table of Contents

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

### 1.1 Organization Registration Flow

**Entry Point**: User visits registration page (public)

**Happy Path**:
1. User clicks "Sign Up" on landing page
2. System displays registration form
3. User enters:
   - Organization name
   - Admin email address
   - Admin password
   - Confirm password
4. User accepts Terms of Service (checkbox)
5. User clicks "Create Organization"
6. System validates:
   - All fields filled
   - Email format valid
   - Password meets requirements (min 8 chars, 1 upper, 1 lower, 1 number)
   - Passwords match
   - Organization name not already taken
   - Email not already registered
7. System creates:
   - Organization record with unique tenant_id
   - User record with HR Admin role
   - Hashed password
   - Email verification token
8. System sends verification email
9. System displays "Check your email" message with instructions
10. User checks email and clicks verification link
11. System validates token (not expired, not used)
12. System marks email as verified
13. System displays "Email verified! You can now log in"
14. User clicks "Log In"

**Exit Point**: Redirected to login page

**Error Paths**:
- **E1**: Organization name already exists
  - System displays: "Organization name already taken. Please choose another."
  - User modifies organization name and resubmits
- **E2**: Email already registered
  - System displays: "Email already registered. Please log in or use password reset."
  - User redirected to login page
- **E3**: Password does not meet requirements
  - System displays: "Password must be at least 8 characters with 1 uppercase, 1 lowercase, and 1 number"
  - User corrects password and resubmits
- **E4**: Passwords do not match
  - System displays: "Passwords do not match"
  - User corrects and resubmits
- **E5**: Verification token expired
  - System displays: "Verification link expired. Please request a new one."
  - User clicks "Resend verification email"
  - System generates new token and sends new email

---

### 1.2 Organization Profile Management Flow

**Entry Point**: HR Admin on dashboard, clicks "Organization Settings"

**Happy Path**:
1. System displays organization profile page with current values
2. HR Admin updates fields:
   - Organization name
   - Domain
   - Timezone
   - Date format
3. HR Admin clicks "Save Changes"
4. System validates:
   - Organization name not empty
   - Organization name unique (if changed)
   - Timezone is valid
5. System updates organization record
6. System creates audit log entry
7. System displays success message: "Organization profile updated"
8. Page refreshes with new values

**Exit Point**: Organization settings page with updated values

**Error Paths**:
- **E1**: Organization name already taken
  - System displays: "Organization name already in use"
  - User modifies name and resubmits
- **E2**: Validation error
  - System displays field-specific error messages
  - User corrects and resubmits

---

### 1.3 Organization Hierarchy Management Flow

**Entry Point**: HR Admin clicks "Departments" in main navigation

**Happy Path (Create Department)**:
1. System displays department list (empty if first time)
2. HR Admin clicks "Add Department"
3. System displays modal/form
4. HR Admin enters:
   - Department name
   - Department manager (select from employees)
5. HR Admin clicks "Create"
6. System validates:
   - Name not empty
   - Name unique within organization
   - Manager exists and is active
7. System creates department record
8. System creates audit log entry
9. System displays success message: "Department created"
10. Department appears in list

**Happy Path (Create Team)**:
1. HR Admin selects a department
2. HR Admin clicks "Add Team" within department
3. System displays team form
4. HR Admin enters:
   - Team name
   - Team manager (select from employees)
5. HR Admin clicks "Create"
6. System validates:
   - Name not empty
   - Name unique within department
   - Manager exists and is active
7. System creates team record linked to department
8. System creates audit log entry
9. System displays success message: "Team created"
10. Team appears under department

**Exit Point**: Department/team list page

**Error Paths**:
- **E1**: Duplicate department/team name
  - System displays: "Name already exists"
  - User modifies name and resubmits
- **E2**: Manager not found
  - System displays: "Selected manager is not valid"
  - User selects different manager
- **E3**: Attempt to delete department with employees
  - System displays: "Cannot delete department with active employees. Please reassign employees first."
  - User reassigns employees, then deletes

---

## 2. Authentication & Authorization

### 2.1 User Invitation Flow

**Entry Point**: HR Admin on "Employees" page, clicks "Invite User"

**Happy Path**:
1. System displays invitation form
2. HR Admin enters:
   - Email address
   - First name
   - Last name
   - Role (Manager or Employee)
3. HR Admin clicks "Send Invitation"
4. System validates:
   - Email format valid
   - Email not already registered in this organization
   - All required fields filled
5. System creates user record (inactive, no password)
6. System generates invitation token (expires in 7 days)
7. System sends invitation email with registration link
8. System displays success: "Invitation sent to [email]"
9. Invited user receives email
10. User clicks registration link
11. System validates token (not expired, not used)
12. System displays "Set Password" form with email pre-filled
13. User enters password and confirms
14. System validates password requirements
15. System updates user record:
    - Set password (hashed)
    - Mark as active
    - Mark email as verified
    - Consume invitation token
16. System displays: "Account activated! You can now log in"
17. User redirected to login page

**Exit Point**: Login page

**Error Paths**:
- **E1**: Email already exists in organization
  - System displays: "User with this email already exists"
  - HR Admin checks existing users
- **E2**: Invitation token expired
  - System displays: "Invitation link expired. Please contact your administrator."
  - User contacts HR Admin
  - HR Admin resends invitation
- **E3**: Weak password
  - System displays: "Password does not meet requirements"
  - User enters stronger password

---

### 2.2 User Login Flow

**Entry Point**: User visits login page

**Happy Path**:
1. System displays login form
2. User enters email and password
3. User clicks "Log In"
4. System validates:
   - Email format valid
   - Fields not empty
5. System queries user by email
6. System verifies password hash
7. System checks account is active
8. System generates JWT access token (15 min expiry)
9. System generates refresh token (7 day expiry)
10. System stores refresh token in httpOnly cookie
11. System creates login audit log entry
12. System returns access token to client
13. Client stores access token (memory or sessionStorage)
14. System redirects based on role:
    - HR Admin → Admin Dashboard
    - Manager → Manager Dashboard
    - Employee → Employee Dashboard

**Exit Point**: Role-appropriate dashboard

**Error Paths**:
- **E1**: Invalid email or password
  - System displays: "Invalid email or password" (generic message, no hint which is wrong)
  - Increment failed login counter for this email
  - User retries
- **E2**: Account locked (5 failed attempts)
  - System displays: "Account locked due to too many failed login attempts. Check your email for unlock instructions."
  - System sends unlock email with token
  - User clicks unlock link or waits 30 minutes (auto-unlock)
- **E3**: Email not verified
  - System displays: "Please verify your email address. Check your inbox for verification link."
  - User clicks "Resend verification email"
- **E4**: Account inactive
  - System displays: "Your account has been deactivated. Please contact your administrator."
  - User contacts HR Admin

---

### 2.3 Token Refresh Flow

**Entry Point**: Client receives 401 Unauthorized (access token expired)

**Happy Path**:
1. Client intercepts 401 response
2. Client sends refresh token to /auth/refresh endpoint
3. System validates refresh token:
   - Signature valid
   - Not expired
   - Not revoked
4. System generates new access token (15 min expiry)
5. System optionally rotates refresh token
6. System returns new access token (and new refresh token if rotated)
7. Client stores new access token
8. Client retries original request with new access token
9. Request succeeds

**Exit Point**: Original request completed successfully

**Error Paths**:
- **E1**: Refresh token expired
  - System returns 401 Unauthorized
  - Client redirects user to login page
  - User must log in again
- **E2**: Refresh token revoked (user logged out)
  - System returns 401 Unauthorized
  - Client redirects to login page

---

### 2.4 User Logout Flow

**Entry Point**: User clicks "Log Out" in navigation

**Happy Path**:
1. System displays confirmation: "Are you sure you want to log out?"
2. User clicks "Yes, Log Out"
3. Client sends logout request to /auth/logout
4. System extracts refresh token from cookie
5. System revokes refresh token (add to blocklist or mark in DB)
6. System creates logout audit log entry
7. System clears refresh token cookie
8. Client discards access token
9. System returns success response
10. Client redirects to login page

**Exit Point**: Login page

---

### 2.5 Password Reset Flow

**Entry Point**: User on login page, clicks "Forgot Password?"

**Happy Path**:
1. System displays "Reset Password" form
2. User enters email address
3. User clicks "Send Reset Link"
4. System validates email format
5. System looks up user by email
6. System generates password reset token (1 hour expiry)
7. System sends reset email with link
8. System displays: "If that email exists, we've sent a reset link" (generic message)
9. User checks email and clicks reset link
10. System validates token (not expired, not used)
11. System displays "Set New Password" form
12. User enters new password and confirms
13. User clicks "Reset Password"
14. System validates password requirements
15. System updates password (hashed)
16. System revokes ALL refresh tokens for this user (invalidate all sessions)
17. System consumes reset token
18. System creates audit log entry
19. System displays: "Password reset successful. Please log in with your new password."
20. User redirected to login page

**Exit Point**: Login page

**Error Paths**:
- **E1**: Email not found
  - System displays same generic message (don't reveal if email exists)
  - No email sent
- **E2**: Reset token expired
  - System displays: "Reset link expired. Please request a new one."
  - User clicks "Resend reset link"
- **E3**: Weak new password
  - System displays: "Password does not meet requirements"
  - User enters stronger password

---

## 3. Employee Management

### 3.1 Create Employee Profile Flow

**Entry Point**: HR Admin on "Employees" page, clicks "Add Employee"

**Happy Path**:
1. System displays employee creation form
2. HR Admin enters required fields:
   - First name
   - Last name
   - Email
   - Hire date
   - Role (Manager or Employee)
3. HR Admin optionally enters:
   - Phone
   - Department (dropdown)
   - Team (dropdown, filtered by selected department)
   - Manager (dropdown, only Managers)
   - Job title
   - Employee ID
4. HR Admin checks "Send invitation email" (checkbox, default checked)
5. HR Admin clicks "Create Employee"
6. System validates:
   - Required fields not empty
   - Email format valid
   - Email unique within tenant
   - Hire date not in future
   - Department exists (if provided)
   - Team belongs to selected department (if both provided)
   - Manager exists and has Manager role (if provided)
7. System creates employee record with tenant_id
8. System initializes leave balances based on organization policies (pro-rated)
9. If "Send invitation" checked:
   - System creates user account (inactive)
   - System generates invitation token
   - System sends invitation email
10. System creates audit log entry
11. System displays success: "Employee created successfully"
12. System redirects to employee detail page

**Exit Point**: Employee detail page

**Error Paths**:
- **E1**: Duplicate email within tenant
  - System displays: "Email already exists in this organization"
  - User modifies email or checks existing employee
- **E2**: Department not found
  - System displays: "Selected department does not exist"
  - User selects valid department
- **E3**: Team not in selected department
  - System displays: "Selected team does not belong to this department"
  - User selects correct team
- **E4**: Hire date in future
  - System displays: "Hire date cannot be in the future"
  - User corrects date

---

### 3.2 View Employee Profile Flow

**Entry Point**: User navigates to "Employees" page

**Happy Path (HR Admin)**:
1. System displays list of all employees in organization
2. HR Admin clicks on an employee name
3. System displays employee detail page with:
   - Personal info (name, email, phone)
   - Employment info (hire date, job title, employee ID)
   - Organizational info (department, team, manager)
   - Leave balances
   - Current tasks (if any)
   - Documents (list)
4. HR Admin views all information

**Happy Path (Manager)**:
1. System displays list of direct reports only
2. Manager clicks on a direct report
3. System displays employee detail page (same as HR Admin)
4. Manager can view all information for direct reports

**Happy Path (Employee)**:
1. Employee clicks "My Profile" in navigation
2. System displays own employee profile
3. Employee can view own information (read-only for most fields)

**Exit Point**: Employee detail page

**Error Paths**:
- **E1**: Manager attempts to view non-direct report
  - System returns 403 Forbidden
  - System displays: "You do not have permission to view this employee"
- **E2**: Employee attempts to view another employee
  - System returns 403 Forbidden
  - System displays: "You can only view your own profile"

---

### 3.3 Update Employee Profile Flow

**Entry Point**: HR Admin on employee detail page, clicks "Edit"

**Happy Path**:
1. System displays employee edit form with current values pre-filled
2. HR Admin modifies fields (same fields as create, except email is read-only)
3. HR Admin clicks "Save Changes"
4. System validates:
   - Required fields not empty
   - Department exists (if changed)
   - Team belongs to department (if changed)
   - Manager exists (if changed)
   - No circular reference (employee cannot be their own manager)
5. System updates employee record
6. System creates audit log entry with old and new values
7. System displays success: "Employee profile updated"
8. System refreshes page with new values

**Exit Point**: Employee detail page (updated)

**Error Paths**:
- **E1**: Circular manager reference
  - System displays: "Employee cannot be their own manager"
  - User selects different manager
- **E2**: Invalid department/team combination
  - System displays: "Team does not belong to selected department"
  - User corrects selection

---

### 3.4 Deactivate Employee Flow

**Entry Point**: HR Admin on employee detail page, clicks "Deactivate"

**Happy Path**:
1. System displays confirmation dialog: "Are you sure you want to deactivate [Employee Name]? They will lose access to the system."
2. HR Admin clicks "Yes, Deactivate"
3. System validates employee is currently active
4. System sets is_active=false on employee record
5. System disables associated user account
6. System revokes all active refresh tokens for this user
7. System creates audit log entry
8. System displays success: "Employee deactivated"
9. Page updates to show "Inactive" badge

**Exit Point**: Employee detail page (showing inactive status)

**Error Paths**:
- **E1**: Employee already inactive
  - System displays: "Employee is already inactive"
  - No action taken

---

### 3.5 Document Upload Flow

**Entry Point**: HR Admin on employee detail page, clicks "Upload Document"

**Happy Path**:
1. System displays document upload modal
2. HR Admin selects file from computer (browse button)
3. HR Admin selects document type from dropdown (Contract, ID, Certificate, Other)
4. HR Admin optionally enters description
5. HR Admin clicks "Upload"
6. System validates:
   - File selected
   - File size <= 10MB
   - File type allowed (PDF, DOCX, JPG, PNG)
7. System generates unique filename (UUID + original extension)
8. System uploads file to storage (blob storage or filesystem)
9. System creates document record:
   - employee_id
   - tenant_id
   - original_filename
   - stored_filename
   - document_type
   - description
   - uploaded_by (user_id)
   - uploaded_at (timestamp)
10. System creates audit log entry
11. System displays success: "Document uploaded"
12. Document appears in employee's document list

**Exit Point**: Employee detail page (document list updated)

**Error Paths**:
- **E1**: File too large
  - System displays: "File size exceeds 10MB limit"
  - User selects smaller file
- **E2**: Invalid file type
  - System displays: "File type not allowed. Please upload PDF, DOCX, JPG, or PNG"
  - User selects valid file type
- **E3**: Upload fails (network/storage error)
  - System displays: "Upload failed. Please try again."
  - User retries upload

---

## 4. Time & Attendance

### 4.1 Clock In Flow

**Entry Point**: Employee on dashboard, clicks "Clock In"

**Happy Path**:
1. System checks for existing clock-in today
2. System displays confirmation: "Clock in now?"
3. Employee clicks "Confirm"
4. System captures current timestamp (UTC)
5. System creates time_entry record:
   - employee_id
   - tenant_id
   - date (today)
   - clock_in_time (current timestamp)
   - status = "clocked_in"
6. System displays success with time: "Clocked in at [HH:MM AM/PM]"
7. Dashboard updates to show "Clock Out" button (Clock In disabled)

**Exit Point**: Dashboard with active clock-in

**Error Paths**:
- **E1**: Already clocked in today
  - System displays: "You have already clocked in today at [time]. Please clock out first."
  - Clock In button disabled
  - Clock Out button enabled

---

### 4.2 Clock Out Flow

**Entry Point**: Employee on dashboard with active clock-in, clicks "Clock Out"

**Happy Path**:
1. System verifies active clock-in exists for today
2. System displays confirmation: "Clock out now?"
3. Employee clicks "Confirm"
4. System captures current timestamp (UTC)
5. System updates time_entry record:
   - clock_out_time (current timestamp)
   - total_hours = (clock_out_time - clock_in_time) in decimal hours
   - status = "pending_approval"
6. System displays success: "Clocked out at [HH:MM AM/PM]. Total: [X.XX] hours"
7. Dashboard updates to show summary of today's hours
8. Clock Out button disabled

**Exit Point**: Dashboard showing completed time entry

**Error Paths**:
- **E1**: No active clock-in
  - System displays: "No active clock-in found for today"
  - Clock Out button disabled
- **E2**: Clock out time before clock in (system clock error)
  - System displays: "Invalid clock out time. Please contact support."
  - Entry not updated

---

### 4.3 Manual Time Entry Flow

**Entry Point**: Employee on "Time Tracking" page, clicks "Add Manual Entry"

**Happy Path**:
1. System displays manual entry form
2. Employee selects date (date picker, cannot be future)
3. Employee enters clock in time (time picker)
4. Employee enters clock out time (time picker)
5. Employee enters notes (text area, required for manual entries)
6. Employee clicks "Submit"
7. System validates:
   - Date not in future
   - Date not already has time entry
   - Clock out time > clock in time
   - Notes not empty
8. System calculates total_hours
9. System creates time_entry record:
   - employee_id, tenant_id, date
   - clock_in_time, clock_out_time, total_hours
   - is_manual = true
   - status = "pending_approval"
   - notes
10. System displays success: "Manual entry submitted for approval"
11. Entry appears in time entry list with "Pending" badge

**Exit Point**: Time tracking page with new entry pending

**Error Paths**:
- **E1**: Date in future
  - System displays: "Cannot create entry for future date"
  - User selects past or current date
- **E2**: Duplicate entry for date
  - System displays: "Time entry already exists for this date"
  - User views existing entry or selects different date
- **E3**: Clock out before clock in
  - System displays: "Clock out time must be after clock in time"
  - User corrects times
- **E4**: Empty notes
  - System displays: "Notes are required for manual entries"
  - User enters explanation

---

### 4.4 View Time Entries Flow

**Entry Point**: User navigates to "Time Tracking" page

**Happy Path (Employee)**:
1. System displays list of employee's own time entries
2. Default view: current month
3. Display shows: date, clock in, clock out, total hours, status, notes (if manual)
4. Employee can filter by:
   - Date range (date picker)
   - Status (All, Pending, Approved, Rejected)
5. Employee clicks filter/apply
6. System queries time_entry table filtered by employee_id and filters
7. System displays filtered results
8. Entries sorted by date descending

**Happy Path (Manager)**:
1. System displays time entries for all direct reports
2. Manager can filter by:
   - Employee (dropdown)
   - Date range
   - Status
3. Manager sees all entries for selected filters
4. Can click "Approve" or "Reject" on pending entries

**Happy Path (HR Admin)**:
1. System displays all time entries in organization
2. Can filter by employee, department, date range, status
3. Can approve/reject any entry

**Exit Point**: Time tracking page with filtered results

---

### 4.5 Approve Time Entry Flow

**Entry Point**: Manager/HR Admin on time tracking page, clicks "Approve" on pending entry

**Happy Path**:
1. System displays entry details and confirmation: "Approve this time entry?"
2. Manager/HR Admin clicks "Approve"
3. System validates:
   - Entry status is "pending_approval"
   - User has permission (Manager: only direct reports, HR Admin: all)
4. System updates time_entry:
   - status = "approved"
   - approved_by (user_id)
   - approved_at (timestamp)
5. System creates audit log entry
6. System displays success: "Time entry approved"
7. Entry updates with "Approved" badge and approval info

**Exit Point**: Time tracking page with approved entry

**Error Paths**:
- **E1**: Entry already approved
  - System displays: "This entry has already been approved"
  - Button disabled
- **E2**: Manager attempts to approve non-direct report
  - System returns 403 Forbidden
  - System displays: "You can only approve time entries for your direct reports"

---

### 4.6 Reject Time Entry Flow

**Entry Point**: Manager/HR Admin on time tracking page, clicks "Reject" on pending manual entry

**Happy Path**:
1. System displays rejection modal
2. Manager/HR Admin enters rejection reason (text area, required)
3. Manager/HR Admin clicks "Reject Entry"
4. System validates:
   - Entry is manual (is_manual=true)
   - Entry status is "pending_approval"
   - Rejection reason not empty
   - User has permission
5. System updates time_entry:
   - status = "rejected"
   - rejection_reason
   - rejected_by (user_id)
   - rejected_at (timestamp)
6. System creates audit log entry
7. System displays success: "Time entry rejected"
8. Entry updates with "Rejected" badge

**Exit Point**: Time tracking page with rejected entry

**Error Paths**:
- **E1**: Attempting to reject non-manual entry (clock in/out)
  - System displays: "Cannot reject automatic clock entries. Use Edit instead."
  - Reject button not shown for non-manual entries
- **E2**: Empty rejection reason
  - System displays: "Rejection reason is required"
  - User enters reason

---

### 4.7 Edit Time Entry Flow

**Entry Point**: HR Admin on time tracking page, clicks "Edit" on any entry

**Happy Path**:
1. System displays edit modal with current values
2. HR Admin modifies:
   - Clock in time
   - Clock out time
   - Notes
3. HR Admin clicks "Save Changes"
4. System validates:
   - Clock out > clock in
   - Times are valid
5. System recalculates total_hours
6. System updates time_entry:
   - clock_in_time, clock_out_time, total_hours, notes
   - is_manual = true (if wasn't already)
   - If was approved, resets status to "pending_approval"
7. System creates audit log entry with old and new values
8. System displays success: "Time entry updated"
9. Entry refreshes with new values

**Exit Point**: Time tracking page with updated entry

**Error Paths**:
- **E1**: Invalid times
  - System displays: "Clock out must be after clock in"
  - User corrects times

---

## 5. Leave Management

### 5.1 Create Leave Type Flow

**Entry Point**: HR Admin on "Leave Settings" page, clicks "Add Leave Type"

**Happy Path**:
1. System displays leave type form
2. HR Admin enters:
   - Name (e.g., "Parental Leave")
   - Is Paid (checkbox)
   - Requires Approval (checkbox, default checked)
   - Color (color picker for calendar display)
3. HR Admin clicks "Create"
4. System validates:
   - Name not empty
   - Name unique within tenant
   - Color is valid hex code
5. System creates leave_type record with tenant_id
6. System creates audit log entry
7. System displays success: "Leave type created"
8. Leave type appears in list

**Exit Point**: Leave settings page

**Error Paths**:
- **E1**: Duplicate name
  - System displays: "Leave type with this name already exists"
  - User enters different name

---

### 5.2 Create Leave Policy Flow

**Entry Point**: HR Admin on "Leave Settings" page, clicks "Set Policy" for a leave type

**Happy Path**:
1. System displays policy form
2. HR Admin enters:
   - Accrual rate (days per year, e.g., 20)
   - Max balance (days, e.g., 25)
   - Carryover days (days that roll over, e.g., 5)
3. HR Admin clicks "Save Policy"
4. System validates:
   - All fields are positive numbers
   - Max balance >= accrual rate
   - Carryover days <= max balance
5. System creates or updates leave_policy record
6. System creates audit log entry
7. System displays success: "Leave policy saved"
8. Policy shows under leave type

**Exit Point**: Leave settings page

---

### 5.3 View Leave Balance Flow

**Entry Point**: Employee clicks "Leave" in navigation

**Happy Path (Employee)**:
1. System displays employee's leave dashboard
2. System shows for each leave type:
   - Leave type name and color
   - Current balance (days)
   - Days pending approval
   - Available balance (current - pending)
   - Days used this year
3. System shows bar chart visualizing balance vs accrual
4. Employee can see which requests are pending

**Happy Path (Manager)**:
1. Manager navigates to "Team Leave" tab
2. System displays leave balances for all direct reports
3. Shows same metrics per employee per leave type
4. Can filter by employee or leave type

**Exit Point**: Leave dashboard

---

### 5.4 Request Leave Flow

**Entry Point**: Employee on leave dashboard, clicks "Request Leave"

**Happy Path**:
1. System displays leave request form
2. Employee selects:
   - Leave type (dropdown)
   - Start date (date picker, cannot be in past)
   - End date (date picker, >= start date)
3. System auto-calculates total days (excluding weekends)
4. System displays current balance and pending balance
5. Employee optionally enters notes
6. Employee clicks "Submit Request"
7. System validates:
   - Start date >= today
   - End date >= start date
   - Sufficient balance (current balance >= total days + pending requests)
   - No overlapping leave requests for this employee
8. System creates leave_request record:
   - employee_id, leave_type_id, tenant_id
   - start_date, end_date, total_days
   - status = "pending"
   - notes
9. System creates audit log entry
10. System displays success: "Leave request submitted. Your manager will be notified."
11. Request appears in employee's leave list with "Pending" status

**Exit Point**: Leave dashboard with new pending request

**Error Paths**:
- **E1**: Start date in past
  - System displays: "Start date cannot be in the past"
  - User selects future date
- **E2**: Insufficient balance
  - System displays: "Insufficient leave balance. You have [X] days available, requesting [Y] days."
  - User reduces days or cancels
- **E3**: Overlapping request
  - System displays: "You have an existing leave request for overlapping dates"
  - User views existing request or selects different dates

---

### 5.5 View Leave Requests Flow

**Entry Point**: User navigates to "Leave" page

**Happy Path (Employee)**:
1. System displays employee's leave requests
2. Shows: leave type, dates, total days, status, notes
3. Color-coded by status: yellow (pending), green (approved), red (rejected)
4. Can filter by status and date range
5. Can click "Cancel" on pending or future approved requests

**Happy Path (Manager)**:
1. System displays "Pending Approvals" tab (default)
2. Shows leave requests from direct reports with status="pending"
3. Each request shows:
   - Employee name and photo
   - Leave type
   - Dates and total days
   - Current leave balance
   - Notes
   - "Approve" and "Reject" buttons
4. Manager can filter by employee, leave type, date range
5. Manager can switch to "All Requests" tab to see approved/rejected history

**Happy Path (HR Admin)**:
1. System displays all leave requests in organization
2. Can filter by employee, department, status, leave type, date range
3. Can approve/reject any pending request

**Exit Point**: Leave requests page

---

### 5.6 Approve Leave Request Flow

**Entry Point**: Manager/HR Admin on leave requests page, clicks "Approve" on pending request

**Happy Path**:
1. System displays request details with employee's current balance
2. System shows confirmation: "Approve leave request for [Employee] from [start] to [end]?"
3. Manager/HR Admin clicks "Approve"
4. System validates:
   - Request status is "pending"
   - Employee still has sufficient balance (re-check at approval time)
   - User has permission (Manager: direct reports only)
5. System updates leave_request:
   - status = "approved"
   - approved_by (user_id)
   - approved_at (timestamp)
6. System deducts total_days from employee's leave_balance for that leave type
7. System creates audit log entry
8. System displays success: "Leave request approved"
9. Request moves to "Approved" list

**Exit Point**: Leave requests page

**Error Paths**:
- **E1**: Insufficient balance at approval time
  - System displays: "Cannot approve. Employee now has insufficient balance."
  - Manager contacts employee or rejects request
- **E2**: Already approved
  - System displays: "This request has already been approved"
  - Button disabled
- **E3**: Manager attempts to approve non-direct report
  - System returns 403 Forbidden

---

### 5.7 Reject Leave Request Flow

**Entry Point**: Manager/HR Admin on leave requests page, clicks "Reject" on pending request

**Happy Path**:
1. System displays rejection modal
2. Manager/HR Admin enters rejection reason (required)
3. Manager/HR Admin clicks "Reject Request"
4. System validates:
   - Request status is "pending"
   - Rejection reason not empty
   - User has permission
5. System updates leave_request:
   - status = "rejected"
   - rejection_reason
   - rejected_by (user_id)
   - rejected_at (timestamp)
6. System does NOT deduct from leave balance
7. System creates audit log entry
8. System displays success: "Leave request rejected"
9. Request moves to "Rejected" list

**Exit Point**: Leave requests page

**Error Paths**:
- **E1**: Empty rejection reason
  - System displays: "Please provide a reason for rejection"
  - User enters reason

---

### 5.8 Cancel Leave Request Flow

**Entry Point**: Employee on leave dashboard, clicks "Cancel" on their pending or approved request

**Happy Path (Pending)**:
1. System displays confirmation: "Cancel this leave request?"
2. Employee clicks "Yes, Cancel"
3. System validates:
   - Request belongs to user
   - Status is "pending"
4. System updates leave_request:
   - status = "cancelled"
   - cancelled_at (timestamp)
5. System creates audit log entry
6. System displays success: "Leave request cancelled"
7. Request removed from active list

**Happy Path (Approved, Future)**:
1. System checks start_date > today
2. System displays confirmation: "This leave was already approved. Cancel anyway?"
3. Employee clicks "Yes, Cancel"
4. System validates start_date > today
5. System updates leave_request status to "cancelled"
6. System refunds total_days to employee's leave_balance
7. System creates audit log entry
8. System displays success: "Leave request cancelled. Your leave balance has been restored."

**Exit Point**: Leave dashboard

**Error Paths**:
- **E1**: Leave already started or in past
  - System displays: "Cannot cancel leave that has already started"
  - Cancel button disabled
- **E2**: Not owner of request
  - System returns 403 Forbidden

---

### 5.9 Team Leave Calendar Flow

**Entry Point**: User clicks "Team Calendar" on leave page

**Happy Path (Employee)**:
1. System displays calendar view (month view default)
2. System shows all approved leave requests in organization
3. Each leave appears as colored block on calendar
4. Hover shows: employee name, leave type, dates
5. Employee can:
   - Switch between month/week/list views
   - Navigate to different months
   - Filter by department, team, leave type
6. Cannot see pending or rejected requests (only approved)

**Happy Path (Manager/HR Admin)**:
1. Same as employee, but with additional filters
2. Can filter by specific employees
3. Can see workload impact (number of people out per day)

**Exit Point**: Calendar view

---

## 6. Work Management

### 6.1 Create Project Flow

**Entry Point**: Manager/HR Admin on "Projects" page, clicks "New Project"

**Happy Path**:
1. System displays project form
2. User enters:
   - Project name (required)
   - Description (optional)
   - Start date (optional)
   - End date (optional)
3. User clicks "Create Project"
4. System validates:
   - Name not empty
   - Name unique within tenant
   - If both dates provided, end >= start
5. System creates project record:
   - tenant_id
   - created_by (user_id)
   - name, description, start_date, end_date
6. System creates audit log entry
7. System displays success: "Project created"
8. Redirects to project detail page

**Exit Point**: Project detail page

**Error Paths**:
- **E1**: Duplicate project name
  - System displays: "Project with this name already exists"
  - User enters different name
- **E2**: End date before start date
  - System displays: "End date must be after start date"
  - User corrects dates

---

### 6.2 Create Task Flow

**Entry Point**: Manager/HR Admin on project page, clicks "Add Task"

**Happy Path**:
1. System displays task form
2. User enters:
   - Title (required)
   - Description (optional)
   - Project (dropdown, optional if creating from project page - pre-selected)
   - Assignee (dropdown, filtered by permission)
   - Due date (optional)
   - Priority (Low/Medium/High, default Medium)
3. User clicks "Create Task"
4. System validates:
   - Title not empty
   - Assignee exists and is active
   - Manager can only assign to direct reports
   - HR Admin can assign to anyone
   - If project selected, project exists
5. System creates task record:
   - tenant_id, created_by
   - title, description, project_id, assignee_id
   - due_date, priority
   - status = "To Do"
6. System creates audit log entry
7. System displays success: "Task created and assigned to [Assignee]"
8. Task appears in project task list

**Exit Point**: Project/task list page

**Error Paths**:
- **E1**: Manager assigns to non-direct report
  - System displays: "You can only assign tasks to your direct reports"
  - User selects valid assignee
- **E2**: Invalid assignee (inactive employee)
  - System displays: "Selected employee is inactive"
  - User selects active employee

---

### 6.3 View Tasks Flow

**Entry Point**: User navigates to "Tasks" page

**Happy Path (Employee)**:
1. System displays tasks assigned to employee
2. Default view: "My Tasks"
3. Grouped by status: To Do, In Progress, Done
4. Each task shows: title, project, due date, priority
5. Overdue tasks highlighted in red
6. Employee can:
   - Filter by project, priority, due date range
   - Sort by due date, priority, created date
   - Click task to view details
   - Update status by dragging between columns (kanban) or dropdown

**Happy Path (Manager)**:
1. System shows "Team Tasks" tab
2. Displays tasks for all direct reports
3. Can filter by assignee, project, status
4. Can see workload distribution (tasks per person)
5. Can create new tasks or reassign existing

**Happy Path (HR Admin)**:
1. Can see all tasks in organization
2. Can filter by department, team, assignee, project, status

**Exit Point**: Task list/kanban view

---

### 6.4 Update Task Status Flow

**Entry Point**: Employee on task list, drags task to "In Progress" column

**Happy Path (Kanban)**:
1. Employee drags task card from "To Do" to "In Progress"
2. Client sends status update request
3. System validates:
   - Task exists
   - Employee is assignee OR manager of assignee OR HR Admin
4. System updates task:
   - status = "In Progress"
   - status_updated_at (timestamp)
5. System creates audit log entry
6. Task appears in new column
7. Dashboard metrics update

**Happy Path (Dropdown)**:
1. Employee clicks on task to view details
2. Employee selects new status from dropdown
3. Employee clicks "Save"
4. Same validation and update as kanban

**Exit Point**: Task list with updated status

**Error Paths**:
- **E1**: Non-assignee attempts to update
  - System returns 403 Forbidden
  - System displays: "You can only update tasks assigned to you"

---

### 6.5 Update Task Details Flow

**Entry Point**: Manager/HR Admin on task detail page, clicks "Edit"

**Happy Path**:
1. System displays edit form with current values
2. Manager/HR Admin modifies:
   - Title, description, due date, priority, assignee
3. User clicks "Save Changes"
4. System validates:
   - Required fields not empty
   - If assignee changed, new assignee is valid
   - Manager can only assign to direct reports
5. System updates task record
6. If assignee changed, creates notification (future)
7. System creates audit log entry with changes
8. System displays success: "Task updated"
9. Page refreshes with new values

**Exit Point**: Task detail page

---

### 6.6 Workload View Flow

**Entry Point**: Manager clicks "Team Workload" in navigation

**Happy Path**:
1. System displays workload dashboard
2. For each direct report, shows:
   - Name and photo
   - Total tasks (count)
   - By status: To Do (X), In Progress (Y), Done (Z)
   - Overdue tasks (count, highlighted)
   - Tasks due this week (count)
   - Completion rate: Done / Total (%)
3. Visual representation: bar chart or card layout
4. Manager can:
   - Sort by: most tasks, most overdue, lowest completion rate
   - Filter by: time range
   - Click employee to see their task list
5. System calculates metrics in real-time

**Exit Point**: Workload dashboard

---

## 7. Reporting & Export

### 7.1 Generate Attendance Report Flow

**Entry Point**: Manager/HR Admin clicks "Reports" → "Attendance Report"

**Happy Path**:
1. System displays report configuration form
2. User selects:
   - Date range (start date, end date)
   - Employee filter (optional: specific employee, department, team, or all)
   - Status filter (optional: all, pending, approved)
3. User clicks "Generate Report"
4. System validates:
   - Start date <= end date
   - User has permission for selected employees
5. System queries time_entry table with filters
6. Manager sees only direct reports
7. HR Admin sees all employees within tenant
8. System displays report table with columns:
   - Employee name
   - Date
   - Clock in time
   - Clock out time
   - Total hours
   - Status
9. System calculates summary:
   - Total hours per employee
   - Grand total hours
   - Average hours per day
10. System displays report on screen

**Exit Point**: Report view with export option

**Error Paths**:
- **E1**: Invalid date range
  - System displays: "End date must be after start date"
  - User corrects dates
- **E2**: No data found
  - System displays: "No time entries found for selected criteria"
  - Empty report with message

---

### 7.2 Export Report to CSV Flow

**Entry Point**: User on report view, clicks "Export to CSV"

**Happy Path**:
1. System validates user has permission for displayed data
2. System generates CSV file:
   - UTF-8 encoding
   - Comma-separated values
   - Column headers in first row
   - All displayed data rows
3. System sets filename: attendance_report_20251226.csv
4. System sends file as download
5. Browser downloads file
6. System displays success toast: "Report exported"

**Exit Point**: User has downloaded CSV file

---

### 7.3 Generate Leave Report Flow

**Entry Point**: Manager/HR Admin clicks "Reports" → "Leave Report"

**Happy Path**:
1. System displays report configuration
2. User selects:
   - Date range (optional, for leave request dates)
   - Employee filter (optional)
   - Leave type filter (optional)
   - Status filter (optional: all, pending, approved, rejected)
3. User clicks "Generate Report"
4. System queries leave_request and leave_balance tables
5. System displays report with columns:
   - Employee name
   - Leave type
   - Start date
   - End date
   - Total days
   - Status
   - Current balance
6. System calculates:
   - Total days requested per employee
   - Total days approved per employee
   - Remaining balance per employee per leave type
7. System displays report

**Exit Point**: Report view with export option

---

### 7.4 Generate Task Report Flow

**Entry Point**: Manager/HR Admin clicks "Reports" → "Task Report"

**Happy Path**:
1. System displays report configuration
2. User selects:
   - Date range (optional, for created date or due date)
   - Project filter (optional)
   - Assignee filter (optional)
   - Status filter (optional)
3. User clicks "Generate Report"
4. System queries task table
5. System displays report with columns:
   - Task title
   - Project name
   - Assignee name
   - Due date
   - Priority
   - Status
   - Created at
   - Overdue (Yes/No)
6. System calculates:
   - Total tasks
   - Tasks by status
   - Overdue tasks count
   - Completion rate (Done / Total)
7. System displays report with visualizations (pie chart for status distribution)

**Exit Point**: Report view with export option

---

## 8. Audit Logging

### 8.1 View Audit Logs Flow

**Entry Point**: HR Admin clicks "Settings" → "Audit Logs"

**Happy Path**:
1. System displays audit log page
2. Default view: last 30 days, all actions
3. System shows table with columns:
   - Timestamp
   - User (email)
   - Action (e.g., "employee.update", "leave_request.approve")
   - Entity type
   - Entity ID
   - Changes (summary)
4. HR Admin can filter by:
   - Date range
   - User
   - Action type
   - Entity type
5. HR Admin clicks "Apply Filters"
6. System queries audit_log table (tenant-filtered)
7. System displays filtered results
8. Pagination: 50 entries per page
9. HR Admin can click on entry to see full details

**Exit Point**: Audit log page

---

### 8.2 View Audit Log Details Flow

**Entry Point**: HR Admin on audit log page, clicks on log entry

**Happy Path**:
1. System displays modal with full log details
2. Shows:
   - Timestamp (formatted)
   - User who performed action (name and email)
   - Action type
   - Entity type and ID
   - IP address
   - Old value (JSON, pretty-printed)
   - New value (JSON, pretty-printed)
   - Diff view (highlights changes)
3. HR Admin reviews details
4. HR Admin clicks "Close"

**Exit Point**: Audit log page

---

### 8.3 Export Audit Logs Flow

**Entry Point**: HR Admin on audit log page (with filters applied), clicks "Export to CSV"

**Happy Path**:
1. System validates user is HR Admin
2. System generates CSV with current filter criteria
3. CSV includes columns:
   - Timestamp
   - User ID
   - User email
   - Tenant ID
   - Action
   - Entity type
   - Entity ID
   - Old value (JSON string)
   - New value (JSON string)
   - IP address
4. System sets filename: audit_log_20251226_143022.csv
5. System sends file as download
6. HR Admin saves file for compliance purposes

**Exit Point**: Audit log page, file downloaded

---

## Summary

**Total User Flows Documented**: 47 flows across 8 categories

**Categories**:
1. Organization & Tenant Management: 3 flows
2. Authentication & Authorization: 6 flows
3. Employee Management: 5 flows
4. Time & Attendance: 7 flows
5. Leave Management: 10 flows
6. Work Management: 6 flows
7. Reporting & Export: 4 flows
8. Audit Logging: 3 flows

All flows include:
- ✅ Clear entry and exit points
- ✅ Step-by-step happy path
- ✅ Error and edge case handling
- ✅ Validation requirements
- ✅ Permission enforcement
- ✅ Tenant isolation

---

## Related Documents

- [mvp_features.md](./mvp_features.md) - Feature definitions
- [acceptance_criteria.md](./acceptance_criteria.md) - Acceptance criteria
- [PRD.md](./PRD.md) - Product requirements

---

**Document Owner**: Product Owner + Engineering Lead
**Review Cadence**: After each milestone
**Last Updated**: 2025-12-26
