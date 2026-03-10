# Internal IT Support Ticket Automation

## Overview
This project implements an automated system to process internal IT support tickets for a university environment. The goal is to reduce manual processing delays, eliminate duplicate tickets, validate incoming data, and automatically route requests to the correct support teams.

The automation reads support ticket data from a CSV file, performs validation and transformation steps, detects duplicate requests, assigns the appropriate support team, calculates SLA deadlines, and generates output reports.

---

## Features

### Ticket Validation
The system validates incoming ticket data to ensure quality and consistency.

Validation rules include:
- Email format validation using regular expressions
- Priority validation (Low, Medium, High)
- Issue type validation (wifi, login, software, hardware, other)

Invalid tickets are automatically rejected with a reason.

---

### Duplicate Detection
Duplicate tickets are detected using the following rule:

Duplicate if:
- Same email
- Same issue type
- Submitted within 24 hours

Duplicate tickets are rejected and recorded in the rejected tickets report.

---

### Ticket Routing
Valid tickets are automatically routed to the correct support team.

| Issue Type | Team |
|------------|------|
| wifi | Network |
| login | IT Support |
| software | Applications |
| hardware | Infrastructure |
| other | General |

---

### SLA Calculation
Service Level Agreement (SLA) deadlines are calculated based on ticket priority.

| Priority | SLA |
|----------|-----|
| High | 4 hours |
| Medium | 24 hours |
| Low | 72 hours |

Example:

Ticket timestamp: `2026-03-11 11:00`

Priority: Low

Deadline: `2026-03-14 11:00`

---

### Ticket ID Generation
If a ticket does not contain a Ticket ID, the system automatically generates a unique ID.

Example:
```
TKT-1001  TKT-1002
```

---

## Project Structure
```
ticket_automation/
│
├── main.py
├── processor.py
├── validator.py
├── utils.py
├── config.json
├── tickets.csv
│
├── processed_tickets.csv
├── rejected_tickets.csv
├── summary_report.csv
└── automation.log
```

### Module Responsibilities

**main.py**
- Controls automation workflow
- Reads input data
- Coordinates validation and processing
- Generates output reports

**validator.py**
- Email validation
- Priority validation
- Issue type validation

**processor.py**
- Duplicate detection
- Ticket routing
- SLA calculation
- Ticket processing

**utils.py**
- Logging setup
- Ticket ID generation

**config.json**
- Configuration for SLA rules and team routing

---

## Output Files

### processed_tickets.csv
Contains all successfully processed tickets including:

- TicketID
- Name
- Email
- IssueType
- Priority
- AssignedTeam
- SLA_Deadline

---

### rejected_tickets.csv
Contains rejected tickets with reason.

Example reasons:
- Invalid Email
- Invalid Priority
- Unknown Issue Type
- Duplicate Ticket

---

### summary_report.csv
Provides summary statistics including:

- Total tickets received
- Processed tickets
- Rejected tickets
- Tickets assigned per team

---

### automation.log
Records system activity including:

- automation start/end
- validation failures
- duplicate detection
- ticket processing events
- report generation

This helps with debugging and monitoring.

---

## How to Run

Install dependency:
```
pip install pandas
```

Run automation:
```
python main.py
```

Generated outputs:
```
processed_tickets.csv
rejected_tickets.csv
summary_report.csv
automation.log
```

---

## Error Handling
The system includes multiple layers of error handling to ensure reliable automation.

Handled errors include:

- **Invalid Email**
  Tickets with improperly formatted email addresses are rejected.

- **Invalid Priority**
  Tickets with priority values outside the allowed set (Low, Medium, High) are rejected.

- **Unknown Issue Type**
  Tickets with unsupported issue categories are rejected.

- **Duplicate Tickets**
  Tickets with the same email and issue type within 24 hours are considered duplicates and rejected.

- **Storage Failure**
  Output file generation is wrapped in a try–except block.
  If the system fails to write processed tickets, rejected tickets, or summary reports due to file system issues (e.g., permission errors, disk space issues), the error is logged in `automation.log`.

---

## Design Decisions

- Python was chosen for its strong data processing capabilities.
- Modular architecture was implemented to improve maintainability.
- Configuration-driven design allows SLA and routing rules to be modified easily.
- Logging provides transparency and debugging capability.

---

## Conclusion

This solution demonstrates how automation can improve IT support operations by validating incoming data, eliminating duplicate requests, automatically routing tickets to the correct teams, and generating useful reports for monitoring system performance.