from google_auth_oauthlib.flow import InstalledAppFlow

# The permission we're asking for: upload videos
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

# Read our app's ID card and start the login
flow = InstalledAppFlow.from_client_secrets_file("client_secret.json", SCOPES)
creds = flow.run_local_server(port=0)

# Save the login so we never have to do this again
with open("token.json", "w") as f:
    f.write(creds.to_json())

print("Login saved to token.json")