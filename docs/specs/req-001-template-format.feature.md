`@id:REQ-001` `@upstream:external`
# Feature: Checking off and editing templates and instances

Instances have a quick view to check off items and an edit view to change them.
Templates have only the edit view:
their items are always unchecked, because a template is reused for many occasions.

## Scenario: Quick check-off view for instances
* Given an instance with unchecked items
* When I open it in the quick view
* Then I can check off and uncheck items directly in the list

## Scenario: Templates are always unchecked
* Given a template
* Then its items are always shown unchecked
* And there is no way to check them off in the template

## Scenario: Edit view for templates and instances
* Given a template or an instance
* When I open the edit view
* Then I can add, remove, and reword its items
* And the edit view is a WYSIWYG markdown editor
