import os
from datetime import datetime
import pytest


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    # Check if test has failed
    if report.when == "call" and report.failed:

        # Get browser driver from test
        driver = item.funcargs.get("driver")

        if driver:
            folder = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "screenshots"
            )

            os.makedirs(folder, exist_ok=True)

            # Generate timestamp
            timestamp = datetime.now().strftime(
                "%Y-%m-%d_%H-%M-%S"
            )

            filename = f"failure_{timestamp}.png"
            path = os.path.join(folder, filename)

            # Save screenshot
            driver.save_screenshot(path)

            print("\nFailure screenshot saved:", path)