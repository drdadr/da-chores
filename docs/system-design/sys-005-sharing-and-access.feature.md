`@id:SYS-005` `@upstream:REQ-007`
# Feature: Sharing and access control

The system stores templates and instances per owner and treats them as private by default.
Sharing grants the other user view, use, and edit access.
All access checks are enforced by the server, not only by the UI.

## Scenario: Content is private by default
* Given a template owned by user A
* When user B tries to open it without being shared
* Then the server denies access

## Scenario: Sharing grants edit access
* Given an instance owned by user A
* When user A shares it with user B
* Then user B can open, view, and edit the instance
* And user B can instantiate new chores from a shared template

## Scenario: Access is enforced server-side
* Given a template shared with user B
* When user B's client requests the template directly
* Then the server returns it only because the share exists
* And requests from any other user are denied
