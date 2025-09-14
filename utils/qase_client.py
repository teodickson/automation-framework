# Minimal QASE client example using requests.
import requests
import os
import json

class QaseClient:
    def __init__(self, api_key: str, project: str):
        self.api_key = api_key
        self.project = project
        self.base = "https://api.qase.io/v1"

    def create_run(self, title="Behave run"):
        if not self.api_key: 
            return None
        url = f"{self.base}/run/{self.project}"
        headers = {"Content-Type":"application/json", "Token": self.api_key}
        payload = {"title": title}
        r = requests.post(url, json=payload, headers=headers, timeout=10)
        return r.json() if r.ok else None

    def add_result(self, run_id, case_id, status):
        # status: 1=passed, 5=failed according to Qase docs (adjust as needed)
        if not self.api_key:
            return None
        url = f"{self.base}/result/{self.project}/{run_id}"
        headers = {"Content-Type":"application/json", "Token": self.api_key}
        payload = {"case_id": case_id, "status": status}
        r = requests.post(url, json=payload, headers=headers, timeout=10)
        return r.json() if r.ok else None
