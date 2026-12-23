# Multi-Site Enterprise Network Integration

## Integration Scope

This was a group project involving four branch networks. The Kuala Lumpur, Penang, and Malacca LAN configurations were initially implemented by teammates, while I was responsible for implementing the Johor Bahru branch.

I was independently responsible for integrating all four branches into the final hub-and-spoke enterprise topology. This included WAN integration, OSPF routing verification, end-to-end connectivity testing, and diagnosing and resolving configuration faults across the existing branch networks.

## Pre-Integration Branch Verification

Before connecting the branches to the enterprise WAN, the existing configurations of Penang, Malacca, and Kuala Lumpur HQ were reviewed to confirm that their local networks were operational. Verification included VLAN and trunk configurations, OSPF routing, Layer 2 security features, and branch-specific implementations such as HSRP and EtherChannel.

| Branch       | Verification performed                                                      | Result   |
| ------------ | --------------------------------------------------------------------------- | -------- |
| Penang       | VLANs, trunks, OSPF, DHCP Snooping, WLC management connectivity             | Verified |
| Malacca      | VLANs, trunks, router-on-a-stick, OSPF, DHCP relay, inter-VLAN connectivity | Verified |
| Kuala Lumpur | VLANs, HSRP, EtherChannel, local client connectivity                        | Verified |

### Penang Branch

#### OSPF Verification

The `show ip protocols` output on `PEN-R1` confirmed that OSPF Process 1 was configured with Router ID `2.2.2.2`. The relevant Penang networks were included in OSPF, and the router was prepared to establish a routing adjacency with Kuala Lumpur HQ after WAN integration.

![pen-r1-ospf-protocol-verification.png](../images/routing/pen-r1-ospf-protocol-verification.png)
#### DHCP Snooping Verification

The `show ip dhcp snooping` output on `PEN-SW1` confirmed that DHCP Snooping was enabled for VLANs 210, 220, and 230. The uplink interfaces were configured as trusted, while the client-facing interface remained untrusted to help prevent unauthorized DHCP server responses.

![pen-sw1-dhcp-snooping-verification.png](../images/dhcp/pen-sw1-dhcp-snooping-verification.png)
___
### Malacca Branch

#### OSPF Verification

The `show ip protocols` output on `MEL-R1` confirmed that OSPF Process 1 was configured with Router ID `3.3.3.3`. The Malacca VLAN networks and WAN subnet were included in the routing configuration, preparing the branch for route exchange with Kuala Lumpur HQ.

![mel-r1-ospf-protocol-verification.png](../images/routing/mel-r1-ospf-protocol-verification.png)

#### Trunk Verification

The `show interfaces trunk` output on `MEL-SW1` confirmed that `Fa0/1` was operating as an 802.1Q trunk with native VLAN 999. VLANs 310, 320, 390, and 999 were allowed and forwarding across the trunk.

![mel-sw1-trunk-verification.png](../images/configuration/mel-sw1-trunk-verification.png)

#### Inter-VLAN Connectivity Verification

Ping tests from the Development PC successfully reached `10.30.0.1` and `10.30.0.65`, confirming connectivity to the local gateway and successful routing to another VLAN's gateway through the router-on-a-stick configuration.

![mel-development-pc-inter-vlan-ping.png](../images/connectivity/mel-development-pc-inter-vlan-ping.png)
___
### Kuala Lumpur Branch

#### HSRP and EtherChannel Verification

The `show standby brief` output on `KL-L3SW1` confirmed that HSRP was configured for the headquarters VLANs, providing virtual default gateways and gateway redundancy between the Layer 3 switches. The `show etherchannel summary` output also confirmed that Port-channel 1 was operational, with its member interfaces bundled using LACP.

![kl-l3sw1-hsrp-etherchannel-verification.png](../images/configuration/kl-l3sw1-hsrp-etherchannel-verification.png)

#### Local Connectivity Verification

Ping tests from the Design PC successfully reached its HSRP virtual gateway (`10.10.0.1`) and the Management VLAN gateway (`10.10.0.65`). This verified local gateway connectivity and inter-VLAN routing within Kuala Lumpur HQ.

![kl-design-pc-inter-vlan-ping.png](../images/connectivity/kl-design-pc-inter-vlan-ping.png)
___
## WAN Integration with Kuala Lumpur HQ

The Penang, Malacca, and Johor Bahru branches were connected to Kuala Lumpur HQ using a hub-and-spoke WAN topology. Each branch was assigned a dedicated point-to-point serial connection with a `/30` subnet, while OSPF Area 0 was used to exchange routing information between the branches and headquarters.

Serial interface modules were installed where required, and the previously configured Ethernet WAN connections were replaced with serial links. The existing branch LAN configurations were retained.

|WAN Link|Network|KL Address|Branch Address|
|---|---|---|---|
|KL ↔ Penang|`203.0.113.0/30`|`203.0.113.1`|`203.0.113.2`|
|KL ↔ Malacca|`203.0.113.4/30`|`203.0.113.5`|`203.0.113.6`|
|KL ↔ JB|`203.0.113.8/30`|`203.0.113.9`|`203.0.113.10`|
___
### Johor Bahru WAN Integration

The Johor Bahru router (`JB-R1`) was connected to `KL-R1` through the `203.0.113.8/30` serial WAN subnet. The Kuala Lumpur interface was assigned `203.0.113.9`, while the Johor Bahru interface used `203.0.113.10`. The serial interface was enabled and included in OSPF Area 0 to support dynamic routing between the two locations.

![kl-r1-jb-serial-wan-configuration.png](../images/routing/kl-r1-jb-serial-wan-configuration.png)

Following the WAN configuration, OSPF neighbor and routing information was checked on `KL-R1`. The output confirmed that the Johor Bahru router had established a `FULL` OSPF adjacency and that remote network routes were being learned.

![kl-r1-jb-ospf-neighbor-routes.png](../images/routing/kl-r1-jb-ospf-neighbor-routes.png)
___
### Penang WAN Integration

The Penang router (`PEN-R1`) was connected to Kuala Lumpur HQ using the `203.0.113.0/30` serial WAN subnet. The Penang interface was assigned `203.0.113.2`, while `KL-R1` used `203.0.113.1`. The previous Ethernet WAN configuration was replaced with the serial connection, and the interface was included in OSPF Area 0.

![pen-r1-serial-wan-configuration.png](../images/routing/pen-r1-serial-wan-configuration.png)

OSPF neighbor verification on `KL-R1` confirmed that the Penang router had established a `FULL` adjacency. This allowed routing information to be exchanged between the Penang network and the other connected locations.

![kl-r1-pen-ospf-neighbor-verification.png](../images/routing/kl-r1-pen-ospf-neighbor-verification.png)
___
### Malacca WAN Integration

The Malacca router (`MEL-R1`) was connected to `KL-R1` using the `203.0.113.4/30` serial WAN subnet. The Kuala Lumpur interface was assigned `203.0.113.5`, while Malacca used `203.0.113.6`. The serial interfaces were configured and enabled, with OSPF Area 0 used for dynamic routing.

**KL-R1 serial interface configuration**

![kl-r1-mel-serial-wan-configuration.png](../images/routing/kl-r1-mel-serial-wan-configuration.png)

**MEL-R1 serial interface configuration**

![mel-r1-serial-wan-configuration.png](../images/routing/mel-r1-serial-wan-configuration.png)

Following the configuration, a ping test from `KL-R1` to `203.0.113.6` was successful. The OSPF neighbor output also confirmed that `MEL-R1` had established a `FULL` adjacency with Kuala Lumpur HQ.

![kl-r1-mel-wan-ping-ospf-verification.png](../images/routing/kl-r1-mel-wan-ping-ospf-verification.png)
___
### Final OSPF Routing Verification

After connecting all three branches, OSPF was verified on `KL-R1` to confirm successful neighbor adjacencies and route exchange across the integrated network.

The `show ip ospf neighbor` output confirmed that `KL-R1` had established adjacencies with the headquarters Layer 3 switch and all three branch routers. All neighbors were in the `FULL` state, indicating successful OSPF adjacency formation.

![kl-r1-ospf-neighbor-verification.png](../images/routing/kl-r1-ospf-neighbor-verification.png)

The `show ip route ospf` output showed OSPF-learned routes for the individual subnets within the Penang (`10.20.0.0/16`), Malacca (`10.30.0.0/16`), and Johor Bahru (`10.40.0.0/16`) address blocks. These routes were reachable through their respective serial WAN interfaces.

![kl-r1-final-ospf-routing-table.png](../images/routing/kl-r1-final-ospf-routing-table.png)

These results confirmed that OSPF adjacencies were established and routing information was successfully exchanged across the hub-and-spoke WAN topology.
___
## Centralized DHCP Configuration

The centralized DHCP server located in the Johor Bahru server farm was configured to provide IP addresses to the required client and infrastructure VLANs across all four locations. The final configuration included DHCP pools for Kuala Lumpur, Penang, Malacca, and Johor Bahru.

The complete DHCP pool table below summarizes the default gateways, starting IP addresses, prefix lengths, and maximum number of addresses available in each pool.

| Branch  | Pool              | Gateway       | Start IP      | Prefix Length | Max. Users | Verified |
| ------- | ----------------- | ------------- | ------------- | ------------- | ---------- | -------- |
| KL      | `KL-DESIGN`       | `10.10.0.1`   | `10.10.0.10`  | `/26`         | 53         | ✓        |
| KL      | `KL-HR`           | `10.10.0.97`  | `10.10.0.106` | `/27`         | 21         | ✓        |
| KL      | `KL-MANAGEMENT`   | `10.10.0.65`  | `10.10.0.74`  | `/27`         | 21         | ✓        |
| Malacca | `MEL-DEVELOPMENT` | `10.30.0.1`   | `10.30.0.10`  | `/26`         | 53         | ✓        |
| Malacca | `MEL-MANAGEMENT`  | `10.30.0.65`  | `10.30.0.74`  | `/27`         | 21         | ✓        |
| Penang  | `PEN-DELIVERY`    | `10.20.0.97`  | `10.20.0.106` | `/27`         | 21         | ✓        |
| Penang  | `PEN-RND`         | `10.20.0.1`   | `10.20.0.10`  | `/26`         | 53         | ✓        |
| Penang  | `PEN-FINANCE`     | `10.20.0.65`  | `10.20.0.74`  | `/27`         | 21         | ✓        |
| Penang  | `PEN-INFRA`       | `10.20.0.129` | `10.20.0.135` | `/28`         | 3          | ✓        |
| JB      | `JB-INFRA`        | `10.40.0.129` | `10.40.0.135` | `/28`         | 3          | ✓        |
| JB      | `JB-WLAN`         | `10.40.0.65`  | `10.40.0.74`  | `/26`         | 53         | ✓        |
| JB      | `JB-IT`           | `10.40.0.1`   | `10.40.0.10`  | `/26`         | 53         | ✓        |

![centralized-dhcp-final-pools.png](../images/dhcp/centralized-dhcp-final-pools.png)
___
## Final Integration Testing

Following WAN integration, end-to-end testing was performed across all four locations to verify interbranch connectivity and access to centralized network services. The tests included DHCP address allocation, DNS resolution, web server access, and communication between devices on different branch networks.

Several configuration issues were identified during testing and resolved before the final connectivity checks were completed.

### Johor Bahru - Connectivity and Web Services

Testing was performed from `JB-IT-PC2` to verify connectivity to local and centralized network services. Ping tests to the Johor Bahru gateway and server farm addresses were successful, confirming that the client could reach the required network destinations.

![jb-it-pc2-server-farm-ping.png](../images/connectivity/jb-it-pc2-server-farm-ping.png)

The client also successfully accessed `www.sre.local`, which resolved to the centralized web server at `198.51.100.4`. This confirmed that DNS resolution and HTTP access were functioning.

![jb-it-pc2-web-server-access.png](../images/connectivity/jb-it-pc2-web-server-access.png)
___
### Penang - DHCP and Wireless Connectivity

During integration testing, `PEN-AP1` initially failed to obtain an IP address from the centralized DHCP server. Inspection of `PEN-R1` revealed that the DHCP relay configuration was missing from the VLAN 290 subinterface.

![pen-r1-missing-dhcp-relay.png](../images/dhcp/pen-r1-missing-dhcp-relay.png)

The issue was resolved by configuring `ip helper-address 198.51.100.5` on the affected subinterface. This allowed DHCP requests from the Penang infrastructure network to be forwarded to the centralized DHCP server in Johor Bahru.

![pen-r1-dhcp-relay-configuration.png](../images/dhcp/pen-r1-dhcp-relay-configuration.png)

After the correction, `PEN-AP1` successfully obtained an IP address through DHCP, confirming that the relay configuration was functioning.

![pen-ap1-dhcp-address-assignment.png](../images/dhcp/pen-ap1-dhcp-address-assignment.png)

DHCP pools were also configured on the centralized server for Penang's Delivery, Research and Development (R&D), Finance, and infrastructure networks.

![jb-dhcp-server-penang-pools.png](../images/dhcp/jb-dhcp-server-penang-pools.png)

Further testing from a Penang wireless laptop confirmed successful access to `www.sre.local` and connectivity to devices in other branches.

![pen-rnd-laptop-web-server-access.png](../images/wireless/pen-rnd-laptop-web-server-access.png)

![pen-delivery-laptop-cross-branch-ping.png](../images/connectivity/pen-delivery-laptop-cross-branch-ping.png)
___
### Malacca - DHCP and Port Security Troubleshooting

During Malacca integration testing, the client PCs initially failed to obtain IP addresses through DHCP. Although the centralized DHCP server was reachable from the router, the affected clients were unable to communicate normally through their access switch ports.

![mel-admin-pc-dhcp-failure.png](../images/dhcp/mel-admin-pc-dhcp-failure.png)

Inspection of `MEL-SW1` identified Port Security configurations containing previously learned sticky MAC addresses.

![mel-sw1-sticky-mac-configuration.png](../images/configuration/mel-sw1-sticky-mac-configuration.png)

Further verification showed that the affected access interfaces had entered the `err-disabled` state following Port Security violations. This prevented the connected PCs from forwarding traffic, including DHCP requests.

![mel-sw1-port-security-violation.png](../images/configuration/mel-sw1-port-security-violation.png)

The issue was resolved by removing the stale sticky MAC address entries and recovering the affected interfaces from the err-disabled state.

![mel-sw1-port-security-recovery.png](../images/configuration/mel-sw1-port-security-recovery.png)

After the correction, the Development PC successfully obtained its IP address from the centralized DHCP server.

![mel-development-pc-dhcp-success.png](../images/dhcp/mel-development-pc-dhcp-success.png)

Additional ping tests confirmed that Malacca clients could communicate with their VLAN gateways and reach the centralized server farm in Johor Bahru.

![mel-management-pc-server-farm-ping.png](../images/connectivity/mel-management-pc-server-farm-ping.png)
___

### Kuala Lumpur - DHCP and Routing Troubleshooting

After the Kuala Lumpur DHCP pools were configured, the headquarters clients successfully obtained IP addresses from the centralized DHCP server.

![kl-design-pc-dhcp-success.png](../images/dhcp/kl-design-pc-dhcp-success.png)

However, subsequent connectivity testing revealed that the Design PC could reach its local gateway but could not reach the Johor Bahru server farm.

![kl-design-pc-cross-branch-ping-failure.png](../images/connectivity/kl-design-pc-cross-branch-ping-failure.png)

Inspection of `KL-L3SW2` showed that its routing table contained only the directly connected headquarters VLAN networks. No default route or learned route was available for forwarding traffic toward the remote branches.

![kl-l3sw2-missing-default-route.png](../images/routing/kl-l3sw2-missing-default-route.png)

To resolve the issue, a static default route was configured on `KL-L3SW2`, using `10.10.0.130` as the next-hop address toward `KL-L3SW1`.

The configured route was:
~~~
ip route 0.0.0.0 0.0.0.0 10.10.0.130
~~~

![kl-l3sw2-static-default-route-configuration.png](../images/routing/kl-l3sw2-static-default-route-configuration.png)

Following the correction, the KL Design PC successfully reached the centralized DNS and web servers in Johor Bahru. A traceroute also confirmed that traffic could traverse the headquarters network and the WAN to reach the remote server farm.

![kl-design-pc-server-farm-ping-traceroute.png](../images/connectivity/kl-design-pc-server-farm-ping-traceroute.png)
___
## Final Integration Summary

The final tests confirmed that the four branches could communicate through the integrated WAN and access the centralized services hosted in Johor Bahru. DHCP allocation, DNS resolution, HTTP access, and interbranch connectivity were successfully verified.

Three significant issues were resolved during integration: the missing DHCP relay configuration in Penang, stale Port Security MAC addresses in Malacca, and the missing default route on Kuala Lumpur's second Layer 3 switch.

These corrections restored the affected network services while preserving the intended routing, switching, and security configurations.
