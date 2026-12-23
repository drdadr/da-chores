@id:REQ-002
@upstream:external
Feature: Markdown import and export of templates
  Templates can be exported to and imported from markdown files. This covers
  onboarding from existing markdown lists and offboarding without lock-in.
  Export/import of instances is explicitly out of scope for now.

  Scenario: Export a template as a markdown file
    Given I have a template
    When I export it
    Then I receive a GFM markdown file whose content equals the template body

  Scenario: Import markdown files as templates
    Given I have one or more GFM markdown files containing task lists
    When I import them
    Then each file becomes a template with its markdown body preserved

  Scenario: Export followed by import is lossless
    Given a template
    When I export it and import the result as a new template
    Then the new template is identical to the original
