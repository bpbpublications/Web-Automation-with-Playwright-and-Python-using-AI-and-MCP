import pytest
from playwright.sync_api import Page, expect
from axe_playwright_python.sync_playwright import Axe

def test_WCAG_accessibility_Issue(page: Page):
    # Go to the page
    page.goto("https://shop.qaautomationlabs.com/")
    
    # Create Axe instance and run the scan
    axe = Axe()
    
    # Run only WCAG 2.2 AA rules
    results = axe.run(
        page,
        options={
            "runOnly": {
                "type": "tag",
                "values": ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]
            }
        }
    )

    # Get violations from the response
    violations = results.response.get('violations', [])
    print(f"{len(violations)} WCAG 2.2 AA violations found.")
    
    # Print violations in a readable way
    if len(violations) > 0:
        print(f"\n=== Found {len(violations)} WCAG 2.2 AA violations ===")
        for v in violations:
            print(f"\nIssue: {v['description']}")
            print(f"Impact: {v['impact']} | Help: {v['helpUrl']}")
            print("Affected elements:", [node['target'] for node in v['nodes']])
        print("="*60)

    assert len(violations) == 0, f"Found {len(violations)} WCAG 2.2 AA violations!"