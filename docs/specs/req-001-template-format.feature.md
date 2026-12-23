@id:REQ-001
@upstream:external
Feature: Template as a GFM markdown document
  A template is a plain GitHub Flavored Markdown (GFM) document so that it
  stays portable, human-readable, and editable outside the app.

  Scenario: Template body is GFM markdown with task lists
    Given a template
    Then its body is GFM markdown containing any mix of headings, paragraphs, and lists
    And every checklist entry is a GFM task list item of the form "- [ ] Item" or "- [x] Item"

  Scenario: Markdown is the canonical representation
    Given a template
    When the template is stored
    Then the markdown text is the source of truth
    And any structured or rendered view is derived from the markdown

  Scenario: Templates are authored in a WYSIWYG markdown editor
    Given I am editing a template
    When I use the editor
    Then it is a WYSIWYG markdown editor built on an existing component, not hand-rolled
    And the underlying markdown is preserved exactly
