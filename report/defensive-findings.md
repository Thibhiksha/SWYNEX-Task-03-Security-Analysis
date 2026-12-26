# SWYNEX Security Analyst Internship
## Task 03 – Defensive Findings Report

### 1. Project Overview
This project reviews a synthetic security event dataset in an authorized local practice environment. The objective is to validate the dataset, identify noteworthy security observations, and document defensive findings.

### 2. Tools Used
- Python
- Visual Studio Code
- CSV dataset
- Windows operating system

### 3. Dataset Summary
- Total records: 24
- Total fields: 6
- Missing values: 0
- Duplicate event IDs: 0

### 4. Analysis Results

**Severity distribution**
- High: 10
- Medium: 4
- Low: 10

**Decision distribution**
- Allow: 7
- Deny: 5
- Review: 12

**Event type distribution**
- Configuration change: 11
- Access denied: 8
- Login: 5

### 5. Defensive Findings

Two high-severity events were marked with an allow decision:

- EVENT-0004
- EVENT-0022

These events are recommended for further review by a security analyst.

The dataset does not include an authorization policy or configuration baseline. Therefore, these observations are review candidates and are not confirmed security violations.

### 6. Validation Results

Three validation cases were performed:

- T01 – Normal input: PASS
- T02 – Missing input: PASS
- T03 – Constraint violation: PASS

The program successfully processed valid input, displayed an error for a missing file, and rejected incorrect column names.

### 7. Recommendations
- Review high-severity events marked as allow.
- Verify security decisions against an approved authorization policy.
- Maintain consistent dataset column names.
- Validate input files before processing.
- Investigate unusual events before making security conclusions.

### 8. Assumptions and Limitations
- The dataset contains synthetic practice records only.
- No real production systems or accounts were accessed.
- No authorization policy or configuration baseline was provided.
- Findings are based only on the supplied practice dataset.

### 9. Conclusion
The dataset review and validation tests were completed successfully. Two high-severity allow events were identified as candidates for further investigation. The project demonstrates basic security data validation, defensive analysis, and evidence documentation.