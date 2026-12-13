# 5 Defects in JALA Defect Template

## DEF-001 (`MAG-101`) — Partial Mobile Number search returns 0 records on Home Page grid
- **Project**: JALA Student Skills (Magnus)
- **Severity / Priority**: S2 (Major) / P2 (High)
- **Version No**: 1.0.0
- **Components/Module**: Home Page / Student Search
- **Environment**: Chrome 131 / Windows 11
- **Test Case ID**: `TC_Home_03`
- **Description**: Verify that Admin can search students on the Home Page using complete or partial Mobile Number.
- **Test Steps**:
  - 1. Login to JALA Student Skills Web Application as Admin.
  - 2. Confirm student 'Rahul Sharma' with Mobile '9876543210' appears in Grid View.
  - 3. Enter partial mobile '98765' in the Mobile Number search text box.
  - 4. Click the Search button.
- **Expected Result**: Grid View should display matching student records whose Mobile Number contains or starts with '98765'.
- **Actual Result**: Grid View displays 'No records found' when a partial mobile number is searched; only exact 10-digit match works.

## DEF-002 (`MAG-102`) — First Name field accepts numeric-only input ('12345') during Student Creation
- **Project**: JALA Student Skills (Magnus)
- **Severity / Priority**: S3 (Moderate) / P2 (High)
- **Version No**: 1.0.0
- **Components/Module**: Student Creation Tab
- **Environment**: Chrome 131 / Windows 11
- **Test Case ID**: `TC_Create_04`
- **Description**: Verify First Name and Last Name fields enforce alphabetic character validation on the Student Creation Tab.
- **Test Steps**:
  - 1. Login as Admin and click the Student Creation Tab.
  - 2. Enter '12345' in First Name and 'Rao' in Last Name.
  - 3. Fill valid Mobile (9876543211), Email (test@example.com), Gender, DOB, Qualification, Skills.
  - 4. Click Create Student button.
- **Expected Result**: System should reject numeric-only First Name with inline validation 'First Name must contain alphabetic characters'.
- **Actual Result**: System accepts '12345' as First Name and saves the invalid student record into the Grid View.

## DEF-003 (`MAG-103`) — Description field allows >500 characters and throws SQL truncation error on Submit
- **Project**: JALA Student Skills (Magnus)
- **Severity / Priority**: S1 (Critical) / P1 (Urgent)
- **Version No**: 1.0.0
- **Components/Module**: Student Creation Tab
- **Environment**: Chrome 131 / Windows 11
- **Test Case ID**: `TC_Create_09`
- **Description**: Verify Description Text Area enforces the 500 characters limit specified in Functional Spec Sec 4.
- **Test Steps**:
  - 1. Login as Admin and open the Student Creation Tab.
  - 2. Fill all mandatory fields with valid values.
  - 3. Paste a 550-character string into the Description Text Area.
  - 4. Click Create Student button.
- **Expected Result**: Text Area should stop input at 500 characters (maxlength=500) or show a friendly validation warning before submission.
- **Actual Result**: Text Area accepts 550+ characters and fails on submit with an unhandled SQL Server 'String or binary data would be truncated' error.

## DEF-004 (`MAG-104`) — Selecting 100 records per page in Grid Pagination resets page size back to 10
- **Project**: JALA Student Skills (Magnus)
- **Severity / Priority**: S3 (Moderate) / P3 (Medium)
- **Version No**: 1.0.0
- **Components/Module**: Home Page / Pagination
- **Environment**: Edge 131 / Windows 11
- **Test Case ID**: `TC_Edit_03`
- **Description**: Verify Home Page Grid View pagination displays 10, 50, or 100 student records per page per Spec Sec 5.
- **Test Steps**:
  - 1. Login as Admin with 120 student records seeded in database.
  - 2. On Home Page Grid View, change Pagination dropdown from 10 to 50 (works).
  - 3. Change Pagination dropdown from 50 to 100.
- **Expected Result**: Grid View should display 100 student records on page 1 and 20 records on page 2.
- **Actual Result**: Dropdown resets to 10 records per page and grid reloads only 10 rows.

## DEF-005 (`MAG-105`) — Delete confirmation popup displays literal '<<Student Name>>' placeholder
- **Project**: JALA Student Skills (Magnus)
- **Severity / Priority**: S3 (Moderate) / P2 (High)
- **Version No**: 1.0.0
- **Components/Module**: Delete Student Record
- **Environment**: Chrome 131 / Windows 11
- **Test Case ID**: `TC_Delete_01`
- **Description**: Verify Delete confirmation popup dynamically inserts the selected student's name per Spec Sec 6.
- **Test Steps**:
  - 1. Login as Admin and locate student 'Asha Rao' in the Home Page Grid View.
  - 2. Click the Delete button in Asha Rao's row.
  - 3. Read the confirmation dialog message.
- **Expected Result**: Popup dialog should display: 'Do you want to delete the Asha Rao' with Yes and Cancel buttons.
- **Actual Result**: Popup dialog displays literal placeholder text: 'Do you want to delete the <<Student Name>>' instead of 'Asha Rao'.
