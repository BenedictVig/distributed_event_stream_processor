# Architecture

- Kafka Producer sends events to 'events' topic.
- Stream Processor consumes and filters events.
- Matching events routed to sinks (log, DB, HTTP).
