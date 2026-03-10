import logging

ticket_counter = 1000

def setup_logger():
    logging.basicConfig(
        filename="automation.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

def generate_ticket_id():
    global ticket_counter
    ticket_counter += 1
    return f"TKT-{ticket_counter}"