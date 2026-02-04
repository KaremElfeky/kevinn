import json
import os
import csv
from datetime import datetime

# File to store your leads locally (you can change this to a database later)
QUALIFIED_DB_FILE = "qualified_leads.csv"

def save_lead(name, address, phone, email, ap, mv, listing, condition, occupancy, reason, callback, closing):
    """
    Saves a qualified lead with the specific 12 pillars.
    """
    # Define the exact headers you wanted
    headers = [
        "Name", "Address", "Phone", "Email", "AP", "MV", 
        "Listing", "Condition", "Occupancy", "Reason", "Callback", "Closing"
    ]
    
    file_exists = os.path.exists(QUALIFIED_DB_FILE)
    
    try:
        with open(QUALIFIED_DB_FILE, mode='a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # Write header if file is new
            if not file_exists:
                writer.writerow(headers)
            
            # Write the lead data
            writer.writerow([
                name, address, phone, email, ap, mv, 
                listing, condition, occupancy, reason, callback, closing
            ])
            
        print(f"✅ PERFECT LEAD SAVED: {address}")
        return {
            "status": "success", 
            "message": "Lead saved successfully. You can now wrap up the call."
        }
        
    except Exception as e:
        print(f"❌ ERROR SAVING LEAD: {e}")
        return {"status": "error", "message": str(e)}
    
    
    

    # 2. Save to a local JSON file (acting as your database)
    try:
        # Load existing data if file exists
        if os.path.exists(LEADS_DB_FILE):
            with open(LEADS_DB_FILE, 'r') as f:
                try:
                    db = json.load(f)
                except json.JSONDecodeError:
                    db = {"leads": []}
        else:
            db = {"leads": []}

        # Append new lead
        db["leads"].append(lead_data)

        # Write back to file
        with open(LEADS_DB_FILE, 'w') as f:
            json.dump(db, f, indent=4)
            
        print(f"✅ LEAD SAVED: {address} | Price: {asking_price}")
        return {
            "status": "success", 
            "message": "Lead has been securely saved to the acquisitions database. You can now end the call."
        }

    except Exception as e:
        print(f"❌ ERROR SAVING LEAD: {e}")
        return {"status": "error", "message": "There was an internal error saving the lead."}

# Function mapping dictionary
# This is what main.py imports to execute the code
FUNCTION_MAP = {
    'save_lead': save_lead,
    'log_call_outcome': log_call_outcome
}
# This file will open directly in Excel
LOG_FILE = "call_results.csv"

def _write_to_csv(data):
    """Helper to write a row to the CSV file safely."""
    file_exists = os.path.exists(LOG_FILE)
    
    with open(LOG_FILE, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        # Write header if new file
        if not file_exists:
            writer.writerow(["Timestamp", "Phone", "Name", "Status", "Address", "Notes", "Asking Price"])
        
        writer.writerow([
            data.get("timestamp"),
            data.get("phone", "N/A"),
            data.get("name", "Unknown"),
            data.get("status"),
            data.get("address", "N/A"),
            data.get("notes", ""),
            data.get("asking_price", "N/A")
        ])

def log_call_outcome(status, phone, name, address, notes="", asking_price=""):
    """
    Logs the result of every single call.
    Valid Statuses: 'Voicemail', 'Not Available', 'Interested', 'Callback', 'Dead Call', 'Do Not Call'
    """
    result = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": status,
        "phone": phone,
        "name": name,
        "address": address,
        "notes": notes,
        "asking_price": asking_price
    }
    
    _write_to_csv(result)
    print(f"📝 LOGGED: {status} for {name}")
    
    return {
        "status": "success", 
        "message": f"Call result '{status}' logged. You may hang up now."
    }

# Map for the AI to use
FUNCTION_MAP = {
    'log_call_outcome': log_call_outcome
}

