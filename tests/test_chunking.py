"""Tests for Markdown chunking and metadata validation."""

import pytest
from pydantic import ValidationError

from app.services.chunking import split_markdown


def test_split_markdown_tracks_all_heading_levels_and_ignores_fenced_headings() -> None:
    markdown = """# Level one
First section.
## Level two
Second section.
### Level three
Third section.
#### Level four
Fourth section.
##### Level five
Fifth section.
###### Level six
Sixth section.

```markdown
# Not a heading
```
"""

    documents = split_markdown(markdown, doc_type="runbook", file_name="example.md")

    deepest_section = next(
        document for document in documents if document.metadata.get("Header 6")
    )
    assert deepest_section.metadata["section_title"] == "Level six"
    assert deepest_section.metadata["doc_type"] == "runbook"
    assert deepest_section.metadata["file_name"] == "example.md"
    assert "# Not a heading" in deepest_section.page_content
    assert len(documents) == 6


def test_split_markdown_rejects_unknown_document_types() -> None:
    with pytest.raises(ValidationError):
        split_markdown("# Section\nSome content.", doc_type="unknown", file_name="example.md")
