import requests

response = requests.get("https://api.roic.ai/v3.0.0/documents/transcripts/tredit_hbBlbCUawzMoz0/edited?apikey=E1itGgEu940GHyj4SZN6jgarF80xeTqH")
data = response.json()
print(data)