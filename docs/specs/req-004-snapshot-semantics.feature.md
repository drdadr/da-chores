@id:REQ-004
@upstream:external
Feature: Instances are snapshots of their source templates
  Once an instance is created it is fully decoupled from the templates it was
  created from. There is no live link in either direction.

  Scenario: Template edits do not affect existing instances
    Given an instance created from template "Packing list"
    When I add an item to "Packing list"
    Then the existing instance is unchanged

  Scenario: Instance edits do not affect templates
    Given an instance created from template "Packing list"
    When I add or remove items in the instance
    Then "Packing list" is unchanged

  Scenario: Instance edits do not affect other instances
    Given two instances created from the same template
    When I check off an item in one instance
    Then the other instance is unchanged
