#!/bin/bash
set -e

echo "Waiting for InfluxDB to be ready..."
until curl -s http://influxdb:8086/health | grep -q '"status":"pass"'; do
  sleep 2
done

echo "InfluxDB is ready!"

# Check if already setup
if influx bucket list --host http://influxdb:8086 --token $INFLUXDB_TOKEN --org $INFLUXDB_ORG &> /dev/null; then
  echo "InfluxDB already configured"
  exit 0
fi

echo "Setting up InfluxDB..."
# Setup is already done by docker-compose INIT variables
echo "Organization: $INFLUXDB_ORG"
echo "Bucket: $INFLUXDB_BUCKET"
echo "Token: [CONFIGURED]"
echo "Setup complete!"