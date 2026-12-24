`@id:SYS-007` `@upstream:REQ-009`
# Feature: Offline-first client with sync

The client is an installable PWA with a local store that is the source of truth while offline.
Local changes are queued and synchronized with the server when connectivity returns.

## Scenario: App is installable as a PWA
* Given the app is served over the web
* When the user installs it from the browser
* Then it runs as a standalone app on the device

## Scenario: Local store serves reads and writes while offline
* Given the client is offline
* When the user views templates, creates an instance, and checks off items
* Then all of these are served from the local store
* And the changes are queued for synchronization

## Scenario: Queued changes sync when back online
* Given the client has queued changes from an offline session
* When connectivity returns
* Then the client sends the queued changes to the server
* And the local store and the server are consistent afterwards
