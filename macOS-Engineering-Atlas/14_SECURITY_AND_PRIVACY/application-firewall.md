# `security.application-firewall` — Application Firewall

## Purpose / الغرض

The built-in macOS application firewall controls incoming network connection acceptance for apps and services. It is not a complete endpoint firewall, a router firewall, a packet-inspection benchmark or proof that outbound connections are blocked.

## User-facing configuration

The Mac guide describes:
- Global Firewall on/off.
- Block all incoming connections, with essential service exceptions.
- Per-app or per-service allow/deny entries.
- An alert for an app that attempts an inbound connection without an existing rule.
- Special handling for some built-in, system, automatically launched or digitally signed software; therefore, the visible app list is not necessarily a complete inventory of every allowed process.

Enabling File Sharing or another sharing service may open a specific listening port. The visible firewall state and the service's actual bound sockets must be tested separately.

## Interaction contract

A proposed rule is not active until the settings operation is confirmed. The model should retain app identity, signing identity, rule decision, direction, service, protocol, port, network profile and effective state separately. A renamed or replaced application must not inherit an allow rule based only on its display name.

Never silently allow unknown inbound connections. Dismissal of the prompt is not acceptance. Revocation should affect future inbound connections while not claiming to terminate existing sessions unless separately verified.

## Linux translation boundary

Fedora may use firewalld/nftables depending on the live host configuration. No target host was inspected here. A future adapter must identify its active backend, zone, interface and policy before proposing changes. Do not write firewall rules, expose ports, scan networks or modify the user's machine as part of this documentation task.

**Acceptance:** OPEN. No 26B131 packet-level test, firewall dialog capture or Fedora host probe has been performed.
