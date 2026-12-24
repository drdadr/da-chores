`@id:SYS-004` `@upstream:REQ-002`
# Feature: GFM markdown interchange for templates

The system serializes a template to a GFM markdown document on export
and parses a GFM markdown document into a template on import.
Task list items use the unchecked form `- [ ] Item`.

## Scenario: Export serializes a template to GFM
* Given a template with headings, paragraphs, and a checklist
* When the user exports it
* Then the system produces a GFM markdown file containing the same content
* And every checklist entry is an unchecked task list item `- [ ]`

## Scenario: Import parses GFM into a template
* Given a GFM markdown file containing task lists
* When the user imports it
* Then the system creates a template from the file's content

## Scenario: Round-trip preserves content and formatting
* Given a template
* When the system exports it and imports the result
* Then the new template has the same items, structure, and formatting
* But the markdown does not need to be byte-identical
