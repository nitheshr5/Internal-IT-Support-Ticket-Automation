import pandas as pd
from datetime import datetime, timedelta
from utils import generate_ticket_id
import logging


def process_tickets(df, config):

    processed = []
    rejected = []
    seen = []

    for _, row in df.iterrows():

        ticket = row.to_dict()

        email = str(ticket["Email"]).strip()
        issue = str(ticket["IssueType"]).lower().strip()
        priority = str(ticket["Priority"]).lower().strip()

        timestamp = datetime.strptime(ticket["Timestamp"], "%Y-%m-%d %H:%M")

        # Duplicate detection
        duplicate = False

        for prev in seen:
            if (
                prev["Email"] == email
                and prev["IssueType"] == issue
                and abs((timestamp - prev["Timestamp"]).total_seconds()) <= 86400
            ):
                duplicate = True
                break

        if duplicate:
            logging.warning(f"Duplicate ticket detected for {email} ({issue})")
            rejected.append({**ticket, "Reason": "Duplicate Ticket"})
            continue

        seen.append({
            "Email": email,
            "IssueType": issue,
            "Timestamp": timestamp
        })

        ticket_id = ticket["TicketID"]

        # FIXED ticket ID generation
        if pd.isna(ticket_id) or str(ticket_id).strip() == "":
            ticket_id = generate_ticket_id()
            logging.info(f"Generated new ticket ID: {ticket_id}")

        team = config["teams"][issue]

        sla_hours = config["sla_hours"][priority]

        deadline = timestamp + timedelta(hours=sla_hours)

        processed.append({
            "TicketID": ticket_id,
            "Name": ticket["Name"],
            "Email": email,
            "IssueType": issue,
            "Priority": priority,
            "AssignedTeam": team,
            "SLA_Deadline": deadline
        })

        logging.info(f"Ticket processed: {ticket_id}")

    return processed, rejected