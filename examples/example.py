import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from microsoft_sso.client import MicrosoftSSO

# Replace with your own values
sso = MicrosoftSSO(
    client_id="",      # ← Change this
    redirect_uri="http://localhost:5000", # ← Change this
    tenant_id=""                    # Use "common" for personal + work accounts
)

# Login
if sso.login():
    user = sso.get_user_info()
    print("User Information:")
    print("Name:", user.get("displayName"))
    print("Email:", user.get("mail") or user.get("userPrincipalName"))