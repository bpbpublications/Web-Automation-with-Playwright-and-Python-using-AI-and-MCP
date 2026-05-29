import pytest
from playwright.sync_api import Page, expect
from axe_playwright_python.sync_playwright import Axe

def test_login_form_accessibility(page: Page):
    # Go to the page
    page.goto("https://shop.qaautomationlabs.com/")
    
    # Create Axe instance
    axe = Axe()
    
    # Scan only the Email and Password textbox area
    # Using CSS selectors to target the specific input fields
    results = axe.run(
        page,
        context={
            "include": [
                ['input[placeholder="Email"]'],  # Email textbox
                ['input[placeholder="Password"]']  # Password textbox
            ]
        }
    )
    
    # Get violations from the response
    violations = results.response.get('violations', [])
    print(f"\n{len(violations)} violations found in Email and Password fields.")
    
    # Print violations in a readable way
    if len(violations) > 0:
        print(f"\n=== Found {len(violations)} accessibility violations in login form ===")
        for v in violations:
            print(f"\nIssue: {v['description']}")
            print(f"Impact: {v['impact']} | Help: {v['helpUrl']}")
            print("Affected elements:", [node['target'] for node in v['nodes']])
        print("="*60)
    else:
        print("\n✓ No accessibility violations found in Email and Password fields!")
    
    # Assert no accessibility violations
    assert len(violations) == 0, f"Found {len(violations)} accessibility issues in login form!"