from flask import Flask, render_template

app = Flask(__name__)

PROJECT_NAME = "SecuraFlow"

# ==========================================
# Dashboard
# ==========================================

@app.route("/")
@app.route("/dashboard")
def dashboard():

    stats = {
        "pipelines": 24,
        "passed": 20,
        "failed": 4,
        "critical_cves": 3,
        "security_score": 92
    }

    return render_template(
        "dashboard.html",
        project_name=PROJECT_NAME,
        stats=stats
    )


# ==========================================
# Pipeline Monitoring
# ==========================================

@app.route("/pipelines")
def pipelines():

    pipelines_data = [
        {
            "id": "PIPE-001",
            "repository": "ecommerce-app",
            "status": "Success",
            "duration": "3m 12s"
        },
        {
            "id": "PIPE-002",
            "repository": "payment-service",
            "status": "Failed",
            "duration": "1m 42s"
        }
    ]

    return render_template(
        "pipelines.html",
        project_name=PROJECT_NAME,
        pipelines=pipelines_data
    )


# ==========================================
# SAST
# ==========================================

@app.route("/sast")
def sast():

    findings = [
        {
            "severity": "Critical",
            "issue": "SQL Injection",
            "file": "auth.py"
        },
        {
            "severity": "High",
            "issue": "Hardcoded Credential",
            "file": "config.py"
        }
    ]

    return render_template(
        "sast.html",
        project_name=PROJECT_NAME,
        findings=findings
    )


# ==========================================
# SCA
# ==========================================

@app.route("/sca")
def sca():

    dependencies = [
        {
            "package": "Flask",
            "version": "2.0.0",
            "severity": "High"
        },
        {
            "package": "Requests",
            "version": "2.25.1",
            "severity": "Medium"
        }
    ]

    return render_template(
        "sca.html",
        project_name=PROJECT_NAME,
        dependencies=dependencies
    )


# ==========================================
# Container Security
# ==========================================

@app.route("/containers")
def containers():

    images = [
        {
            "image": "ecommerce-app",
            "tag": "latest",
            "critical": 2
        }
    ]

    return render_template(
        "containers.html",
        project_name=PROJECT_NAME,
        images=images
    )


# ==========================================
# IaC Security
# ==========================================

@app.route("/iac")
def iac():

    findings = [
        {
            "resource": "AWS Security Group",
            "issue": "SSH Open to World",
            "severity": "Critical"
        }
    ]

    return render_template(
        "iac.html",
        project_name=PROJECT_NAME,
        findings=findings
    )


# ==========================================
# DAST
# ==========================================

@app.route("/dast")
def dast():

    findings = [
        {
            "url": "/login",
            "risk": "High",
            "issue": "Reflected XSS"
        }
    ]

    return render_template(
        "dast.html",
        project_name=PROJECT_NAME,
        findings=findings
    )


# ==========================================
# Reports
# ==========================================

@app.route("/reports")
def reports():

    reports_data = [
        {
            "name": "Weekly Security Report",
            "type": "PDF"
        },
        {
            "name": "Compliance Report",
            "type": "CSV"
        }
    ]

    return render_template(
        "reports.html",
        project_name=PROJECT_NAME,
        reports=reports_data
    )


# ==========================================
# Settings
# ==========================================

@app.route("/settings")
def settings():

    return render_template(
        "settings.html",
        project_name=PROJECT_NAME
    )


# ==========================================
# Run
# ==========================================

if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )