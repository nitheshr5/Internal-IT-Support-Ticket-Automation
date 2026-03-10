import pandas as pd
import json
import logging

from validator import valid_email, valid_priority, valid_issue
from processor import process_tickets
from utils import setup_logger

# Setup logging system
setup_logger()

logging.info("Automation started")

try:

    #  Load ticket data
    df = pd.read_csv("tickets.csv")

    logging.info(f"Total tickets loaded: {len(df)}")

    # Load configuration file
    with open("config.json") as f:
        config = json.load(f)

    valid_rows = []
    rejected = []

    # Validation Stage
    for _, row in df.iterrows():

        ticket = row.to_dict()

        email = str(ticket["Email"]).strip()
        priority = str(ticket["Priority"]).lower().strip()
        issue = str(ticket["IssueType"]).lower().strip()

        # Email validation
        if not valid_email(email):
            logging.warning(f"Invalid email detected: {email}")
            rejected.append({**ticket, "Reason": "Invalid Email"})
            continue

        # Priority validation
        if not valid_priority(priority, config):
            logging.warning(f"Invalid priority detected: {priority}")
            rejected.append({**ticket, "Reason": "Invalid Priority"})
            continue

        # Issue type validation
        if not valid_issue(issue, config):
            logging.warning(f"Unknown issue type: {issue}")
            rejected.append({**ticket, "Reason": "Unknown Issue Type"})
            continue

        # Valid ticket added for processing
        valid_rows.append(ticket)

    valid_df = pd.DataFrame(valid_rows)

    logging.info(f"Valid tickets after validation: {len(valid_df)}")

    # Ticket Processing
    #    - Duplicate detection
    #    - Ticket routing
    #    - SLA calculation
    processed, rejected_duplicates = process_tickets(valid_df, config)

    rejected.extend(rejected_duplicates)

    processed_df = pd.DataFrame(processed)
    rejected_df = pd.DataFrame(rejected)

    logging.info(f"Processed tickets: {len(processed_df)}")
    logging.info(f"Rejected tickets: {len(rejected_df)}")

    # Generate Summary Report
    summary = {
        "Total Tickets": len(df),
        "Processed Tickets": len(processed_df),
        "Rejected Tickets": len(rejected_df)
    }

    team_counts = processed_df["AssignedTeam"].value_counts().to_dict()

    summary_rows = []

    for key, value in summary.items():
        summary_rows.append({"Metric": key, "Value": value})

    for team, count in team_counts.items():
        summary_rows.append({"Metric": f"Tickets for {team}", "Value": count})

    summary_df = pd.DataFrame(summary_rows)

    # Storage Failure Handling
    # Wrap file saving inside try-except block
    # This prevents crashes if disk or permission errors occur
    try:

        processed_df.to_csv("processed_tickets.csv", index=False)
        rejected_df.to_csv("rejected_tickets.csv", index=False)
        summary_df.to_csv("summary_report.csv", index=False)

        logging.info("All output files saved successfully")

    except Exception as storage_error:

        logging.error(f"Storage failure while saving output files: {storage_error}")

    logging.info("Summary report generated")
    logging.info("Automation completed successfully")

# Global Error Handling
# Catches unexpected system errors
except Exception as e:

    logging.error(f"Automation failed: {e}")