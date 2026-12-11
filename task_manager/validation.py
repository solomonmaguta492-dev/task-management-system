from datetime import datetime

def validate_task_title(title):
    if not title.strip():
        print("Title cannot be empty.")
        return False
    return True
    
def validate_task_description(description):
    if not description.strip():
        print("Description cannot be empty.")
        return False
    return True
        
    
def validate_due_date(due_date):
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        print("Invalid date. Use the format YYYY-MM-DD.")
        return False