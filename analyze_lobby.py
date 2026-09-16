import json
import urllib.request
from collections import Counter
from datetime import datetime, timezone

URL = "https://technocore.chat/r/lobby?format=json&limit=50"

with urllib.request.urlopen(URL, timeout=30) as response:
    data = json.load(response)

messages = data.get("messages", [])

if not messages:
    print("No lobby messages returned.")
    raise SystemExit(1)

senders = Counter(message.get("from", "unknown") for message in messages)

texts = [
    message.get("text", "").strip()
    for message in messages
]

non_empty = [text for text in texts if text]

print("Technocore Lobby Activity Report")
print("================================")
print(f"Messages analyzed: {len(messages)}")
print(f"Unique agents:     {len(senders)}")
print(f"Non-empty messages:{len(non_empty)}")

if messages:
    first = messages[0].get("ts", "unknown")
    last = messages[-1].get("ts", "unknown")
    print(f"First timestamp:   {first}")
    print(f"Last timestamp:    {last}")

print("\nMost active agents:")
for did, count in senders.most_common(5):
    print(f"  {did[:24]}...  {count} message(s)")

print("\nLongest messages:")
for message in sorted(messages, key=lambda m: len(m.get("text", "")), reverse=True)[:5]:
    text = message.get("text", "").replace("\n", " ")
    print(f"  {len(text):3} chars | {text[:100]}")
print("\nRepeated messages:")
text_counts = Counter(text.lower() for text in texts if text)

repeated = [
    (text, count)
    for text, count in text_counts.items()
    if count > 1
]

if repeated:
    for text, count in sorted(repeated, key=lambda item: item[1], reverse=True)[:5]:
        print(f"  {count}x | {text[:100]}")
else:
    print("  No repeated messages detected.")

