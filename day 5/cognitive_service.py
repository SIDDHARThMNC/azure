#  Scenario: Automating Invoice Processing with Azure Form Recognizer
# Context
# You're a data engineer at an e-commerce company. Your finance team receives
# hundreds of invoices in PNG format from vendors. Manually typing invoice
# details into the ERP system is slow and error-prone. You decide to use
# Azure Form Recognizer's prebuilt invoice model to automate extraction.

import requests

# ── Cell 1: Analyze invoice from local PNG file ──────────────────────────────

endpoint = ""
key = ""

url = endpoint + "/formrecognizer/documentModels/prebuilt-invoice:analyze?api-version=2023-07-31"

headers = {
    "Ocp-Apim-Subscription-Key": key,
    "Content-Type": "image/png"   # important for PNG
}

with open("invoice.png", "rb") as f:
    data = f.read()

response = requests.post(url, headers=headers, data=data)
print(f"Status Code: {response.status_code}")
print(f"Response Text: {response.text}")

# try:
#     print(response.json())
# except requests.exceptions.JSONDecodeError as e:
#     print(f"Error decoding JSON: {e}")
#     print(f"Raw response content: {response.text}")


# ── Cell 2: Analyze invoice from public URL ───────────────────────────────────

url2 = endpoint + "/formrecognizer/documentModels/prebuilt-invoice:analyze?api-version=2023-07-31"

headers2 = {
    "Ocp-Apim-Subscription-Key": key,
    "Content-Type": "application/json"
}

# Direct file link (must be publicly accessible)
data2 = {
    "urlSource": "https://filesamples.com/samples/document/pdf/sample1.pdf"
}

response2 = requests.post(url2, headers=headers2, json=data2)

print("Status Code:", response2.status_code)
print("Operation Location:", response2.headers.get("operation-location"))
