`@id:REQ-003` `@upstream:external`
# Feature: Instantiating a chore from one or more templates

A chore instance is created by selecting one or more templates.
The selected templates are concatenated in the chosen order to form the instance's checklist.
Templates themselves never reference other templates.

## Scenario: Create an instance from a single template
* Given I have a template "Packing list"
* When I instantiate a chore from "Packing list"
* Then the instance contains the template's items

## Scenario: Name the instance at creation
* Given I have a template "Packing list"
* When I instantiate a chore from "Packing list" and name it "Vacation Summer 2026"
* Then the instance is called "Vacation Summer 2026"

## Scenario: Create an instance from multiple templates
* Given I have templates "General travel" and "Ski specifics"
* When I instantiate a chore selecting both "General travel" and "Ski specifics"
* Then the instance contains both checklists concatenated in the selected order

## Scenario: Reorder content at instantiation time
* Given I am instantiating a chore from multiple templates
* When I reorder the templates or their sections
* Then the instance reflects the chosen order
