`@id:REQ-002` `@upstream:external`
# Feature: GFM markdown import and export of templates

Templates are exchanged with the outside world as GitHub Flavored Markdown (GFM) files.
GFM is the interchange flavor:
checklist entries are GFM task list items of the form `- [ ] Item`.
Templates are always unchecked, so the checked state is not part of the template interchange format.
This covers onboarding from existing markdown lists and offboarding without lock-in.
Export and import of instances is out of scope for now.

## Scenario: Export a template as a GFM markdown file
* Given I have a template
* When I export it
* Then I receive a GFM markdown file containing the template's checklist

## Scenario: Import GFM markdown files as templates
* Given I have one or more GFM markdown files containing task lists
* When I import them
* Then each file becomes a template

## Scenario: Export followed by import preserves content and formatting
* Given a template
* When I export it and import the result as a new template
* Then the new template is semantically identical to the original
* And the same items, structure, and formatting are preserved
* But the files do not need to be byte-identical, e.g. whitespace may differ
