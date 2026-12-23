@id:REQ-003
@upstream:external
Feature: Instantiating a chore from one or more templates
  A chore instance is created by selecting one or more templates. The selected
  templates are concatenated in the chosen order, which is equivalent to
  copy-pasting their markdown documents into one new document. Templates
  themselves never reference other templates.

  Scenario: Create an instance from a single template
    Given I have a template "Packing list"
    When I instantiate a chore from "Packing list"
    Then the instance contains the template's items

  Scenario: Create an instance from multiple templates
    Given I have templates "General travel" and "Ski specifics"
    When I instantiate a chore selecting both "General travel" and "Ski specifics"
    Then the instance contains the concatenated contents of both templates in the selected order
    And this is equivalent to merging both markdown documents into one new document

  Scenario: Reorder content at instantiation time
    Given I am instantiating a chore from multiple templates
    When I reorder the templates or their sections
    Then the instance reflects the chosen order
