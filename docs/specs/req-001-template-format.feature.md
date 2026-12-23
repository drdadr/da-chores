`@id:REQ-001` `@upstream:external`
# Feature: Checking off and editing templates and instances

Templates and instances have two views:
a quick view to check off items and an edit view to change them.

## Scenario: Quick check-off view
* Given a template or an instance with unchecked items
* When I open it in the quick view
* Then I can check off and uncheck items directly in the list

## Scenario: Edit view for templates and instances
* Given a template or an instance
* When I open the edit view
* Then I can add, remove, and reword its items
* And the edit view is a WYSIWYG markdown editor
