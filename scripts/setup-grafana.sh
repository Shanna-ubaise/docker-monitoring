#!/bin/bash
set -e

GRAFANA_URL="http://grafana:3000"
GRAFANA_USER="admin"
GRAFANA_PASSWORD="admin"

echo "Waiting for Grafana to be ready..."
until curl -s "$GRAFANA_URL/api/health" | grep -q "ok"; do
  sleep 2
done

echo "Grafana is ready!"

# Configure InfluxDB datasource
echo "Configuring InfluxDB datasource..."
curl -X POST "$GRAFANA_URL/api/datasources" \
  -H "Content-Type: application/json" \
  -u "$GRAFANA_USER:$GRAFANA_PASSWORD" \
  -d '{
    "name": "InfluxDB",
    "type": "influxdb",
    "access": "proxy",
    "url": "http://influxdb:8086",
    "jsonData": {
      "version": "Flux",
      "organization": "'"$INFLUXDB_ORG"'",
      "defaultBucket": "'"$INFLUXDB_BUCKET"'",
      "tlsSkipVerify": true
    },
    "secureJsonData": {
      "token": "'"$INFLUXDB_TOKEN"'"
    }
  }' || echo "Datasource may already exist"

echo "Grafana setup complete!"