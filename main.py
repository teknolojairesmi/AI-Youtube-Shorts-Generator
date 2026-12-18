
name: YouTube Connection Check

on:
  workflow_dispatch:

jobs:
  check-youtube:
    runs-on: ubuntu-latest

    steps:
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: pip install google-api-python-client google-auth

      - name: Check YouTube channel
        env:
          YOUTUBE_CLIENT_ID: ${{ secrets.YOUTUBE_CLIENT_ID }}
          YOUTUBE_CLIENT_SECRET: ${{ secrets.YOUTUBE_CLIENT_SECRET }}
          YOUTUBE_REFRESH_TOKEN: ${{ secrets.YOUTUBE_REFRESH_TOKEN }}
        run: |
          python - <<'PY'
          import os
          from google.oauth2.credentials import Credentials
          from google.auth.transport.requests import Request
          from googleapiclient.discovery import build

          credentials = Credentials(
              None,
              refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
              token_uri="https://oauth2.googleapis.com/token",
              client_id=os.environ["YOUTUBE_CLIENT_ID"],
              client_secret=os.environ["YOUTUBE_CLIENT_SECRET"],
              scopes=["https://www.googleapis.com/auth/youtube.readonly"]
          )

          credentials.refresh(Request())

          youtube = build(
              "youtube", "v3",
              credentials=credentials,
              cache_discovery=False
          )

          result = youtube.channels().list(
              part="snippet",
              mine=True
          ).execute()

          channels = result.get("items", [])

          if not channels:
              raise Exception("YouTube kanalı bulunamadı!")

          print("BAGLANTI BASARILI")
          print("Kanal:", channels[0]["snippet"]["title"])
          print("Kanal ID:", channels[0]["id"])
          PY
