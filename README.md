# Multi-Site Enterprise Network Design & Implementation

A multi-site enterprise network designed and implemented using **Cisco Packet Tracer** as a group project. The project connects four locations - Kuala Lumpur HQ, Penang, Malacca, and Johor Bahru - through a hub-and-spoke WAN architecture.

[![Full Enterprise Network Topology](images/topology/enterprise-network-overview.png)](images/topology/enterprise-network-overview.png)

*Four-site enterprise network using a hub-and-spoke WAN architecture, with Kuala Lumpur HQ acting as the central hub.*

## Project Overview

The network provides interconnected branch infrastructure with VLAN segmentation, inter-VLAN routing, dynamic routing, centralized network services, and wireless connectivity.

Kuala Lumpur HQ acts as the central WAN hub, connecting the three branch locations through dedicated point-to-point serial links. OSPF Area 0 provides dynamic route exchange across the enterprise network.

A centralized Server Farm hosted at the Johor Bahru branch provides DHCP, DNS, FTP, and Web services to the connected locations.

## Network Architecture

**WAN and Routing**
- Hub-and-spoke topology with Kuala Lumpur HQ as the central hub.
- Dedicated point-to-point serial WAN connections using `/30` subnets.
- OSPF Process 1 in Area 0 for dynamic routing between branches.
- Inter-VLAN routing using multilayer switching and router-on-a-stick, depending on the branch design.

**Network Services**
- Centralized DHCP address allocation across the four locations.
- DHCP relay for forwarding client requests to the centralized DHCP server.
- DNS resolution for `www.sre.local`.
- FTP and HTTP/HTTPS services hosted in the Johor Bahru Server Farm.

**Wireless Networking**
- Wireless LAN Controller (WLC) and lightweight Access Point (AP).
- WPA2-PSK with AES encryption.
- Separate wireless client and infrastructure management VLANs.

**Network Security**
- DHCP Snooping on selected client and infrastructure VLANs.
- Dynamic ARP Inspection (DAI) on the Johor Bahru IT VLAN (VLAN 410).
- PortFast and BPDU Guard on designated end-device ports.
- Unused switch port shutdown and VLAN isolation.
- Explicit trunk configuration and DTP negotiation disabled.
- Port Security on designated branch access ports.

## Johor Bahru Branch Implementation

The Johor Bahru branch uses a Cisco 3560 multilayer switch for inter-VLAN routing and a Cisco 2911 router for WAN connectivity.

| VLAN | Name | Network |
|---|---|---|
| 410 | IT | `10.40.0.0/26` |
| 420 | WLAN | `10.40.0.64/26` |
| 480 | Server Farm | `198.51.100.0/28` |
| 490 | Infrastructure Management | `10.40.0.128/28` |
| 999 | Native / Unused | Native VLAN for standard switch trunks |

The Server Farm contains the following services:

| Server | IP Address | Service |
|---|---|---|
| DNS | `198.51.100.2` | DNS |
| FTP | `198.51.100.3` | FTP |
| Web | `198.51.100.4` | HTTP / HTTPS |
| DHCP | `198.51.100.5` | DHCP |

## Technologies and Protocols Used Across the Project

- Cisco Packet Tracer
- VLANs and IEEE 802.1Q trunking
- VLSM and IPv4 subnetting
- Inter-VLAN routing and SVIs
- OSPF
- DHCP and DHCP relay
- DNS, FTP, HTTP and HTTPS
- HSRP and EtherChannel (LACP)
- Wireless LAN Controller and lightweight AP
- DHCP Snooping and Dynamic ARP Inspection
- PortFast and BPDU Guard

## Verification and Testing

The project includes documented configuration and connectivity verification, including:

- VLAN and trunk operation.
- Inter-VLAN connectivity.
- OSPF neighbor adjacencies and route exchange.
- DHCP address allocation across branches.
- DNS resolution and web server access.
- FTP connectivity.
- Wireless client association and DHCP allocation.
- Interbranch connectivity and centralized service access.

**Simulation limitation:** The DAI configuration was verified, but the negative ARP inspection test did not demonstrate packet drops in Packet Tracer. The documentation records this limitation rather than claiming a successful rejection test.

## Integration Troubleshooting

During integration and end-to-end testing, several configuration faults
were identified and resolved:

- **Penang:** Corrected a missing DHCP relay configuration that prevented
  infrastructure devices from obtaining addresses from the centralized
  DHCP server.
- **Malacca:** Diagnosed stale sticky MAC address entries that caused
  Port Security violations and access ports to enter the err-disabled state.
- **Kuala Lumpur:** Identified and corrected a missing default route on
  `KL-L3SW2`, restoring connectivity to remote branches and centralized services.

## Repository Contents

```text
enterprise-network-packet-tracer/
├── README.md
├── .gitignore
├── docs/
│   ├── johor-bahru-branch.md
│   └── network-integration.md
├── images/
│   ├── configuration/
│   ├── connectivity/
│   ├── dhcp/
│   ├── routing/
│   ├── topology/
│   └── wireless/
├── packet-tracer/
│   └── combinedNetwork.pkt
└── scripts/
    └── check_network_project_images.py
```

## Project Files and Documentation

- [Packet Tracer Network Simulation](packet-tracer/combinedNetwork.pkt)
- [Johor Bahru Branch Documentation](docs/johor-bahru-branch.md)
- [Network Integration Documentation](docs/network-integration.md)

## Running the Simulation

1. Download or clone this repository.
2. Open `packet-tracer/combinedNetwork.pkt` using Cisco Packet Tracer.
3. Explore the network topology and device configurations.
4. Refer to the documentation for implementation details and verification results.

## Addressing Note

The Server Farm uses `198.51.100.0/28`, while the WAN links use subnets from `203.0.113.0/24`. These are TEST-NET address ranges reserved for documentation and examples. They are used only within this Packet Tracer simulation and are not intended for public network deployment.

## Individual Contribution

This was a group project. My primary implementation responsibility was the **Johor Bahru branch**, including VLAN segmentation, inter-VLAN routing, centralized network services, wireless connectivity, Layer 2 security configurations, and technical documentation.

I was also **solely responsible for integrating all four branch networks** (Kuala Lumpur HQ, Penang, Malacca, and Johor Bahru) into the final enterprise topology. This involved integrating the existing branch configurations, diagnosing and resolving cross-branch configuration faults, and verifying OSPF adjacencies and route exchange, centralized DHCP allocation, and end-to-end connectivity to shared network services.

The Kuala Lumpur, Penang, and Malacca branch networks were initially implemented by my teammates.
