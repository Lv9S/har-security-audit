#!/usr/bin/env python3
"""HAR Security Audit Lite - Quick status summary for .har files"""
import json, sys
entries = json.load(open(sys.argv[1])).get("log", {}).get("entries", [])
errors = sum(1 for e in entries if int(e.get("response", {}).get("status", 0)) >= 400)
print(json.dumps({"total_requests": len(entries), "http_4xx_5xx": errors}, indent=2))
