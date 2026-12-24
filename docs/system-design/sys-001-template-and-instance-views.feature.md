`@id:SYS-001` `@upstream:REQ-001`
# Feature: Template and instance views in the system

The system maintains templates and instances as separate entities.
Instances expose a quick check-off view and an edit view.
Templates expose only the edit view, and their items carry no check state.

## Scenario: Instance quick view reflects check state
* Given an instance with items
* When a user checks off an item in the quick view
* Then the check state is stored on the instance
* And the change is visible to the user immediately

## Scenario: Templates carry no check state
* Given a template
* When the system renders it in any view
* Then all its items are shown unchecked
* And no check state is stored on the template

## Scenario: Edit view round-trips through markdown
* Given a template or an instance in the edit view
* When the user edits the markdown and saves
* Then the system stores the updated content
* And the quick view reflects the new items
