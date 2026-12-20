---
description: make mediawiki plantuml diagram
agent: plantuml
---

## TASK:

respond with plantuml diagram(s) code snippet(s).

## Requirements

- 1 code snippet per diagram
- when possible, use "bluegray" theme
- this uml will be rendered by the "Diagrams" MediaWiki extension on a live MediaWiki instance
  - therefore, respond with a code block with plantuml code wrapped between <uml></uml>
  - be self-contained or use [stlib](https://plantuml.com/stdlib): PlantUML runs in its SANDBOX security profile: !include of local files and URLs is disabled.
- - escape literal HTML/double brackets with `~`, the PlantUML escape character.
  - e.g., write `~<b>Hello World~</b>` to render literal `<b>Hello World</b>`, `~[[Wiki Home]]` to render literal `[[Wiki Home]]`
- comments begin with `\n'`: always start on a newline, no trailing comments
  - good

    ```
    'Parsoid
    participant "Parsoid Serializer" as Serializer
    ```
  - bad: cause rendertime error

    ```
    participant "Parsoid Serializer" as Serializer 'parsoid
    ```

- example

```
<uml>
@startuml
!theme bluegray
node "Server" {
  [Web] --> [App]
}
node "Database" {
  database "Postgres" as pg
}
[App] --> pg
@enduml
</uml>
```
## TOPICS

$ARGUMENTS
