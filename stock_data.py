import json

import requests

response = requests.get("https://api.roic.ai/v3.0.0/documents/transcripts/trraw_hbBlbCUawzMoz0/raw?apikey=E1itGgEu940GHyj4SZN6jgarF80xeTqH")
raw_call_transcript = response.json()
print(raw_call_transcript)


prompt = f"""
Analyze the following company:

{json.dumps(raw_call_transcript)}

Provide:
1. Business quality
2. Financial strength
3. Risks
4. Investment summary
"""

