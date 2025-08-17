import json

def parse(response: dict) -> list[str]:
    people = response.get("people", {}).get("result", [])

    logins = [person.get("login") for person in people if "login" in person]

    return logins

with open(r"C:\Users\russi\Downloads\Test.json", "r", encoding="utf-8") as f:
    data = json.load(f)

logins = parse(data)
print(logins)
