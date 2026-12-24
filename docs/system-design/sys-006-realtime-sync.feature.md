`@id:SYS-006` `@upstream:REQ-008`
# Feature: Real-time synchronization of shared instances

The system broadcasts changes to a shared instance to all users currently viewing it.
Conflicts are resolved per item with last-write-wins:
the system accepts the forgiving convergence and never blocks a user because of a conflict.

## Scenario: Edits are broadcast to viewers of a shared instance
* Given an instance shared between users A and B, both viewing it
* When user A checks off an item
* Then the system sends the change to user B
* And user B's view shows the item checked off without a manual refresh

## Scenario: Concurrent edits converge with per-item last-write-wins
* Given an instance shared between users A and B
* When both check off or edit the same item at the same time
* Then both clients end up with the same final state for that item
* And the system does not require conflict-free editing

## Scenario: Sync does not block on conflicts
* Given a shared instance with conflicting offline changes
* When the changes are synchronized
* Then the system applies last-write-wins per item
* And neither user is blocked or shown an error for the conflict
