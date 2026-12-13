
import requests

URL = "http://127.0.0.1:5000/v1/chat/completions"
sizes = [1000, 10000, 100000]

for size in sizes:
    prompt = "a" * size

    payload = {
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 20,
        "temperature": 0
    }

    try:
        r = requests.post(URL,json=payload,timeout=180)
        print("Issiustas dydis: ",size," | Atsakymas: ",r.status_code)

    except requests.RequestException as e:
        print("KLAIDA:", e)
