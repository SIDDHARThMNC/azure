import requests, os
import time
import json
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("endpoint")
key = os.getenv("key")

url = endpoint + "formrecognizer/documentModels/prebuilt-invoice:analyze?api-version=2023-07-31"

headers = {
    "Ocp-Apim-Subscription-Key": key,
    "Content-Type": "image/jpeg"
}

# step 1: send invoice
with open("receipt.jpeg", "rb") as f:
    data = f.read()

response = requests.post(url, headers=headers, data=data)

print("Step 1 Status:", response.status_code)
print("Headers:", response.headers)

# check if request accepted
if response.status_code == 202:

    result_url = response.headers["operation-location"]

    # wait for processing
    time.sleep(5)

    # step 2: get result
    result = requests.get(result_url,
                          headers={"Ocp-Apim-Subscription-Key": key})

    print("Final Result:")
    print(result.json())

else:
    print("Error:")
    print(response.text)


# ── Extract structured fields ─────────────────────────────────────────────────

result_json = result.json()

fields = result_json["analyzeResult"]["documents"][0]["fields"]

structured_output = {
    "VendorName": fields.get("VendorName", {}),
    "CustomerName": fields.get("CustomerName", {}),
    "InvoiceId": fields.get("InvoiceId", {}),
    "InvoiceDate": fields.get("InvoiceDate", {}),
    "DueDate": fields.get("DueDate", {}),
    "TotalAmount": fields.get("InvoiceTotal", {}),
    "SubTotal": fields.get("SubTotal", {}),
    "Tax": fields.get("TotalTax", {}),
    "Items": fields.get("Items", {})
}

print(json.dumps(structured_output, indent=2))


# ── Print all words from page 1 ───────────────────────────────────────────────

for word in result_json['analyzeResult']['pages'][0]['words']:
    print(word["content"])

# print(json.dumps(result_json, indent=2))
