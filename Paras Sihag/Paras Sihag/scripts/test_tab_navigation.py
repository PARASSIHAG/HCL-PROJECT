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

async def test_tabs():
    temp_profile = Path(os.environ.get("TEMP", ".")) / f"cdp_profile_test_{int(time.time())}"
    temp_profile.mkdir(parents=True, exist_ok=True)
    out_dir = Path(__file__).resolve().parent.parent / "reports" / "browser_screenshots"
    out_dir.mkdir(parents=True, exist_ok=True)

    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--remote-debugging-port=9225",
        "--remote-allow-origins=*",
        f"--user-data-dir={temp_profile}",
        "--window-size=1600,1050",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        "--disable-gpu",
        "--no-first-run",
        "about:blank"
    ]
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(2)

    try:
        res = requests.get("http://127.0.0.1:9225/json", timeout=2)
        tabs = res.json()
        ws_url = tabs[0]["webSocketDebuggerUrl"].replace("localhost", "127.0.0.1")
        print(f"[TEST] Connected to {ws_url}")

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
            print("[TEST] Navigating to http://127.0.0.1:8501...")
            await call("Page.navigate", {"url": "http://127.0.0.1:8501"})
            
            # Wait up to 10 seconds for page to load
            await asyncio.sleep(6)
            
            page_info = await call("Runtime.evaluate", {
                "expression": """
                ({
                    title: document.title,
                    url: window.location.href,
                    bodyText: document.body.innerText.substring(0, 500),
                    buttonCount: document.querySelectorAll('button').length,
                    buttons: Array.from(document.querySelectorAll('button')).map(b => b.innerText.trim())
                })
                """,
                "returnByValue": True
            })
            print("[TEST] Page info:", json.dumps(page_info.get("result", {}).get("result", {}).get("value"), indent=2))

            # Loop through each tab, click it, wait, and capture screenshot
            tabs_to_test = [
                ("Executive Overview", "📊 Executive Overview", "01_dashboard_home.png"),
                ("Salary Analysis", "💰 Salary Analysis", "02_salary_analysis.png"),
                ("Department Analysis", "🏢 Department Analysis", "03_department_analysis.png"),
                ("Hiring Trends", "📈 Hiring Trends", "04_hiring_trends.png"),
                ("Data Insights", "💡 Data Insights", "05_data_insights.png")
            ]

            for short_name, full_name, fname in tabs_to_test:
                print(f"[TEST] Clicking tab '{full_name}' -> {fname}...")
                click_res = await call("Runtime.evaluate", {
                    "expression": f"""
                    (function() {{
                        var allButtons = Array.from(document.querySelectorAll('button'));
                        for (var btn of allButtons) {{
                            if (btn.innerText && btn.innerText.trim().indexOf('{full_name}') !== -1) {{
                                btn.scrollIntoView();
                                btn.click();
                                btn.dispatchEvent(new MouseEvent('click', {{bubbles: true, cancelable: true}}));
                                return 'CLICKED_BUTTON: ' + btn.innerText.trim();
                            }}
                        }}
                        // Fallback to leaf element
                        var leaf = Array.from(document.querySelectorAll('*')).find(function(el) {{
                            return el.children.length === 0 && el.innerText && el.innerText.trim() === '{full_name}';
                        }});
                        if (leaf) {{
                            var b = leaf.closest('button') || leaf;
                            b.scrollIntoView();
                            b.click();
                            b.dispatchEvent(new MouseEvent('click', {{bubbles: true, cancelable: true}}));
                            return 'CLICKED_LEAF: ' + leaf.innerText.trim();
                        }}
                        return 'NOT_FOUND';
                    }})()
                    """,
                    "returnByValue": True
                })
                clicked_title = click_res.get("result", {}).get("result", {}).get("value")
                print(f"[TEST] Clicked tab result: {clicked_title}")
                await asyncio.sleep(4)

                shot = await call("Page.captureScreenshot", {
                    "format": "png",
                    "captureBeyondViewport": True
                })
                if "result" in shot and "data" in shot["result"]:
                    img_bytes = base64.b64decode(shot["result"]["data"])
                    dest = out_dir / fname
                    with open(dest, "wb") as f:
                        f.write(img_bytes)
                    print(f"[TEST] Successfully saved {fname} ({len(img_bytes)} bytes)")

    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except:
            proc.kill()

if __name__ == "__main__":
    asyncio.run(test_tabs())
