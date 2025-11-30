
# Advanced Python Security Automation Toolkit

A **Blue Team / SOC automation toolkit** simulating a miniature SIEM pipeline using Python to:

- Parse authentication logs  
- Detect brute-force attempts  
- Perform threat intelligence enrichment  
- Build login-hour behavioral baselines  
- Correlate all signals into a final analyst-friendly report  

---

# 📁 Project Structure

```
finalized_security_toolkit/
│── README.md
│── LICENSE
│── .gitignore
│
├── scripts/
│     ├── log_parser.py
│     ├── brute_force_detector.py
│     ├── ti_lookup.py
│     ├── anomaly_baseline.py
│     ├── correlator.py
│
├── samples/
│     ├── auth.log
│     ├── ti_db.json
│
└── reports/
      ├── parsed_logs.json          
      ├── brute_force_report.json   
      ├── ti_lookup_results.json    
      ├── anomaly_report.json       
      ├── correlation_report.json   
```

---

# 🚀 Features

### 🔹 1. Log Parsing  
`log_parser.py` extracts failed SSH login attempts from raw Linux logs and normalizes them into JSON.

### 🔹 2. Brute-Force Detection  
`brute_force_detector.py` identifies IPs exceeding a configurable threshold of failed attempts.

### 🔹 3. Threat Intelligence Enrichment  
`ti_lookup.py` enriches suspicious IPs using a local TI database (and can be easily extended to APIs).

### 🔹 4. Behavioral Anomaly Detection  
`anomaly_baseline.py` builds a baseline of login hours and flags statistically unusual activity.

### 🔹 5. Event Correlation  
`correlator.py` fuses all signals — parsed logs, brute-force suspects, TI reputation — into a final report.

---

# 🛠️ Installation

Clone the repo:

```bash
git clone https://github.com/yourusername/python-security-toolkit.git
cd python-security-toolkit
```

(Optional) Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate    # Windows
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# ▶️ Usage Instructions (Step-by-Step Pipeline)

## 1️⃣ Parse logs
```bash
python scripts/log_parser.py --log samples/auth.log --out reports/parsed_logs.json
```

## 2️⃣ Detect brute-force activity
```bash
python scripts/brute_force_detector.py --parsed reports/parsed_logs.json --out reports/brute_force_report.json --threshold 3
```

## 3️⃣ Enrich IPs with threat intel
```bash
python scripts/ti_lookup.py --ips reports/brute_force_report.json --out reports/ti_lookup_results.json
```

## 4️⃣ Build anomaly baseline
```bash
python scripts/anomaly_baseline.py --parsed reports/parsed_logs.json --out reports/anomaly_report.json
```

## 5️⃣ Correlate all results
```bash
python scripts/correlator.py --parsed reports/parsed_logs.json --brute reports/brute_force_report.json --ti reports/ti_lookup_results.json --out reports/correlation_report.json
```

---

# 📊 Example Output (Correlation Report)

```json
[
  {
    "timestamp": "Nov 15 12:05:11",
    "user": "root",
    "ip": "45.83.10.55",
    "brute_force_suspect": true,
    "ti_reputation": "malicious"
  }
]
```
---

# 🔧 Future Enhancements

- Add API-based TI lookups (VirusTotal, AbuseIPDB)  
- Add dashboards using Streamlit  
- Create `run_all.py` pipeline script  
- Add Windows Event ID parser  
- Add unit tests  

---

# 🙌 Contributions  
PRs and suggestions are welcome — this toolset is actively evolving.

