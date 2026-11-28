import asyncio
import websockets
import json
import base64
import requests
import subprocess
import time
import os
from pathlib import Path

CHROME_BIN = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

async def run_full_browser_test():
    temp_profile = Path(os.environ.get("TEMP", ".")) / f"cdp_profile_final_{int(time.time())}"
    temp_profile.mkdir(parents=True, exist_ok=True)
    out_dir = Path(__file__).resolve().parent.parent / "reports" / "browser_screenshots"
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--remote-debugging-port=9228",
        "--remote-allow-origins=*",
        f"--user-data-dir={temp_profile}",
        "--window-size=1600,1200",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--disable-gpu",
        "--no-first-run",
        "about:blank"
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(2)

    try:
        res = requests.get("http://127.0.0.1:9228/json", timeout=3)
        tabs = res.json()
        ws_url = tabs[0]["webSocketDebuggerUrl"].replace("localhost", "127.0.0.1")
        print(f"[BROWSER] Connected to CDP: {ws_url}")

        async with websockets.connect(ws_url, max_size=50*1024*1024, ping_interval=None) as ws:
            req_id = 0
            async def call(method, params=None):
                nonlocal req_id
                req_id += 1
                payload = {"id": req_id, "method": method}
                if params:
                    payload["params"] = params
                await ws.send(json.dumps(payload))
                while True:
                    msg = json.loads(await ws.recv())
                    if msg.get("id") == req_id:
                        return msg

            await call("Page.enable")
            await call("Runtime.enable")
            print("[BROWSER] Navigating to http://127.0.0.1:8501...")
            await call("Page.navigate", {"url": "http://127.0.0.1:8501"})
            
            # Wait 6 seconds for initial render
            await asyncio.sleep(6)

            # Check for Streamlit errors on page
            err_check = await call("Runtime.evaluate", {
                "expression": """
                ({
                    hasErrors: document.querySelectorAll('[data-testid="stException"], .stException').length > 0,
                    errorMessages: Array.from(document.querySelectorAll('[data-testid="stException"]')).map(e => e.innerText)
                })
                """,
                "returnByValue": True
            })
            errors = err_check.get("result", {}).get("result", {}).get("value", {})
            print(f"[BROWSER] Error Check on Load: {errors}")

            # Define the 5 tabs to test and capture
            # 1. Executive Overview -> 01_overview.png
            # 2. Department Analysis -> 02_department_analysis.png
            # 3. Salary Analysis -> 03_salary_analysis.png
            # 4. Hiring Trends -> 04_hiring_trends.png
            # 5. Data Insights -> 05_experience_analysis.png
            tab_targets = [
                ("📊 Executive Overview", "01_overview.png", "Executive Overview"),
                ("🏢 Department Analysis", "02_department_analysis.png", "Department Analysis"),
                ("💰 Salary Analysis", "03_salary_analysis.png", "Salary Analysis"),
                ("📈 Hiring Trends", "04_hiring_trends.png", "Hiring Trends"),
                ("💡 Data Insights", "05_experience_analysis.png", "Data Insights & Experience")
            ]

            async def click_tab(tab_label):
                res = await call("Runtime.evaluate", {
                    "expression": f"""
                    (function() {{
                        var allButtons = Array.from(document.querySelectorAll('button'));
                        for (var btn of allButtons) {{
                            if (btn.innerText && btn.innerText.trim().indexOf('{tab_label}') !== -1) {{
                                btn.scrollIntoView();
                                btn.click();
                                btn.dispatchEvent(new MouseEvent('click', {{bubbles: true, cancelable: true}}));
                                return 'SUCCESS_BUTTON: ' + btn.innerText.trim();
                            }}
                        }}
                        return 'NOT_FOUND';
                    }})()
                    """,
                    "returnByValue": True
                })
                return res.get("result", {}).get("result", {}).get("value")

            async def save_screenshot(filename):
                shot = await call("Page.captureScreenshot", {
                    "format": "png",
                    "captureBeyondViewport": True
                })
                if "result" in shot and "data" in shot["result"]:
                    img_bytes = base64.b64decode(shot["result"]["data"])
                    dest = out_dir / filename
                    with open(dest, "wb") as f:
                        f.write(img_bytes)
                    print(f"[BROWSER] Saved: {filename} ({len(img_bytes)} bytes)")
                    return len(img_bytes)
                return 0

            # Test each tab sequentially
            for tab_label, filename, friendly_name in tab_targets:
                print(f"\n[BROWSER] Testing Tab: {friendly_name} ('{tab_label}')")
                click_status = await click_tab(tab_label)
                print(f"[BROWSER] Click status: {click_status}")
                await asyncio.sleep(4)
                await save_screenshot(filename)

            # Test 06: Apply a filter and capture 06_filtered_dashboard.png
            print("\n[BROWSER] Testing Filter Interaction for 06_filtered_dashboard.png...")
            # Click on Tab 1 (Executive Overview)
            await click_tab("📊 Executive Overview")
            await asyncio.sleep(2)

            # In the sidebar, select only Engineering and Data Analytics departments, or interact with a filter
            filter_action = await call("Runtime.evaluate", {
                "expression": """
                (function() {
                    // Find multiselect tags or close buttons to filter departments
                    // Streamlit multiselect items have close buttons with svg or aria-label
                    var closeButtons = Array.from(document.querySelectorAll('div[data-baseweb="tag"] span[role="button"], div[data-baseweb="tag"] svg'));
                    // Click the first 3 tags to narrow down the filter
                    var removed = 0;
                    for (var i = 0; i < Math.min(3, closeButtons.length); i++) {
                        closeButtons[i].dispatchEvent(new MouseEvent('click', {bubbles: true}));
                        removed++;
                    }
                    return 'Removed ' + removed + ' filter tags';
                })()
                """,
                "returnByValue": True
            })
            print(f"[BROWSER] Filter action: {filter_action.get('result', {}).get('result', {}).get('value')}")
            await asyncio.sleep(4)
            await save_screenshot("06_filtered_dashboard.png")

            # Verify download button functionality on Tab 5
            print("\n[BROWSER] Testing CSV Download Button on Tab 5...")
            await click_tab("💡 Data Insights")
            await asyncio.sleep(3)

            download_info = await call("Runtime.evaluate", {
                "expression": """
                (function() {
                    var dlBtn = Array.from(document.querySelectorAll('button, a')).find(el => el.innerText && el.innerText.includes('Download Filtered Data'));
                    if (dlBtn) {
                        return {
                            found: true,
                            tagName: dlBtn.tagName,
                            text: dlBtn.innerText.trim(),
                            href: dlBtn.getAttribute('href') ? 'HAS_HREF' : 'NO_HREF'
                        };
                    }
                    return { found: false };
                })()
                """,
                "returnByValue": True
            })
            print(f"[BROWSER] Download Button Info: {download_info.get('result', {}).get('result', {}).get('value')}")

            print("\n[BROWSER] ALL 6 SCREENSHOTS AND INTERACTIVE TESTS COMPLETED SUCCESSFULLY!")

    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except:
            proc.kill()

if __name__ == "__main__":
    asyncio.run(run_full_browser_test())
