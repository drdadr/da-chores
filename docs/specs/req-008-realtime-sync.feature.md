@id:REQ-008
@upstream:external
Feature: Real-time synchronization of shared instances
  When an instance is shared, users packing together see each other's changes
  in near real time. The system is forgiving about conflicts: if two users
  check off the same item, either outcome is acceptable, so per-item
  last-write-wins is sufficient and no CRDT is required.

  Scenario: Changes propagate to other users in near real time
    Given an instance shared between two users
    When one user checks off an item
    Then the other user sees the item checked off without manual refresh

  Scenario: Concurrent edits converge
    Given an instance shared between two users
    When both users edit overlapping items at the same time
    Then both clients converge to the same state
    And per-item last-write-wins is an acceptable conflict resolution

  Scenario: No item is lost without any record
    Given an instance shared between two users
    When conflicts occur
    Then the system favors availability and convergence over strict consistency
