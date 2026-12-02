import requests

response = requests.get("https://api.roic.ai/v3.0.0/documents/transcripts/trraw_hbBlbCUawzMoz0/raw?apikey=E1itGgEu940GHyj4SZN6jgarF80xeTqH")
raw_call_transcript = response.json()
print(raw_call_transcript)