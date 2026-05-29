import pytest
from playwright.sync_api import Page, expect
from axe_playwright_python.sync_playwright import Axe

def test_individual_element_accessibility(page: Page):
    # Go to the page
    page.goto("https://shop.qaautomationlabs.com/")
    
    # Create Axe instance
    axe = Axe()
    
    # Scan only the Login button
    # Using CSS selector to target the Login button by its class
    results = axe.run(
        page,
        context={
            "include": [
                ['#loginBtn']  # Login button (using class selector)
            ]
        }
    )
    
    # Get violations from the response
    violations = results.response.get('violations', [])
    print(f"\n{len(violations)} violations found in Login button.")
    
    # Print violations in a readable way
    if len(violations) > 0:
        print(f"\n=== Found {len(violations)} accessibility violations in Login button ===")
        for v in violations:
            print(f"\nIssue: {v['description']}")
            print(f"Impact: {v['impact']} | Help: {v['helpUrl']}")
            print("Affected elements:", [node['target'] for node in v['nodes']])
        print("="*60)
    else:
        print("\n No accessibility violations found in Login button!")
    
    # Assert no accessibility violations
    assert len(violations) == 0, f"Found {len(violations)} accessibility issues in Login button!"