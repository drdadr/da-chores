@id:REQ-005
@upstream:external
Feature: Instance-local modifications as a diff
  Within an instance I can check off items and add or remove items just for
  this occasion. The instance stores these as a diff against the snapshot it
  was created from, so "what is different this time" stays explicit.

  Scenario: Check off items within an instance
    Given an instance with unchecked items
    When I check off an item
    Then it is marked done in this instance only

  Scenario: Add an item that exists only in the instance
    Given an instance
    When I add the item "Present for the occasion"
    Then the item appears in this instance
    And it is not added to any template

  Scenario: Remove an item only from the instance
    Given an instance containing the item "Nice shirt"
    When I remove "Nice shirt" from the instance
    Then the item is gone from this instance
    And it remains in the source template
