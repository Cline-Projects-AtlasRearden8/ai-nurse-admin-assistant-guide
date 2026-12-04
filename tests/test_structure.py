"""Offline passing tests for the AI Nurse Admin Assistant Guide."""

import os
import pathlib

PROJECT_ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_idea_md_exists():
    """idea.md must exist with required labeled sections."""
    idea_path = PROJECT_ROOT / "idea.md"
    assert idea_path.exists(), "idea.md must exist at project root"
    content = idea_path.read_text()
    required_labels = [
        "Problem:",
        "Who:",
        "Today:",
        "Alternatives:",
        "Why this wins:",
        "VERDICT:",
    ]
    for label in required_labels:
        assert label in content, f"idea.md must contain '{label}' label"


def test_readme_exists_with_usage():
    """README.md must exist with a Usage section."""
    readme_path = PROJECT_ROOT / "README.md"
    assert readme_path.exists(), "README.md must exist at project root"
    content = readme_path.read_text()
    assert "Usage" in content, "README.md must contain a Usage section"


def test_license_exists_with_correct_copyright():
    """LICENSE must exist with exact copyright line."""
    license_path = PROJECT_ROOT / "LICENSE"
    assert license_path.exists(), "LICENSE must exist at project root"
    content = license_path.read_text()
    assert (
        "Copyright (c) 2026 Asdale Dynamics, LLC" in content
    ), 'LICENSE must contain "Copyright (c) 2026 Asdale Dynamics, LLC"'


def test_prompt_templates_md_exists():
    """docs/prompt-templates.md must exist."""
    path = PROJECT_ROOT / "docs" / "prompt-templates.md"
    assert path.exists(), "docs/prompt-templates.md must exist"


def test_getting_started_md_exists():
    """docs/getting-started.md must exist."""
    path = PROJECT_ROOT / "docs" / "getting-started.md"
    assert path.exists(), "docs/getting-started.md must exist"


def test_website_index_html_exists():
    """website/index.html must exist."""
    path = PROJECT_ROOT / "website" / "index.html"
    assert path.exists(), "website/index.html must exist"


def test_local_prompts_contain_placeholders():
    """Prompt templates must use {{PLACEHOLDER}} format for privacy."""
    content = (PROJECT_ROOT / "docs" / "prompt-templates.md").read_text()
    assert "{{INSERT_" in content, "Prompt templates must use {{INSERT_} placeholders"