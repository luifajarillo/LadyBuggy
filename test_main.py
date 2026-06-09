import requests

BASE_URL = "http://127.0.0.1:8000"

def test_api_home_endpoint():
    """Verifies that the server is online and connected to MySQL"""
    response = requests.get(f"{BASE_URL}/")
    assert response.status_code == 200
    # This matches whatever string you have in your main.py home route
    assert "online" in response.json()["status"].lower()

def test_create_report_in_mysql():
    """Verifies that our QA automation script can successfully log a ticket into the database"""
    payload = {
        "project_name": "Automation Testing Suite",
        "title": "Database Integration Test",
        "description": "Verifying that automated payloads map cleanly into MySQL columns.",
        "severity": "Medium"
    }
    
    response = requests.post(f"{BASE_URL}/reports", json=payload)
    assert response.status_code == 200
    assert "Bug report created successfully!" in response.json()["message"]

def test_get_reports_from_mysql():
    """Verifies that data can be fetched back out of the database"""
    response = requests.get(f"{BASE_URL}/reports")
    assert response.status_code == 200
    reports = response.json()
    assert len(reports) > 0