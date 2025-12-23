import requests
import time

MLFLOW_ENDPOINT = "http://127.0.0.1:5001/invocations"

payload = {
    "dataframe_records": [
        {
            "ph": 7.2,
            "Hardness": 180.5,
            "Solids": 22000.0,
            "Chloramines": 7.1,
            "Sulfate": 330.0,
            "Conductivity": 420.0,
            "Organic_carbon": 14.2,
            "Trihalomethanes": 66.0,
            "Turbidity": 3.8
        }
    ]
}

def run_inference():
    start = time.time()
    response = requests.post(
        MLFLOW_ENDPOINT,
        json=payload,
        headers={"Content-Type": "application/json"},
        timeout=5
    )
    latency = time.time() - start

    print("Status Code:", response.status_code)
    print("Latency (s):", round(latency, 4))
    print("Response:")
    print(response.text)

if __name__ == "__main__":
    run_inference()
