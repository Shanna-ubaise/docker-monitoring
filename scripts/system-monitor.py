import psutil
import time
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
import os

# InfluxDB settings
INFLUXDB_URL = "http://influxdb:8086"
INFLUXDB_TOKEN = os.getenv("INFLUXDB_TOKEN")
INFLUXDB_ORG = os.getenv("INFLUXDB_ORG")
INFLUXDB_BUCKET = os.getenv("INFLUXDB_BUCKET")

client = InfluxDBClient(url=INFLUXDB_URL, token=INFLUXDB_TOKEN, org=INFLUXDB_ORG)
write_api = client.write_api(write_options=SYNCHRONOUS)

print("System Monitor started...")

while True:
    try:
        # CPU metrics
        cpu_percent = psutil.cpu_percent(interval=1)
        point = Point("system_monitor") \
            .tag("host", "docker-host") \
            .tag("metric", "cpu") \
            .field("usage_percent", cpu_percent)
        write_api.write(bucket=INFLUXDB_BUCKET, record=point)
        
        # Memory metrics
        mem = psutil.virtual_memory()
        point = Point("system_monitor") \
            .tag("host", "docker-host") \
            .tag("metric", "memory") \
            .field("used_percent", mem.percent) \
            .field("available_mb", mem.available / 1024 / 1024)
        write_api.write(bucket=INFLUXDB_BUCKET, record=point)
        
        # Disk metrics
        disk = psutil.disk_usage('/')
        point = Point("system_monitor") \
            .tag("host", "docker-host") \
            .tag("metric", "disk") \
            .field("used_percent", disk.percent) \
            .field("free_gb", disk.free / 1024 / 1024 / 1024)
        write_api.write(bucket=INFLUXDB_BUCKET, record=point)
        
        print(f"Logged: CPU={cpu_percent}%, MEM={mem.percent}%, DISK={disk.percent}%")
        time.sleep(10)
        
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(10)