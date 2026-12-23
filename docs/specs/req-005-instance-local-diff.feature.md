`@id:REQ-005` `@upstream:external`
# Feature: Visualizing the difference between an instance and its source templates

Within an instance I can check off items and add or remove items just for this occasion.
The instance view makes these differences visible:
which items were added, removed, or checked compared to the source templates.
This visualization is what enables promoting selected items back into a template (see REQ-006).

## Scenario: See which items were added to the instance
* Given an instance with items added during the occasion
* When I open the instance view
* Then the added items are visually marked as instance-specific

## Scenario: See which items were removed from the instance
* Given an instance in which an item was removed
* When I open the instance view
* Then the removal is visible against the source template

## Scenario: See the check state per instance
* Given an instance with checked off items
* When I open the instance view
* Then the checked items are shown as done in this instance
