from app import app

client = app.test_client()

print("\nSENTINELSHIELD RATE LIMIT INTEGRATION TEST")
print("=" * 45)

allowed = 0
blocked = 0

for i in range(22):
    response = client.post(
        "/",
        data={"user_input": "Hello SentinelShield"}
    )

    page = response.get_data(as_text=True)

    if "Rate Limit Exceeded" in page:
        blocked += 1
        print(f"Request {i + 1}: BLOCKED")
    else:
        allowed += 1
        print(f"Request {i + 1}: ALLOWED")

print("=" * 45)
print("Allowed Requests:", allowed)
print("Blocked Requests:", blocked)

if allowed == 20 and blocked == 2:
    print("RESULT: INTEGRATION TEST PASSED")
else:
    print("RESULT: INTEGRATION TEST FAILED")
