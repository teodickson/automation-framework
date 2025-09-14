from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
import os
from utils.qase_client import QaseClient
from utils.teams_notify import TeamsNotifier

def before_all(context):
    # Basic config
    context.base_url = os.getenv("BASE_URL", "https://example.com")
    context.qase_api_key = os.getenv("QASE_API_KEY")
    context.qase_project = os.getenv("QASE_PROJECT")
    context.teams_webhook = os.getenv("TEAMS_WEBHOOK_URL")

    # qase and teams helpers
    context.qase = QaseClient(api_key=context.qase_api_key, project=context.qase_project) if context.qase_api_key else None
    context.teams = TeamsNotifier(webhook_url=context.teams_webhook) if context.teams_webhook else None

def before_scenario(context, scenario):
    # Create a headless Chrome driver for web scenarios
    opts = Options()
    opts.add_argument('--headless=new')
    opts.add_argument('--no-sandbox')
    opts.add_argument('--disable-gpu')
    context.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=opts)

def after_scenario(context, scenario):
    # on failure, save a screenshot
    if scenario.status.name == "failed" and hasattr(context, 'driver'):
        import pathlib, time
        path = pathlib.Path("artifacts")
        path.mkdir(parents=True, exist_ok=True)
        filename = path / f"screenshot-{scenario.name.replace(' ', '_')}-{int(time.time())}.png"
        context.driver.save_screenshot(str(filename))
    if hasattr(context, 'driver'):
        context.driver.quit()

def after_all(context):
    # send a simple teams notification if configured
    total = getattr(context, 'total_failed', None)
    if context.teams:
        message = "Behave run completed."
        context.teams.send_simple_message(message)
