`@id:SYS-003` `@upstream:REQ-005` `@upstream:REQ-006`
# Feature: Instance diff and promotion to template

The system stores per-instance changes as a diff against the instance's snapshot:
added items, removed item references, and per-item check state.
The instance view exposes this diff so users can see what is different this time.
Promotion copies selected instance-added items into the source template.

## Scenario: Instance stores a diff against its snapshot
* Given an instance
* When the user adds an item, removes an item, and checks off an item
* Then the system stores exactly these three changes as the instance's diff
* And the snapshot itself is not modified

## Scenario: Instance view exposes the diff
* Given an instance with a non-empty diff
* When the user opens the instance
* Then the added, removed, and checked items are visually distinguishable from the snapshot items

## Scenario: Promote selected additions into the source template
* Given an instance with added items "Present" and "Ski goggles" created from "Packing list"
* When the user promotes "Ski goggles" to "Packing list"
* Then the system adds "Ski goggles" to "Packing list"
* And "Present" remains only in the instance diff
* And other instances of "Packing list" are unaffected
