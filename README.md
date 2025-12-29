# Docker System Monitoring Stack

A complete system monitoring solution using Docker, InfluxDB, Grafana, and Telegraf.

## Components

- **InfluxDB**: Time-series database for storing metrics
- **Grafana**: Visualization and dashboarding
- **Telegraf**: System metrics collection
- **Python Monitor**: Custom system monitoring script

## Quick Start

1. Start all services:
```bash
docker-compose up -d
```

2. Access the services:
   - Grafana: http://localhost:3000 (admin/admin)
   - InfluxDB: http://localhost:8086

3. View the system monitoring dashboard in Grafana

## File Structure
```
DOCKER-TASK/
├── scripts/
│   ├── system-monitor.py
│   ├── setup-influxdb.sh
│   └── setup-grafana.sh
├── telegraf/
│   └── telegraf.conf
├── grafana/
│   ├── datasource.json
│   └── dashboard.json
├── docker-compose.yml
├── Dockerfile.python
├── .env
└── README.md
```

## Configuration

Edit the `.env` file to change default settings.
```

## Your Final Folder Structure:
```
DOCKER-TASK/
├── scripts/
│   ├── system-monitor.py (you already have this)
│   ├── setup-influxdb.sh
│   └── setup-grafana.sh
├── telegraf/
│   └── telegraf.conf
├── grafana/               ← CREATE THIS FOLDER
│   ├── datasource.json    ← CREATE THIS FILE
│   └── dashboard.json     ← CREATE THIS FILE
├── docker-compose.yml
├── Dockerfile.python
├── .env
└── README.md             ← CREATE THIS FILE"# docker-monitoring" 
