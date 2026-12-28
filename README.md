# SentinelShield
### Advanced Intrusion Detection & Web Protection System

SentinelShield is a rule-based Web Application Firewall (WAF) and Intrusion Detection System (IDS) developed using Python and Flask.

It analyzes HTTP request input, detects suspicious attack patterns, blocks detected threats, and records security events.

## Features

- SQL Injection Detection
- Cross-Site Scripting (XSS) Detection
- Directory Traversal Detection
- Local File Inclusion (LFI) Detection
- Command Injection Detection
- IP-based Rate Limiting
- IP Activity Monitoring
- Security Event Logging
- Attack Statistics Dashboard
- Recent Security Logs
- Web-based Request Analyzer

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Regular Expressions
- Gunicorn
- Render

## Project Structure

```text
SentinelShield/
├── app.py
├── database/
│   └── db.py
├── engine/
│   ├── detector.py
│   ├── ip_monitor.py
│   └── rate_limiter.py
├── logs/
├── reports/
│   └── testing_evidence/
├── static/
│   └── css/
│       └── style.css
├── templates/
│   └── index.html
├── test_rate_limit.py
├── requirements.txt
├── Procfile
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/koyelj/SentinelShield.git
cd SentinelShield
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python app.py
```

Open the application in your browser:

http://127.0.0.1:5000

## Security Testing

The following security test categories have been verified locally:

| Test | Expected Result |
|---|---|
| Normal Request | SAFE |
| SQL Injection | BLOCKED |
| Cross-Site Scripting | BLOCKED |
| Directory Traversal | BLOCKED |
| Local File Inclusion | BLOCKED |
| Command Injection | BLOCKED |
| Rate Limiting | BLOCKED after request limit |

## Deployment

The application is deployed on Render.

**Live Application:**

https://sentinelshield-7eop.onrender.com/

**GitHub Repository:**

https://github.com/koyelj/SentinelShield

## Disclaimer

SentinelShield is an educational cybersecurity project developed for controlled testing and demonstration.

It is not intended to replace a production-grade Web Application Firewall or enterprise security solution.
