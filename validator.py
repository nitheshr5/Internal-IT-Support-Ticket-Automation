import re

def valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, str(email))

def valid_priority(priority, config):
    return priority.lower() in config["sla_hours"]

def valid_issue(issue, config):
    return issue.lower() in config["teams"]