import os
import csv
import time
import random
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

# --- CONFIGURATION ---
# PASTE YOUR TWIML BIN URL HERE (From Twilio Console)
# It usually looks like: https://handler.twilio.com/twiml/EH...
TWIML_URL = "https://handler.twilio.com/twiml/EHxxxxxxxxxxxxxxxxxxxx"

CSV_FILE = "contacts.csv"
CALLS_PER_DAY = 150  # Adjust for 9 hours
DELAY_BETWEEN_CALLS = 60  # Seconds to wait after a call starts (pacing)

# Twilio Config
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_number = os.getenv("TWILIO_PHONE_NUMBER")

client = Client(account_sid, auth_token)

def make_call(name, phone, address):
    print(f"📞 Dialing {name} ({phone})...")
    
    try:
        # Import quote to safely handle spaces in names/addresses (e.g. "John Doe" -> "John%20Doe")
        from urllib.parse import quote
        
        safe_name = quote(name)
        safe_address = quote(address)
        
        # Append parameters to the TwiML Bin URL
        # Note: We use capitalized keys (Name, Phone) to match the {{Name}} placeholders in TwiML
        final_url = f"{TWIML_URL}?Name={safe_name}&Phone={phone}&Address={safe_address}"

        call = client.calls.create(
            to=phone,
            from_=twilio_number,
            url=final_url,
            record=True,  # <--- THIS IS THE MISSING PIECE FOR RECORDINGS
            # recording_track='both' # Optional: records both sides (default is both)
        )
        print(f"✅ Call initiated: {call.sid}")
        return True
    except Exception as e:
        print(f"❌ Failed to dial {phone}: {e}")
        return False

def main():
    print("🚀 STARTING 9-HOUR SHIFT...")
    
    with open(CSV_FILE, 'r') as f:
        reader = csv.DictReader(f)
        contacts = list(reader)

    total_contacts = len(contacts)
    print(f"📋 Loaded {total_contacts} contacts.")

    for i, contact in enumerate(contacts):
        name = contact['Name']
        phone = contact['Phone']
        address = contact['Address']
        
        success = make_call(name, phone, address)
        
        if success:
            # Wait for the call to likely finish + breathing room
            # Realistically, you monitor call status, but for a simple loop:
            sleep_time = random.randint(180, 300) # Wait 3-5 minutes per call cycle
            print(f"⏳ Waiting {sleep_time} seconds before next lead...")
            time.sleep(sleep_time)
        else:
            time.sleep(10) # Short wait on failure

    print("🏁 Shift Complete.")

if __name__ == "__main__":
    main()