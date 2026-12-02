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

## G27-24 — Security and privacy evidence

- `g27-24.firewall-inbound`: The built-in application firewall controls inbound connection access by app/service. It is not a blanket claim about outbound filtering or a replacement for router/network policy. **Sources:** [g27-24.firewall-guide-27](https://support.apple.com/en-gb/guide/mac-help/mh34041/27/mac/27) · [g27-24.firewall-settings-27](https://support.apple.com/en-gb/guide/mac-help/-mh11783/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.firewall-exceptions`: Sharing services and some system or signed applications can have distinct firewall treatment; users can define per-app allow/deny rules and block all non-essential incoming connections. **Sources:** [g27-24.firewall-guide-27](https://support.apple.com/en-gb/guide/mac-help/mh34041/27/mac/27) · [g27-24.firewall-settings-27](https://support.apple.com/en-gb/guide/mac-help/-mh11783/27/mac/27) · [g27-24.firewall-platform-security](https://support.apple.com/en-ae/guide/security/seca0e83763f/web) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured
- `g27-24.firewall-not-agent`: Firewall controls incoming connection acceptance and application exceptions; a visual firewall toggle is not evidence that a Linux host or a network edge is protected. **Sources:** [g27-24.firewall-guide-27](https://support.apple.com/en-gb/guide/mac-help/mh34041/27/mac/27) · [g27-24.firewall-settings-27](https://support.apple.com/en-gb/guide/mac-help/-mh11783/27/mac/27) **Scope:** 27.2.1 / 26B131 documentation; runtime not captured

[Full specification](../G27_24_SECURITY_AND_PRIVACY.md) · [Machine-readable contracts and 53 fixtures](../23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json). Acceptance remains OPEN.
