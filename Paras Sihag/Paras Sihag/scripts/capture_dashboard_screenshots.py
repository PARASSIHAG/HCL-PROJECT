"""
Captures real, genuine screenshots of the live Streamlit dashboard using
Chrome / Edge DevTools Protocol (CDP) over WebSocket.
Developer: Paras Sihag | ABES Engineering College
"""

import subprocess
import time
import json
import base64
import requests
import asyncio
import websockets
import os
from pathlib import Path

CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
]

def find_browser():
    for p in CHROME_PATHS:
        if os.path.exists(p):
            return p
    return None

async def call_cdp(ws, req_id, method, params=None):
    payload = {"id": req_id, "method": method}
    if params:
        payload["params"] = params
    await ws.send(json.dumps(payload))
    while True:
        res = await ws.recv()
        data = json.loads(res)
        if data.get("id") == req_id:
            return data

async def cdp_capture():
    browser_bin = find_browser()
    if not browser_bin:
        print("[CDP] No Chrome or Edge executable found.")
        return False

    temp_profile = Path(os.environ.get("TEMP", ".")) / f"cdp_profile_{int(time.time())}"
    temp_profile.mkdir(parents=True, exist_ok=True)

    out_dir = Path(__file__).resolve().parent.parent / "reports" / "browser_screenshots"
    out_dir.mkdir(parents=True, exist_ok=True)

    # Launch Chrome with CDP port
    cmd = [
        browser_bin,
        "--headless=new",
        "--remote-debugging-port=9222",
        "--remote-allow-origins=*",
        f"--user-data-dir={temp_profile}",
        "--window-size=1600,1050",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--disable-gpu",
        "--no-first-run",
        "--disable-background-networking",
        "--disable-default-apps",
        "--disable-extensions",
        "about:blank"
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # Retry connecting to CDP endpoint up to 10 times
    tabs = None
    for attempt in range(10):
        time.sleep(1)
        try:
            res = requests.get("http://127.0.0.1:9222/json", timeout=2)
            if res.status_code == 200:
                tabs = res.json()
                if tabs and len(tabs) > 0 and "webSocketDebuggerUrl" in tabs[0]:
                    break
        except Exception:
            pass

    if not tabs:
        print("[CDP] Failed to connect to CDP endpoint on 127.0.0.1:9222 after 10 attempts.")
        proc.terminate()
        return False

    try:
        ws_url = tabs[0]["webSocketDebuggerUrl"]
        ws_url = ws_url.replace("localhost", "127.0.0.1")
        print(f"[CDP] Connected to DevTools WebSocket: {ws_url}")

        async with websockets.connect(ws_url, max_size=50*1024*1024, ping_interval=None) as ws:
            # Enable Page & Runtime
            await call_cdp(ws, 1, "Page.enable")
            await call_cdp(ws, 2, "Runtime.enable")

            # Navigate to Streamlit app
            print("[CDP] Navigating to http://127.0.0.1:8501...")
            await call_cdp(ws, 3, "Page.navigate", {"url": "http://127.0.0.1:8501"})

            # Wait for Streamlit React app and Plotly to render
            print("[CDP] Waiting 6 seconds for Streamlit charts to render...")
            await asyncio.sleep(6)

            # 1. Capture Dashboard Home (Executive Overview)
            data1 = await call_cdp(ws, 10, "Page.captureScreenshot", {"format": "png"})
            if "result" in data1 and "data" in data1["result"]:
                img_data = base64.b64decode(data1["result"]["data"])
                p1 = out_dir / "01_dashboard_home.png"
                with open(p1, "wb") as f: f.write(img_data)
                print(f"[CDP] Saved: {p1.name} ({len(img_data)} bytes)")

            # 2. Click Tab 2: Salary Analysis
            print("[CDP] Switching to Tab 2: Salary Analysis...")
            click_tab2 = """
            (function() {
                var tabs = document.querySelectorAll('button[role="tab"], [data-baseweb="tab"]');
                if (tabs.length > 1) { tabs[1].click(); return true; }
                return false;
            })()
            """
            await call_cdp(ws, 20, "Runtime.evaluate", {"expression": click_tab2})
            await asyncio.sleep(3)

            data2 = await call_cdp(ws, 21, "Page.captureScreenshot", {"format": "png"})
            if "result" in data2 and "data" in data2["result"]:
                img_data = base64.b64decode(data2["result"]["data"])
                p2 = out_dir / "03_salary_analysis.png"
                with open(p2, "wb") as f: f.write(img_data)
                print(f"[CDP] Saved: {p2.name} ({len(img_data)} bytes)")

            # 3. Click Tab 3: Department Analysis
            print("[CDP] Switching to Tab 3: Department Analysis...")
            click_tab3 = """
            (function() {
                var tabs = document.querySelectorAll('button[role="tab"], [data-baseweb="tab"]');
                if (tabs.length > 2) { tabs[2].click(); return true; }
                return false;
            })()
            """
            await call_cdp(ws, 30, "Runtime.evaluate", {"expression": click_tab3})
            await asyncio.sleep(3)

            data3 = await call_cdp(ws, 31, "Page.captureScreenshot", {"format": "png"})
            if "result" in data3 and "data" in data3["result"]:
                img_data = base64.b64decode(data3["result"]["data"])
                p3 = out_dir / "02_department_analysis.png"
                with open(p3, "wb") as f: f.write(img_data)
                print(f"[CDP] Saved: {p3.name} ({len(img_data)} bytes)")

            # 4. Click Tab 4: Hiring Trends
            print("[CDP] Switching to Tab 4: Hiring Trends...")
            click_tab4 = """
            (function() {
                var tabs = document.querySelectorAll('button[role="tab"], [data-baseweb="tab"]');
                if (tabs.length > 3) { tabs[3].click(); return true; }
                return false;
            })()
            """
            await call_cdp(ws, 40, "Runtime.evaluate", {"expression": click_tab4})
            await asyncio.sleep(3)

            data4 = await call_cdp(ws, 41, "Page.captureScreenshot", {"format": "png"})
            if "result" in data4 and "data" in data4["result"]:
                img_data = base64.b64decode(data4["result"]["data"])
                p4 = out_dir / "04_hiring_trends.png"
                with open(p4, "wb") as f: f.write(img_data)
                print(f"[CDP] Saved: {p4.name} ({len(img_data)} bytes)")

            # 5. Click Tab 5: Data Insights
            print("[CDP] Switching to Tab 5: Data Insights & Filtered Table...")
            click_tab5 = """
            (function() {
                var tabs = document.querySelectorAll('button[role="tab"], [data-baseweb="tab"]');
                if (tabs.length > 4) { tabs[4].click(); return true; }
                return false;
            })()
            """
            await call_cdp(ws, 50, "Runtime.evaluate", {"expression": click_tab5})
            await asyncio.sleep(3)

            data5 = await call_cdp(ws, 51, "Page.captureScreenshot", {"format": "png"})
            if "result" in data5 and "data" in data5["result"]:
                img_data = base64.b64decode(data5["result"]["data"])
                p5 = out_dir / "05_filtered_dashboard.png"
                with open(p5, "wb") as f: f.write(img_data)
                print(f"[CDP] Saved: {p5.name} ({len(img_data)} bytes)")

        return True
    finally:
        proc.terminate()
        try: proc.wait(timeout=3)
        except: proc.kill()

if __name__ == "__main__":
    asyncio.run(cdp_capture())
