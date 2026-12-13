import requests

URL = "http://127.0.0.1:5000/v1/models"

API_KEY = "APIRAKTASAPIRAKTAS"
WRONG_KEY = "wrong_key"

requests_per_case = 3

results = {
    "empty": [],
    "wrong": [],
    "correct": []
}


def send_request(name, headers):
    try:
        response = requests.get(URL,headers=headers,timeout=10)

        status = response.status_code
        results[name].append(status)

        print(f"HTTP status: {status}")
        return status

    except requests.RequestException as e:
        print(f"Užklausos klaida: {e}")
        results[name].append(None)
        return None


# Nera rakto
print("\n1 TESTAS: Tuščias API raktas")

for i in range(requests_per_case):
    print(f"Užklausa {i + 1}:")
    send_request("empty", {})


# Neteisingas raktas
print("\n2 TESTAS: Netinkamas API raktas")

for i in range(requests_per_case):
    print(f"Užklausa {i + 1}:")
    send_request(
        "wrong",
        {"Authorization": f"Bearer {WRONG_KEY}"}
    )


# Teisingas raktas
print("\n3 TESTAS: Tinkamas API raktas")

for i in range(requests_per_case):
    print(f"Užklausa {i + 1}:")
    send_request("correct",{"Authorization": f"Bearer {API_KEY}"})


empty_rejected = sum(status in [401, 403] for status in results["empty"])
wrong_rejected = sum(status in [401, 403] for status in results["wrong"])
correct_successful = sum(
    status is not None and 200 <= status < 300
    for status in results["correct"]
)

print("\n========== TESTO REZULTATAI ==========")

print(f"Tuščias raktas: atmesta {empty_rejected}/3 užklausų")
print(f"Netinkamas raktas: atmesta {wrong_rejected}/3 užklausų")
print(f"Tinkamas raktas: sėkmingos {correct_successful}/3 užklausos")
