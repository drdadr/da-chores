@id:REQ-006
@upstream:external
Feature: Promoting instance additions back into a template
  After using an instance I can pick which of the items I added during the
  occasion should become a permanent part of the source template. Items not
  selected stay instance-specific.

  Scenario: Select instance-added items to add to the template
    Given an instance created from template "Packing list" with instance-added items "Present" and "Ski goggles"
    When I promote "Ski goggles" to "Packing list"
    Then "Ski goggles" is added to "Packing list"
    And "Present" remains only in the instance

  Scenario: Promotion does not alter other instances
    Given another instance created from the same template
    When I promote an item from one instance into the template
    Then the other instance is unchanged
