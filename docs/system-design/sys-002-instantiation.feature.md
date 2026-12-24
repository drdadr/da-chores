`@id:SYS-002` `@upstream:REQ-003` `@upstream:REQ-004`
# Feature: Instantiation of a chore from templates

The system creates an instance by concatenating the checklists of the selected templates
in the selected order into a new, named snapshot.
The instance keeps a record of which templates and order it was created from.
After creation the instance is decoupled from those templates.

## Scenario: Create an instance from multiple templates
* Given templates "General travel" and "Ski specifics"
* When the user instantiates a chore selecting both, in that order
* Then the system creates a new instance whose checklist is the concatenation of both templates' checklists
* And the instance records its source templates and their order

## Scenario: Instance is a snapshot
* Given an instance created from template "Packing list"
* When the template is edited afterwards
* Then the instance's checklist is unchanged
* And the instance keeps working even if the template is deleted

## Scenario: Name and reorder at creation
* Given the user is instantiating from multiple templates
* When the user names the instance "Vacation Summer 2026" and reorders the sections
* Then the system stores the name and the chosen order on the new instance
