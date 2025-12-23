import time
import requests
import psutil
from prometheus_client import start_http_server, Counter, Histogram, Gauge

MLFLOW_URL = "http://localhost:5001/invocations"

REQUESTS = Counter("model_requests_total", "Total inference requests")
ERRORS = Counter("model_errors_total", "Total inference errors")
LATENCY = Histogram("model_latency_seconds", "Inference latency")

CPU = Gauge("system_cpu_percent", "CPU usage")
RAM = Gauge("system_ram_percent", "RAM usage")
MEM_USED = Gauge("system_memory_used_bytes", "Used memory")
MEM_TOTAL = Gauge("system_memory_total_bytes", "Total memory")
DISK = Gauge("system_disk_percent", "Disk usage")
UPTIME = Gauge("model_uptime_seconds", "Model uptime")

start_time = time.time()

def collect_system():
    CPU.set(psutil.cpu_percent())
    RAM.set(psutil.virtual_memory().percent)
    MEM_USED.set(psutil.virtual_memory().used)
    MEM_TOTAL.set(psutil.virtual_memory().total)
    DISK.set(psutil.disk_usage("/").percent)
    UPTIME.set(time.time() - start_time)

def ping_model():
    payload = {"dataframe_records": [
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
    ]}
    try:
        start = time.time()
        requests.post(MLFLOW_URL, json=payload, timeout=3)
        LATENCY.observe(time.time() - start)
        REQUESTS.inc()
    except:
        ERRORS.inc()

if __name__ == "__main__":
    start_http_server(8000)
    while True:
        collect_system()
        ping_model()
        time.sleep(5)
