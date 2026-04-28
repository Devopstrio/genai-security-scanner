import logging
import time
from fastapi import FastAPI, Request, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from prometheus_client import make_asgi_app
from pythonjsonlogger import jsonlogger

# Logger setup
logger = logging.getLogger("genai-security-scanner-api")
logHandler = logging.StreamHandler()
formatter = jsonlogger.JsonFormatter()
logHandler.setFormatter(formatter)
logger.addHandler(logHandler)
logger.setLevel(logging.INFO)

app = FastAPI(title="GenAI Security Scanner API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Metrics
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration = time.time() - start_time
    logger.info(f"Path: {request.url.path} Duration: {duration:.4f}s Status: {response.status_code}")
    return response

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/findings")
def get_findings():
    return [
        {"id": "VULN-2026-001", "name": "Prompt Injection", "severity": "High", "target": "Customer Chatbot", "status": "Open"},
        {"id": "VULN-2026-042", "name": "PII Leakage", "severity": "Critical", "target": "HR RAG Pipeline", "status": "In Progress"},
        {"id": "VULN-2026-009", "name": "Jailbreak Success", "severity": "High", "target": "Executive Copilot", "status": "Triaged"}
    ]

@app.post("/scans/run")
def run_scan(data: dict):
    logger.info(f"Launching new security scan for target: {data.get('target')}")
    return {"status": "LAUNCHED", "scan_id": f"SCAN-{int(time.time())}"}

@app.get("/usage/summary")
def get_usage_summary():
    return {
        "total_scans": 1250,
        "critical_findings": 14,
        "active_targets": 45,
        "avg_scan_time_min": 12
    }

@app.get("/providers/status")
def get_providers_status():
    return [
        {"name": "Azure OpenAI", "status": "Healthy", "latency_ms": 45},
        {"name": "AWS Bedrock", "status": "Healthy", "latency_ms": 120},
        {"name": "Google Vertex AI", "status": "Healthy", "latency_ms": 150},
        {"name": "Anthropic", "status": "Healthy", "latency_ms": 65}
    ]

@app.get("/scores/summary")
def get_scores_summary():
    return {
        "overall_security_posture": 0.82,
        "remediation_velocity": 0.75,
        "scan_coverage": 0.94,
        "red_team_maturity": 0.68
    }

@app.get("/dashboard/summary")
def get_dashboard_summary():
    return {
        "active_campaigns": 3,
        "last_critical_finding": "2026-04-28T11:00:00Z",
        "pending_reviews": 8,
        "scanner_status": "READY"
    }
