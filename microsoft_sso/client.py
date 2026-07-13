import msal
import requests
import webbrowser
from .config import SSOConfig

class MicrosoftSSO:
    
    def __init__(self, client_id: str, redirect_uri: str, tenant_id: str = "common", client_secret: str = None):
        """
        Initialize Microsoft SSO
        """
        self.config = SSOConfig(client_id, redirect_uri, tenant_id,client_secret)
        
        # Create Microsoft Authentication Client
        # self.app = msal.PublicClientApplication(
        #     client_id=self.config.client_id,
        #     authority=f"https://login.microsoftonline.com/{self.config.tenant_id}"
        # )

        if self.config.client_secret:
            # Use Confidential Client (for web backends)
            from msal import ConfidentialClientApplication
            self.app = ConfidentialClientApplication(
                client_id=self.config.client_id,
                client_credential=self.config.client_secret,
                authority=f"https://login.microsoftonline.com/{self.config.tenant_id}"
            )
        else:
            # Use Public Client (for desktop/scripts)
            self.app = msal.PublicClientApplication(
                client_id=self.config.client_id,
                authority=f"https://login.microsoftonline.com/{self.config.tenant_id}"
            )
        
        self.token = None
        self.account = None

    def login(self):
        """Open browser and login with Microsoft"""
        print("Opening Microsoft Login in browser...")
        
        try:
            result = self.app.acquire_token_interactive(
                scopes=["User.Read","email"],
                # redirect_uri="http://localhost:5000"
            )
            
            if "access_token" in result:
                self.token = result["access_token"]
                self.account = result.get("account")
                print("✅ Login Successful!")
                return True
            else:
                print("❌ Login Failed")
                print(result.get("error_description", result))
                return False
                
        except Exception as e:
            print("Error during login:", str(e))
            return False

    def get_access_token(self):
        """Get token (used internally)"""
        if self.token:
            return self.token
        
        # Try silent login first
        accounts = self.app.get_accounts()
        if accounts:
            result = self.app.acquire_token_silent(
                scopes=self.config.scopes,
                account=accounts[0]
            )
            if "access_token" in result:
                self.token = result["access_token"]
                return self.token
        
        # If silent fails, do interactive login
        return self.login()

    def get_user_info(self):
        """Get user details from Microsoft"""
        token = self.get_access_token()
        if not token:
            return None
            
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get("https://graph.microsoft.com/v1.0/me", headers=headers)
        
        if response.status_code == 200:
            return response.json()
        else:
            print("Error getting user info:", response.text)
            return None

    def logout(self):
        """Logout user"""
        self.token = None
        self.account = None
        print("✅ Logged out successfully")