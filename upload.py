from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]

# Load the saved login (no browser this time)
creds = Credentials.from_authorized_user_file("token.json", SCOPES)
youtube = build("youtube", "v3", credentials=creds)

request = youtube.videos().insert(
    part="snippet,status",
    body={
        "snippet": {
            "title": "Auto-poster test",
            "description": "Testing my upload script",
            "tags": ["test"],
        },
        "status": {"privacyStatus": "private"},
    },
    media_body=MediaFileUpload("test.mov", resumable=True),
)

response = request.execute()
print("Uploaded! Video ID:", response["id"])