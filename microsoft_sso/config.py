class SSOConfig:
    def __init__(self, client_id, redirect_uri, tenant_id,client_secret=None):
        self.client_id = client_id
        self.tenant_id = tenant_id
        self.redirect_uri = redirect_uri
        self.scopes = ["User.Read","email"]
        self.client_secret = client_secret