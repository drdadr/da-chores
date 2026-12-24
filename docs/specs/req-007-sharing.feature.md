`@id:REQ-007` `@upstream:external`
# Feature: Sharing templates and instances with other users

Templates and instances are private by default and can be shared with other users,
e.g. so a family can pack together.

## Scenario: Share a template with another user
* Given I own a template
* When I share it with another user
* Then that user can view, use, and edit the template

## Scenario: Share an instance with other users
* Given I own an instance
* When I share it with another user
* Then that user can open the instance and see and edit its items

## Scenario: Sharing grants edit access by default
* Given I share a template or an instance with another user
* Then that user can edit it without any further action from me
* And read-only or use-only permissions may be introduced later

## Scenario: Content is private unless shared
* Given a template or instance I own
* Then no other user can see it unless I explicitly share it
