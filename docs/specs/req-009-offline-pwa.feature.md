@id:REQ-009
@upstream:external
Feature: Web-based, installable, offline-first app
  The app is web-based and installable as a PWA. Core flows work fully
  offline — packing lists are used exactly when connectivity is unreliable —
  and local changes sync once connectivity returns.

  Scenario: App is web-based and installable as a PWA
    Given I open the app in a browser
    Then it can be installed as a PWA on my device

  Scenario: Core flows work offline
    Given I am offline
    When I view templates, instantiate a chore, and check off items
    Then all of these work without a network connection

  Scenario: Local changes sync when back online
    Given I made changes while offline
    When connectivity returns
    Then the changes are synchronized with the server
