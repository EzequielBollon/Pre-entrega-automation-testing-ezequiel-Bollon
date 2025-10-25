import os
import pytest
from utils.driver import create_driver


REPORTS_DIR = os.path.join(os.path.dirname(__file__), "reports")
if not os.path.exists(REPORTS_DIR):
    os.makedirs(REPORTS_DIR)


@pytest.fixture(scope="session")
def driver():
    driver = create_driver()
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
# hook para tomar screenshot al fallar
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get('driver')
    if driver:
        screenshot_path = os.path.join(REPORTS_DIR, f"{item.name}.png")
        driver.save_screenshot(screenshot_path)
# adjuntar al reporte HTML (pytest-html lo mostrará en secciones)
    if hasattr(rep, 'extra'):
        rep.extra.append(pytest_html.extras.png(screenshot_path))