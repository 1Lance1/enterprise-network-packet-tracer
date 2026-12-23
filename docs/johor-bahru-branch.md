# Johor Bahru Branch Overview
The Johor Bahru (JB) branch represents the IT Department and Server Farm section of the enterprise network. The branch provides:

* Wired connectivity for the IT Department
* Wireless connectivity through a Wireless LAN Controller (WLC) and Access Point (AP)
* Centralized network services through the Server Farm, including DHCP, DNS, FTP, and Web Services.

VLANs and Variable Length Subnet Masking (VLSM) are used to segment the IT, wireless, infrastructure management, and Server Farm networks. Inter-VLAN routing is handled by a multilayer distribution switch, while the JB router provides connectivity to the KL HQ branch and the other branches through OSPF.

For Layer 2 security, the JB branch primarily implements Dynamic ARP Inspection (DAI) to mitigate ARP spoofing attacks. DHCP snooping is also configured to support DAI, while PortFast and BPDU Guard are used on appropriate end device ports. Additional switch hardening includes manually configured port modes, disabling Dynamic Trunking Protocol (DTP) where applicable, and shutting down unused ports.

The objective of the JB implementation is to provide a functional and secure branch network where wired and wireless clients can automatically obtain IP configurations through DHCP, communicate across VLANs, access centralized network services, and connect to the other branches through the enterprise WAN.

## Johor Bahru Branch Topology

![Johor Bahru Branch Topology](../images/topology/jb_basic_topology_after_cabling.png)
___
## Device Selection and Topology
The required devices were selected and arranged to form the initial JB branch topology. These include a router and switches for wired connectivity and routing, a WLC and lightweight AP for wireless connectivity, and four servers providing centralized network services. The table below summarizes each device and its role.

| Device       | Packet Tracer device             | Purpose                              |
| ------------ | -------------------------------- | ------------------------------------ |
| `JB-R1`      | Cisco **2911** router            | WAN connection to KL / OSPF          |
| `JB-DSW1`    | Cisco **3560** multilayer switch | SVIs, inter-VLAN routing, DHCP relay |
| `JB-ASW1`    | Cisco **2960**                   | IT access switch                     |
| `JB-SRV-SW1` | Cisco **2960**                   | Server Farm switch                   |
| `JB-WLC1`    | **WLC-2504**                     | Wireless LAN Controller              |
| `JB-AP1`     | Lightweight AP - **LAP-PT**      | Wireless access                      |
| `DNS`        | Server-PT                        | `198.51.100.2`                       |
| `FTP`        | Server-PT                        | `198.51.100.3`                       |
| `WEB`        | Server-PT                        | `198.51.100.4`                       |
| `DHCP`       | Server-PT                        | `198.51.100.5`                       |
| `JB-PC1-3`   | 3 x PC-PT                        | Wired IT clients (VLAN 410)          |
| `JB-LP1-3`   | 3 x Laptop-PT                    | Wireless clients (VLAN 420)          |
![jb_basic_topology_before_cabling.png](../images/topology/jb_basic_topology_before_cabling.png)
___
## Physical Cabling and Connections
After placing the required devices, the physical connections between them were configured. The distribution switch acts as the central connection point for the JB branch. It connects the router, access switch, Server Farm switch, and WLC. The table below shows the interfaces used for each connection.

| Device A       | Interface | Device B       | Interface | Purpose                      |
| -------------- | --------- | -------------- | --------- | ---------------------------- |
| **JB-R1**      | `Gi0/0`   | **JB-DSW1**    | `Fa0/24`  | Router ↔ distribution uplink |
| **JB-DSW1**    | `Gi0/1`   | **JB-ASW1**    | `Gi0/1`   | IT/WLAN trunk                |
| **JB-DSW1**    | `Gi0/2`   | **JB-SRV-SW1** | `Gi0/2`   | Server Farm uplink           |
| **JB-ASW1**    | `Fa0/1`   | **JB-PC1**     | `Fa0`     | IT client                    |
| **JB-ASW1**    | `Fa0/2`   | **JB-PC2**     | `Fa0`     | IT client                    |
| **JB-ASW1**    | `Fa0/3`   | **JB-PC3**     | `Fa0`     | IT client                    |
| **JB-ASW1**    | `Fa0/10`  | **JB-AP1**     | `Gig0`    | Lightweight AP               |
| **JB-SRV-SW1** | `Fa0/1`   | **DNS**        | `Fa0`     | DNS Server                   |
| **JB-SRV-SW1** | `Fa0/2`   | **FTP**        | `Fa0`     | FTP Server                   |
| **JB-SRV-SW1** | `Fa0/3`   | **WEB**        | `Fa0`     | Web Server                   |
| **JB-SRV-SW1** | `Fa0/4`   | **DHCP**       | `Fa0`     | DHCP Server                  |
| **JB-DSW1**    | `Fa0/23`  | **JB-WLC1**    | `Gig1`    | WLC network connection       |

The WAN connection between `JB-R1` and `KL-R1` is established through a serial link during branch integration. The link uses the `203.0.113.8/30` subnet, with `203.0.113.10` assigned to JB and `203.0.113.9` assigned to KL.
___
## Layer 3 Design and Addressing
The JB branch uses `JB-DSW1` as the main Layer 3 device for the local networks. The multilayer switch provides the default gateways and performs inter-VLAN routing for the IT, WLAN, Server Farm, and infrastructure networks. `JB-R1` is responsible for routing traffic between the JB branch and the rest of the network through OSPF. The JB branch uses the `10.40.0.0/16` address block for its IT, WLAN, infrastructure management, and internal routed transit networks, which are subdivided using VLSM. The Server Farm uses a separate `198.51.100.0/28` TEST-NET subnet for this Packet Tracer simulation.

| Network                                    | Gateway on JB-DSW1 |
| ------------------------------------------ | ------------------ |
| VLAN 410 IT - `10.40.0.0/26`               | `10.40.0.1`        |
| VLAN 420 WLAN - `10.40.0.64/26`            | `10.40.0.65`       |
| VLAN 480 Server Farm - `198.51.100.0/28`   | `198.51.100.1`     |
| VLAN 490 Infrastructure - `10.40.0.128/28` | `10.40.0.129`      |

VLSM is used to allocate different-sized subnets based on the addressing requirements of each network. VLANs 410 and 420 use `/26` subnets, providing 62 usable host addresses each. The smaller Server Farm and infrastructure networks use `/28` subnets, providing 14 usable host addresses each. This allows IP address space to be allocated more efficiently based on the expected number of devices.

The client and infrastructure VLANs use the Johor Bahru allocation of `10.40.0.0/16`. The Server Farm subnet, `198.51.100.0/28`, and the JB–KL WAN subnet, `203.0.113.8/30`, use TEST-NET address ranges reserved for documentation and examples. These ranges are used only within this Packet Tracer simulation and should not be used on public networks.
### Server Farm Addressing

The Server Farm uses static IP addresses because these services need to remain reachable at consistent addresses.

| Server | IP Address        | Default Gateway |
| ------ | ----------------- | --------------- |
| DNS    | `198.51.100.2/28` | `198.51.100.1`  |
| FTP    | `198.51.100.3/28` | `198.51.100.1`  |
| Web    | `198.51.100.4/28` | `198.51.100.1`  |
| DHCP   | `198.51.100.5/28` | `198.51.100.1`  |
___
## Basic Device Configuration
Before configuring the network services, I configured the basic settings for the JB router and switches. This included device hostnames, console and enable authentication, SSH remote access, password encryption, and an MOTD banner.

The following code block shows the basic configuration applied to `JB-R1`. The same configuration was applied to `JB-DSW1`, `JB-ASW1`, and `JB-SRV-SW1`, with the hostname changed appropriately for each device.

JB-R1
~~~
en
conf t

hostname JB-R1
no ip domain-lookup

enable secret rokunana123

line console 0
password rokunana
login
exit

service password-encryption
banner motd #Only Authorized Access is Allowed!#

ip domain-name sre.local
username admin secret rokunana

crypto key generate rsa
1024

line vty 0 15
login local
transport input ssh
exit

copy run start
~~~
___
## VLAN Configuration
VLANs are used to logically separate the different networks within the JB branch. Each switch only requires the VLANs that are used locally or need to be carried across its trunk connections. VLAN 999 is reserved as the unused/native VLAN for the standard switch trunks.

| VLAN | Name          | Purpose                          |
| ---- | ------------- | -------------------------------- |
| 410  | IT            | Wired IT clients                 |
| 420  | WLAN          | Wireless clients                 |
| 480  | SERVER-FARM   | Centralized servers              |
| 490  | INFRA-MGMT    | WLC/AP infrastructure management |
| 999  | NATIVE-UNUSED | Native/unused VLAN               |

Only the VLANs required by each switch are created, as shown below:

|Device|VLANs to create|Reason|
|---|---|---|
|**JB-DSW1**|410, 420, 480, 490, 999|Central distribution switch carries all JB VLANs|
|**JB-ASW1**|410, 420, 490, 999|IT clients, AP/WLAN infrastructure, uplink|
|**JB-SRV-SW1**|480, 999|Server Farm + unused/native VLAN|
|**JB-R1**|None|Router doesn't need these Layer 2 VLANs|

### JB-DSW1
```
enable
configure terminal

vlan 410
 name IT

vlan 420
 name WLAN

vlan 480
 name SERVER-FARM

vlan 490
 name INFRA-MGMT

vlan 999
 name NATIVE-UNUSED

end
copy running-config startup-config
```

#### Verification
The `show vlan brief` command confirms that VLANs 410, 420, 480, 490, and 999 were successfully created on `JB-DSW1`.

![jb-dsw1-vlan-verification.png](../images/configuration/jb-dsw1-vlan-verification.png)

### JB-ASW1
```
configure terminal

vlan 410
 name IT

vlan 420
 name WLAN

vlan 490
 name INFRA-MGMT

vlan 999
 name NATIVE-UNUSED

end
copy running-config startup-config
```

#### Verification
The `show vlan brief` command confirms that VLANs 410, 420, 490, and 999 were successfully created on `JB-ASW1`.

![jb-asw1-vlan-verification.png](../images/configuration/jb-asw1-vlan-verification.png)

### JB-SRV-SW1
```
configure terminal

vlan 480
 name SERVER-FARM

vlan 999
 name NATIVE-UNUSED

end
copy running-config startup-config
```

#### Verification
The `show vlan brief` command confirms that VLANs 480 and 999 were successfully created on `JB-SRV-SW1`.
![jb-srv-sw1-vlan-verification.png](../images/configuration/jb-srv-sw1-vlan-verification.png)

`JB-R1` does not require these VLANs because it operates as a Layer 3 router and does not participate in the JB Layer 2 VLAN infrastructure.
___
## Access Ports Configuration
Access ports are configured to place wired end devices into their assigned VLANs. The IT PCs are assigned to VLAN 410, while the Server Farm devices are assigned to VLAN 480. The port assignments are shown below.

| Switch     | Port(s)   | VLAN | Connected device    |
| ---------- | --------- | ---- | ------------------- |
| JB-ASW1    | `Fa0/1-3` | 410  | JB-PC1–3            |
| JB-SRV-SW1 | `Fa0/1-4` | 480  | DNS, FTP, WEB, DHCP |

### JB-ASW1

The three IT client ports are configured as access ports in VLAN 410.
```
configure terminal

interface range fa0/1-3
 description IT-CLIENTS
 switchport mode access
 switchport access vlan 410
 exit
```

![jb-asw1-access-port-config.png](../images/configuration/jb-asw1-access-port-config.png)

#### Verification
The `show vlan brief` command confirms that `Fa0/1-3` are assigned to VLAN 410 for the wired IT clients.

![jb-asw1-access-port-verification.png](../images/configuration/jb-asw1-access-port-verification.png)

### JB-SRV-SW1

The four Server Farm ports are configured as access ports in VLAN 480.
~~~
configure terminal

interface range fa0/1-4
 description SERVER-FARM
 switchport mode access
 switchport access vlan 480
 exit
~~~

![jb-srv-sw1-access-port-config.png](../images/configuration/jb-srv-sw1-access-port-config.png)
#### Verification
The `show vlan brief` command confirms that `Fa0/1-4` are assigned to VLAN 480 for the Server Farm devices.
![jb-srv-sw1-access-port-verification.png](../images/configuration/jb-srv-sw1-access-port-verification.png)
___
## Trunk and Native VLAN Configuration

Trunk links are configured between the JB switches and WLC to carry multiple VLANs across the network. The standard switch-to-switch trunks use VLAN 999 as the native VLAN. The WLC trunk uses VLAN 490 as its native VLAN so that untagged WLC management traffic is assigned to the infrastructure management network, while VLAN 420 is carried as a tagged VLAN for wireless client traffic.

DTP is disabled using `switchport nonegotiate` to prevent automatic trunk negotiation. Each trunk is explicitly configured with an allowed VLAN list to control which VLANs it carries.

| Link                   | Ports           | Allowed VLANs      | Native VLAN |
| ---------------------- | --------------- | ------------------ | ----------- |
| `JB-DSW1 ↔ JB-ASW1`    | `Gi0/1 ↔ Gi0/1` | 410, 420, 490, 999 | 999         |
| `JB-DSW1 ↔ JB-SRV-SW1` | `Gi0/2 ↔ Gi0/2` | 480, 999           | 999         |
| `JB-DSW1 ↔ JB-WLC1`    | `Fa0/23 ↔ Gig1` | 420, 490           | 490         |

### JB-DSW1 ↔ JB-ASW1

This trunk carries the IT, WLAN, and infrastructure VLANs between the distribution and access switches. VLAN 999 is used as the native VLAN.

#### JB-DSW1

**Initial Configuration Attempt**

The following configuration was initially attempted on `JB-DSW1`
~~~
configure terminal

interface gi0/1
 description TRUNK-TO-JB-ASW1
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 410,420,490,999
 switchport nonegotiate
 exit
~~~

**Troubleshooting**

`JB-DSW1` initially rejected the `switchport mode trunk` command because the trunk encapsulation was still set to `Auto`. Since the trunk had not yet been successfully configured, this also temporarily caused a native VLAN mismatch with `JB-ASW1`, which was already using VLAN 999 as its native VLAN.

![jb-dsw1-trunk-encapsulation-error.png](../images/configuration/jb-dsw1-trunk-encapsulation-error.png)

The issue was resolved by explicitly configuring IEEE 802.1Q encapsulation using `switchport trunk encapsulation dot1q` before enabling trunk mode.
~~~
configure terminal
interface gi0/1
switchport trunk encapsulation dot1q
switchport mode trunk
switchport trunk native vlan 999
switchport trunk allowed vlan 410, 420, 490, 999
switchport nonegotiate
~~~

After applying the corrected configuration, the trunk was successfully established and the native VLAN mismatch was resolved. The switch also reported that STP port consistency had been restored.

![jb-dsw1-trunk-encapsulation-fix.png](../images/configuration/jb-dsw1-trunk-encapsulation-fix.png)
___
#### JB-ASW1

The corresponding trunk configuration was applied to `JB-ASW1`:

~~~
configure terminal

interface gi0/1
 description TRUNK-TO-JB-DSW1
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 410,420,490,999
 switchport nonegotiate
~~~

### JB-DSW1 ↔ JB-SRV-SW1

This trunk carries Server Farm VLAN 480 between the distribution switch and Server Farm switch. VLAN 999 is used as the native/unused VLAN

#### JB-DSW1
~~~
configure terminal

interface gi0/2
 description TRUNK-TO-JB-SRV-SW1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 480,999
 switchport nonegotiate
 exit
~~~

#### JB-SRV-SW1
~~~
configure terminal

interface gi0/2
 description TRUNK-TO-JB-DSW1
 switchport mode trunk
 switchport trunk native vlan 999
 switchport trunk allowed vlan 480,999
 switchport nonegotiate
~~~

### JB-DSW1  ↔ JB-WLC1

The WLC trunk carries VLAN 490 for WLC management and VLAN 420 for wireless client traffic. Unlike the standard switch-to-switch trunks, VLAN 490 is configured as the native VLAN on this link so that untagged WLC management traffic is placed into the infrastructure management network. VLAN 420 remains tagged and carries wireless client traffic.

#### JB-DSW1
~~~
configure terminal

interface fa0/23
 description TRUNK-TO-JB-WLC1
 switchport trunk encapsulation dot1q
 switchport mode trunk
 switchport trunk native vlan 490
 switchport trunk allowed vlan 420,490
 switchport nonegotiate
 exit
~~~

### Trunk Verification

The trunk configurations were verified using `show interfaces trunk` on the JB switches. This command confirms the operational trunk interfaces, native VLANs, and allowed VLANs.

#### JB-DSW1

![jb-dsw1-trunk-verification.png](../images/configuration/jb-dsw1-trunk-verification.png)


The WLC trunk was additionally verified using `show interfaces fa0/23 switchport`. The output confirms that `Fa0/23` operates as a trunk with VLAN 490 configured as its native VLAN.

![jb-dsw1-wlc-trunk-verification.png](../images/wireless/jb-dsw1-wlc-trunk-verification.png)

#### JB-ASW1
The `show interfaces trunk` command confirms that `Gi0/1` is operating as the trunk to `JB-DSW1`.

![jb-asw1-trunk-verification.png](../images/configuration/jb-asw1-trunk-verification.png)

#### JB-SRV-SW1
The `show interfaces trunk` command confirms that `Gi0/2` is operating as the trunk to `JB-DSW1`.

![jb-srv-sw1-trunk-verification.png](../images/configuration/jb-srv-sw1-trunk-verification.png)
___
## SVI Configuration and Inter-VLAN Routing
Switch Virtual Interfaces (SVIs) are configured on `JB-DSW1` to provide the default gateways for each JB VLAN. Layer 3 routing is enabled on the multilayer switch so that traffic can be routed between the local VLANs.

| VLAN | Purpose                   | SVI Address       |
| ---- | ------------------------- | ----------------- |
| 410  | IT                        | `10.40.0.1/26`    |
| 420  | WLAN                      | `10.40.0.65/26`   |
| 480  | Server Farm               | `198.51.100.1/28` |
| 490  | Infrastructure Management | `10.40.0.129/28`  |
___
### JB-DSW1

Layer 3 routing was enabled on `JB-DSW1` using the `ip routing` command, allowing the multilayer switch to route traffic between VLANs.

~~~
enable
configure terminal
ip routing
~~~

Four SVIs were configured on `JB-DSW1` to serve as the default gateways for the IT, WLAN, Server Farm, and infrastructure management VLANs.

~~~
interface vlan 410
 description IT-GATEWAY
 ip address 10.40.0.1 255.255.255.192
 no shutdown
 exit

interface vlan 420
 description WLAN-GATEWAY
 ip address 10.40.0.65 255.255.255.192
 no shutdown
 exit

interface vlan 480
 description SERVER-FARM-GATEWAY
 ip address 198.51.100.1 255.255.255.240
 no shutdown
 exit

interface vlan 490
 description INFRA-MGMT-GATEWAY
 ip address 10.40.0.129 255.255.255.240
 no shutdown
 exit

end
copy running-config startup-config
~~~
___
#### Verification Commands
`show ip interface brief` is used to check if the SVIs are up/up with the correct addresses.
![jb-dsw1-svi-verification.png](../images/routing/jb-dsw1-svi-verification.png)

`show ip route` is used to check if the four VLAN networks have been installed as directly connected routes.
![jb-dsw1-connected-routes.png](../images/routing/jb-dsw1-connected-routes.png)

The `show ip route` output confirms that all four VLAN networks are installed as directly connected routes on `JB-DSW1`.
___
### Initial Addressing

Temporary static IP addresses were assigned to the IT clients to test inter-VLAN routing before DHCP was configured.

| Device | IP Address   | Prefix Length | Default Gateway |
| ------ | ------------ | ------------- | --------------- |
| JB-PC1 | `10.40.0.10` | `/26`         | `10.40.0.1`     |
| JB-PC2 | `10.40.0.11` | `/26`         | `10.40.0.1`     |
| JB-PC3 | `10.40.0.12` | `/26`         | `10.40.0.1`     |

The Server Farm devices were assigned permanent static IP addresses to ensure that centralized network services remained accessible at consistent addresses.

| Server | IP Address     | Prefix Length | Default Gateway |
| ------ | -------------- | ------------- | --------------- |
| DNS    | `198.51.100.2` | `/28`         | `198.51.100.1`  |
| FTP    | `198.51.100.3` | `/28`         | `198.51.100.1`  |
| Web    | `198.51.100.4` | `/28`         | `198.51.100.1`  |
| DHCP   | `198.51.100.5` | `/28`         | `198.51.100.1`  |
___
### Troubleshooting Inter-VLAN Connectivity
Initial connectivity testing was performed from `JB-PC1` (`10.40.0.10`) in VLAN 410 using the following commands:

~~~
ping 10.40.0.1
ping 198.51.100.1
ping 198.51.100.2
ping 198.51.100.5
~~~

The initial tests confirmed that `JB-PC1` could reach its default gateway (`10.40.0.1`), but could not reach the VLAN 480 gateway or Server Farm devices. This indicated that VLAN 410 connectivity was functioning, but communication with VLAN 480 required further troubleshooting

![jb-inter-vlan-initial-ping-failure.png](../images/connectivity/jb-inter-vlan-initial-ping-failure.png)


The DNS and FTP servers were found to have an incorrect default gateway of `198.51.100.4` instead of `198.51.100.1`. After correcting these addresses, connectivity issues remained.

![jb-server-farm-gateway-error.png](../images/connectivity/jb-server-farm-gateway-error.png)

Further investigation revealed that the VLAN 480 SVI on `JB-DSW1` had been incorrectly configured as `192.51.100.1/28` instead of `198.51.100.1/28`. This prevented the distribution switch from providing the correct gateway for the Server Farm network.

![jb-vlan480-svi-address-error.png](../images/routing/jb-vlan480-svi-address-error.png)

The SVI address was corrected using the following commands:

~~~
conf t
int vlan 480
no ip address
ip address 198.51.100.1 255.255.255.240
no shutdown
end
~~~

After correcting the SVI address and server default gateways, connectivity was tested again from `JB-PC1`. The successful ping responses confirmed that inter-VLAN routing between VLAN 410 and VLAN 480 was functioning correctly.

![jb-inter-vlan-ping-success.png](../images/connectivity/jb-inter-vlan-ping-success.png)
___
## Server Farm Configuration
### DNS

A DNS A record was configured to resolve `www.sre.local` to the Web Server at `198.51.100.4`.

![jb-dns-record-config.png](../images/configuration/jb-dns-record-config.png)


DNS resolution was verified from `JB-PC1` using `nslookup www.sre.local`.

![jb-pc1-dns-resolution-verification.png](../images/connectivity/jb-pc1-dns-resolution-verification.png)
___
### Web

HTTP and HTTPS services were enabled on the Web Server (`198.51.100.4`). The default `index.html` page was modified to display information about the Johor Bahru branch.

![jb-web-http-https-config.png](../images/configuration/jb-web-http-https-config.png)

Web connectivity was initially verified by accessing the server directly through its IP address, `198.51.100.4`, from `JB-PC1`.

![jb-web-index-page-config.png](../images/configuration/jb-web-index-page-config.png)

Access through `www.sre.local` initially failed because the DNS A record incorrectly pointed to `192.51.100.4`. After correcting the record to `198.51.100.4`, the website was successfully accessed using its hostname, confirming that both HTTP connectivity and DNS resolution were functioning correctly.

![jb-web-ip-access-verification.png](../images/connectivity/jb-web-ip-access-verification.png)

![jb-dns-resolution-verification.png](../images/connectivity/jb-dns-resolution-verification.png)
___
### FTP

FTP services were configured on the server at `198.51.100.3`. An `admin` user account was created with read, write, delete, rename, and list permissions.

![jb-ftp-user-config.png](../images/configuration/jb-ftp-user-config.png)

FTP connectivity was verified from `JB-PC1` by successfully authenticating as `admin` and listing the files stored on the FTP server.

![jb-ftp-access-verification.png](../images/connectivity/jb-ftp-access-verification.png)
___
### DHCP

The DHCP server (`198.51.100.5`) was configured to provide centralized IP address allocation for clients within the JB branch and, following WAN integration, the other enterprise branches.

#### VLAN 410 - IT

A DHCP pool was created for the IT network (`10.40.0.0/26`), with an address range of `10.40.0.10` to `10.40.0.62`, providing 53 assignable addresses. The default gateway was configured as `10.40.0.1`, with `198.51.100.2` as the DNS server.

![jb-dhcp-vlan410-pool.png](../images/dhcp/jb-dhcp-vlan410-pool.png)

#### VLAN 420 – WLAN

A separate DHCP pool was created for the wireless network (`10.40.0.64/26`), with an address range of `10.40.0.74` to `10.40.0.126`, providing 53 assignable addresses. The default gateway was configured as `10.40.0.65`, with `198.51.100.2` as the DNS server.

![jb-dhcp-vlan420-pool.png](../images/dhcp/jb-dhcp-vlan420-pool.png)

#### DHCP Relay

Since the DHCP server is located in VLAN 480, DHCP relay was configured on the client VLAN SVIs using `ip helper-address 198.51.100.5`. This forwards DHCP requests from clients in other VLANs to the centralized DHCP server.

![jb-dhcp-relay-config.png](../images/dhcp/jb-dhcp-relay-config.png)
#### Verification

DHCP functionality was verified by configuring `JB-PC1` to obtain its IP address automatically. The client successfully received an address from the VLAN 410 DHCP pool, confirming that DHCP allocation and relay were functioning correctly.

![jb-dhcp-client-verification.png](../images/dhcp/jb-dhcp-client-verification.png)
___
## Wireless Network Configuration

### Wireless Network Design

The JB wireless network uses a Wireless LAN Controller (WLC) and lightweight Access Point (AP) to provide wireless connectivity. VLAN 490 is used for WLC and AP management, while VLAN 420 is used for wireless clients. The table below summarizes the addressing configuration.

|Component|VLAN|Addressing|Gateway|
|---|---|---|---|
|`JB-WLC1` Management|490|`10.40.0.130/28`|`10.40.0.129`|
|`JB-AP1` Management|490|DHCP (`10.40.0.135-137`)|`10.40.0.129`|
|Wireless Clients|420|DHCP (`10.40.0.74-126`)|`10.40.0.65`|
___
### WLC Management Configuration

![jb-wlc-management-config.png](../images/wireless/jb-wlc-management-config.png)

`JB-WLC1` is assigned the static management address `10.40.0.130/28` with `10.40.0.129` as its default gateway. WLC management traffic is untagged on this connection, so `JB-DSW1` places it into native VLAN 490.

Management connectivity was verified by successfully pinging `JB-WLC1` at `10.40.0.130` from `JB-DSW1`.

![jb-wlc-management-ping-verification.png](../images/wireless/jb-wlc-management-ping-verification.png)
___
### AP Management and Registration

The lightweight AP requires an IP address in VLAN 490 to communicate with the WLC. Since its management interface could not be manually configured as intended in Packet Tracer, DHCP was used to assign its management address.

A DHCP pool was created on the centralized DHCP server for VLAN 490, using the address range `10.40.0.135–10.40.0.137`.

![jb-dhcp-vlan490-pool.png](../images/dhcp/jb-dhcp-vlan490-pool.png)

DHCP relay was also configured on the VLAN 490 SVI of `JB-DSW1` using `ip helper-address 198.51.100.5`, allowing the AP's DHCP requests to reach the Server Farm.

~~~
conf t
int vlan 490
ip helper-address 198.51.100.5
end
~~~

After completing these configurations, the AP was switched to DHCP and successfully obtained its management IP address.

![jb-ap-dhcp-management.png](../images/wireless/jb-ap-dhcp-management.png)
___
### WLAN Configuration

#### WLC Initial Setup

The WLC was configured through its web-based management interface, accessed using its management IP address `10.40.0.130`. The initial setup included configuring administrator credentials and management network settings.

admin: Rokunana$

![jb-wlc-controller-setup.png](../images/wireless/jb-wlc-controller-setup.png)

![jb-wlc-management-vlan-config.png](../images/wireless/jb-wlc-management-vlan-config.png)

The Management VLAN ID was left as `0` because VLAN 490 is configured as the native VLAN on the WLC trunk. This causes WLC management traffic to remain untagged and be placed into VLAN 490 by the switch.
___
#### WLAN Creation and Security

A WLAN profile named `JB-WLAN` was created on the WLC to provide wireless connectivity. WPA2-PSK with AES encryption was configured to secure wireless client authentication.

![jb-wlan-initial-config.png](../images/wireless/jb-wlan-initial-config.png)

The WLAN was associated with VLAN 420, separating wireless client traffic from the infrastructure management network.

![jb-wlan-vlan420-config.png](../images/wireless/jb-wlan-vlan420-config.png)
___
#### WLC Interface Configuration

A dynamic interface named `JB-WLAN` was created on `JB-WLC1` to associate wireless client traffic with VLAN 420. The interface was configured with `10.40.0.66/26`, the VLAN 420 gateway `10.40.0.65`, and the centralized DHCP server `198.51.100.5`.

![jb-wlc-vlan420-interface.png](../images/wireless/jb-wlc-vlan420-interface.png)

The `JB-WLAN` WLAN profile was then mapped to the `JB-WLAN` dynamic interface instead of the management interface. This ensures that wireless client traffic is associated with VLAN 420.

![jb-wlan-interface-mapping.png](../images/wireless/jb-wlan-interface-mapping.png)
___
#### Wireless Client Testing and Troubleshooting

**Initial Wireless Client Testing**

A wireless network module was installed in `JB-LP1` to enable wireless connectivity. The laptop successfully associated with the `JB-WLAN` SSID but initially received an APIPA address (`169.254.x.x`) instead of an address from the VLAN 420 DHCP pool.

![jb-laptop-wireless-module.png](../images/wireless/jb-laptop-wireless-module.png)

This indicated that wireless association was successful, but DHCP communication was not functioning correctly.

![jb-wireless-client-dhcp-failure.png](../images/wireless/jb-wireless-client-dhcp-failure.png)

**AP Trunk Configuration**

Further troubleshooting identified that the connection between `JB-ASW1` and `JB-AP1` needed to carry both AP management traffic and wireless client traffic. Therefore, `Fa0/10` on `JB-ASW1` was changed from an access port to a trunk.

VLAN 490 is used as the native VLAN for AP management traffic, while VLAN 420 carries tagged wireless client traffic.

~~~
configure terminal
interface fa0/10
 description JB-AP1
 switchport mode trunk
 switchport trunk native vlan 490
 switchport trunk allowed vlan 420,490
 switchport nonegotiate
 no shutdown
end
~~~

The trunk was verified using `show interfaces trunk`, confirming that `Fa0/10` was operating as an 802.1Q trunk with native VLAN 490 and VLANs 420 and 490 allowed.

![jb-ap-trunk-verification.png](../images/wireless/jb-ap-trunk-verification.png)

**FlexConnect**

FlexConnect Local Switching and FlexConnect Local Authentication were enabled in the `JB-WLAN` advanced settings. These settings were applied as part of troubleshooting to support wireless client connectivity through the AP in the Packet Tracer environment.

![jb-wlan-flexconnect-config.png](../images/wireless/jb-wlan-flexconnect-config.png)

#### Wireless Network Verification

After correcting the AP trunk and FlexConnect configuration, `JB-LP1` successfully received the address `10.40.0.75/26` from the VLAN 420 DHCP pool.

![jb-wireless-client-dhcp-success.png](../images/wireless/jb-wireless-client-dhcp-success.png)

DNS resolution was also verified from the wireless client using `nslookup www.sre.local`, which successfully resolved the Web Server address `198.51.100.4`.

![jb-wireless-dns-verification.png](../images/wireless/jb-wireless-dns-verification.png)

Finally, access to the Web Server was verified from `JB-LP1`, confirming that wireless clients could reach centralized web services using the configured network and DNS settings.

![jb-wireless-web-access-verification.png](../images/wireless/jb-wireless-web-access-verification.png)
___
## DHCP Snooping and Dynamic ARP Inspection

DHCP Snooping is configured to protect the JB client networks from unauthorized DHCP traffic and to build a trusted DHCP binding table. Dynamic ARP Inspection (DAI) is then enabled on VLAN 410 to validate ARP traffic using these DHCP Snooping bindings and help protect against ARP spoofing. Uplink ports carrying legitimate DHCP and ARP traffic are configured as trusted ports.

### DHCP Snooping Configuration

#### JB-DSW1
~~~
en
conf t
ip dhcp snooping
ip dhcp snooping vlan 410,420,490

int gi0/2
ip dhcp snooping trust

int gi0/1
ip dhcp snooping trust
~~~

The `show ip dhcp snooping` output confirms that DHCP Snooping is enabled for VLANs 410, 420, and 490, with both `Gi0/1` and `Gi0/2` configured as trusted interfaces.

![jb-dsw1-dhcp-snooping-verification.png](../images/dhcp/jb-dsw1-dhcp-snooping-verification.png)
___
#### JB-ASW1
~~~
en
conf t
ip dhcp snooping
ip dhcp snooping vlan 410,420,490

int gi0/1
ip dhcp snooping trust
~~~

DHCP Snooping was also enabled on `JB-ASW1`, with `Gi0/1` trusted as the uplink toward `JB-DSW1`.
![jb-asw1-dhcp-snooping-verification.png](../images/dhcp/jb-asw1-dhcp-snooping-verification.png)

DHCP Snooping was not required on `JB-SRV-SW1` because this switch only connects the trusted Server Farm and does not provide access ports for the protected client VLANs.
___
### DHCP Snooping Verification

#### Client DHCP Verification
After enabling DHCP Snooping, `JB-PC1` successfully obtained its VLAN 410 configuration through DHCP, confirming that legitimate DHCP traffic was still permitted.

![jb-dhcp-snooping-client-verification.png](../images/dhcp/jb-dhcp-snooping-client-verification.png)
___
#### DHCP Snooping Binding Table
The `show ip dhcp snooping binding` command confirms that DHCP Snooping learned client IP-to-MAC bindings, which can be used by DAI to validate ARP traffic.

![jb-dhcp-snooping-binding-table.png](../images/dhcp/jb-dhcp-snooping-binding-table.png)
___
### Dynamic ARP Inspection Configuration

#### JB-ASW1

DAI was enabled on VLAN 410 to protect the wired IT client network against invalid ARP traffic. The uplink `Gi0/1` on `JB-ASW1` was configured as trusted, while client-facing access ports remain untrusted.

~~~
enable
configure terminal
ip arp inspection vlan 410
interface gi0/1
ip arp inspection trust
~~~
___
### DAI Verification

The `show ip arp inspection` output confirms that Dynamic ARP Inspection is enabled on VLAN 410. At the time of verification, no ARP inspection drops or failures were recorded.

![jb-dai-vlan410-verification.png](../images/configuration/jb-dai-vlan410-verification.png)

The `show ip arp inspection interfaces` output confirms that `Gi0/1`, the uplink toward `JB-DSW1`, is trusted, while the client-facing access ports remain untrusted.

![jb-dai-trusted-interface-verification.png](../images/configuration/jb-dai-trusted-interface-verification.png)
___
## DAI Traffic Testing

Legitimate traffic from `JB-PC1` was tested after enabling DAI. The client could successfully reach its default gateway and Server Farm services, confirming that normal network communication remained functional.

![jb-dai-legitimate-traffic-test.png](../images/connectivity/jb-dai-legitimate-traffic-test.png)
___
### DAI Negative Test

To test DAI behavior, `JB-PC1` was temporarily changed from DHCP to the static address `10.40.0.50/26`. This address was not present in the DHCP Snooping binding table.

![jb-dai-static-ip-test.png](../images/connectivity/jb-dai-static-ip-test.png)


The client was then tested against the VLAN 410 gateway. In Packet Tracer, the traffic was still forwarded and `show ip arp inspection` continued to report zero DAI drops.

![jb-dai-static-ip-test-result.png](../images/connectivity/jb-dai-static-ip-test-result.png)


Therefore, this simulation did not demonstrate the expected DAI rejection behavior. The configuration verification confirms that DAI is enabled and that the intended trusted/untrusted interface roles are configured, but the negative test should not be treated as evidence that Packet Tracer successfully simulated an ARP inspection drop.

`JB-PC1` was returned to DHCP after testing.
___
## JB Router and OSPF Configuration

A routed Layer 3 link is configured between `JB-R1` and `JB-DSW1` using the `10.40.255.0/30` transit network. OSPF Area 0 is then used to advertise the JB VLAN networks from the multilayer switch to the router.

| Device    | Interface | IP Address       |
| --------- | --------- | ---------------- |
| `JB-R1`   | `Gi0/0`   | `10.40.255.1/30` |
| `JB-DSW1` | `Fa0/24`  | `10.40.255.2/30` |
___
### Routed Transit Link
#### JB-R1
~~~
en
conf t
int g0/0
description L3-LINK-TO-JB-DSW1
ip address 10.40.255.1 255.255.255.252
no shutdown
~~~
#### JB-DSW1

The `Fa0/24` interface on `JB-DSW1` was converted from a Layer 2 switchport into a routed Layer 3 interface using the `no switchport` command. It was then assigned the address `10.40.255.2/30` to establish the transit link with `JB-R1`.

~~~
enable
configure terminal

interface fastEthernet0/24
description L3-LINK-TO-JB-R1
no switchport
ip address 10.40.255.2 255.255.255.252
no shutdown
~~~

The `show ip interface brief` output confirms that `Fa0/24` is operational with the address `10.40.255.2`, alongside the JB VLAN SVIs.

![jb-dsw1-routed-interface-verification.png](../images/routing/jb-dsw1-routed-interface-verification.png)

Connectivity across the routed transit link was verified by successfully pinging `JB-DSW1` at `10.40.255.2` from `JB-R1`.

![jb-routed-link-connectivity-verification.png](../images/connectivity/jb-routed-link-connectivity-verification.png)
___
### OSPF Configuration

OSPF process 1 was configured on `JB-R1` and `JB-DSW1` using Area 0. The distribution switch advertises the four JB VLAN networks through OSPF, while the routed transit network `10.40.255.0/30` allows the two devices to establish an OSPF neighbor relationship and exchange routing information.

#### JB-DSW1
~~~
configure terminal

router ospf 1
router-id 4.4.4.5
network 10.40.255.0 0.0.0.3 area 0
network 10.40.0.0 0.0.0.63 area 0
network 10.40.0.64 0.0.0.63 area 0
network 10.40.0.128 0.0.0.15 area 0
network 198.51.100.0 0.0.0.15 area 0
~~~

#### JB-R1
~~~
configure terminal

router ospf 1
router-id 4.4.4.4
network 10.40.255.0 0.0.0.3 area 0
~~~
___
#### Router ID Troubleshooting

Although `JB-DSW1` was configured with the OSPF router ID `4.4.4.5`, the initial neighbor output on `JB-R1` identified the distribution switch as `198.51.100.1`. This indicated that the OSPF process was still using its previously selected router ID.

![jb-ospf-initial-neighbor-id.png](../images/routing/jb-ospf-initial-neighbor-id.png)

![jb-dsw1-ospf-router-id-error.png](../images/routing/jb-dsw1-ospf-router-id-error.png)

The OSPF configuration on `JB-DSW1` was inspected to identify the discrepancy. The OSPF process was then restarted using `clear ip ospf process` so that the configured router ID would take effect.

~~~
configure terminal
router ospf 1
router-id 4.4.4.5
end
clear ip ospf process
yes
~~~
___
**JB-R1**

After the process restarted and the OSPF adjacency was re-established, `show ip ospf neighbor` on `JB-R1` confirmed that `JB-DSW1` was identified by the correct router ID, `4.4.4.5`.

![jb-ospf-neighbor-verification.png](../images/routing/jb-ospf-neighbor-verification.png)
___
## WAN and OSPF Integration

`JB-R1` connects the Johor Bahru branch to Kuala Lumpur HQ through a point-to-point serial WAN link using the `203.0.113.8/30` subnet. The WAN network is included in OSPF Area 0 to allow the JB branch to exchange routing information with the other enterprise branches.
___
### JB-R1

The WAN interface on `JB-R1` was configured with the IP address `203.0.113.10/30`, while the corresponding interface on `KL-R1` uses `203.0.113.9/30`.

~~~
configure terminal
interface Serial0/0/0
description WAN-TO-KL-R1
ip address 203.0.113.10 255.255.255.252
no shutdown
~~~
___
### OSPF WAN Configuration

The KL-JB WAN network was added to the existing OSPF process on `JB-R1`

~~~
conf t
router ospf 1
network 203.0.113.8 0.0.0.3 area 0
~~~

The WAN interface was verified using `show ip interface brief`, confirming that `Serial0/0/0` was configured with `203.0.113.10/30`.

![jb-r1-wan-interface-verification.png](../images/routing/jb-r1-wan-interface-verification.png)

The `show ip protocols` output confirms that `JB-R1` is using OSPF process 1 with router ID `4.4.4.4`, and that both the internal JB transit network and KL-JB WAN network are included in Area 0.

![jb-r1-ospf-process-verification.png](../images/routing/jb-r1-ospf-process-verification.png)
___
## PortFast, BPDU Guard, and Unused Port Shutdown

|Switch|Keep active|Disable|
|---|---|---|
|**JB-DSW1**|`Fa0/23` WLC, `Fa0/24` R1, `Gi0/1` ASW1, `Gi0/2` SRV-SW1|`Fa0/1-22`|
|**JB-ASW1**|`Fa0/1-3` PCs, `Fa0/10` AP, `Gi0/1` DSW1|`Fa0/4-9`, `Fa0/11-24`, `Gi0/2`|
|**JB-SRV-SW1**|`Fa0/1-4` servers, `Gi0/2` DSW1|`Fa0/5-24`, `Gi0/1`|
___
### JB-ASW1

PortFast and BPDU Guard were enabled on `Fa0/1–3`, which connect to the three wired IT PCs. PortFast allows these access ports to transition directly to the forwarding state, while BPDU Guard disables a port if it receives a BPDU, helping prevent unauthorized switches from affecting the spanning-tree topology.

Unused interfaces were assigned to VLAN 999 and administratively shut down to prevent unauthorized network connections.

~~~
configure terminal
interface range fa0/1-3
spanning-tree portfast
spanning-tree bpduguard enable
exit

interface range fa0/4-9
description UNUSED
switchport mode access
switchport access vlan 999
shutdown

interface range fa0/11-24
description UNUSED
switchport mode access
switchport access vlan 999
shutdown

interface gi0/2
description UNUSED
switchport mode access
switchport access vlan 999
shutdown
end
copy running-config startup-config
~~~
___
### JB-SRV-SW1

PortFast and BPDU Guard were enabled on `Fa0/1–4`, which connect to the DNS, FTP, Web, and DHCP servers. This allows the server-facing ports to transition directly to the forwarding state while protecting against unexpected BPDU traffic.

All unused interfaces were assigned to VLAN 999 and administratively disabled.

~~~
configure terminal

interface range fa0/1-4
spanning-tree portfast
spanning-tree bpduguard enable
ex

int range fa0/5-24
description UNUSED
switchport mode access
switchport access vlan 999
shutdown

int gi 0/1
description UNUSED
switchport mode access
switchport access vlan 999
shutdown
end

copy running-config startup-config
~~~
___
### JB-DSW1

The unused interfaces on `JB-DSW1` (`Fa0/1–22`) were assigned to VLAN 999 and administratively shut down. The interfaces connecting to the WLC, router, access switch, and Server Farm switch remained active.

~~~
configure terminal
interface range fa0/1-22
description UNUSED
switchport mode access
switchport access vlan 999
shutdown
end

copy run start
~~~
___
### Interface and Security Verification

The following verification outputs confirm that unused switch interfaces were administratively disabled and that PortFast and BPDU Guard were configured on the designated end-device ports.
#### JB-DSW1

![jb-dsw1-interface-status.png](../images/configuration/jb-dsw1-interface-status.png)

The `show interfaces status` output confirms that unused interfaces on `JB-DSW1` are administratively disabled, while the required uplink and infrastructure interfaces remain operational.
___
#### JB-ASW1
![jb-asw1-interface-status.png](../images/configuration/jb-asw1-interface-status.png)

The `show interfaces status` output confirms that the unused ports on `JB-ASW1` are disabled, while the interfaces connected to the IT PCs, AP, and distribution switch remain available.
___
#### JB-SRV-SW1

The interface status output confirms that unused ports on `JB-SRV-SW1` are disabled, while the server-facing ports and distribution-switch uplink remain available.

![jb-srv-sw1-interface-status.png](../images/configuration/jb-srv-sw1-interface-status.png)

The PortFast verification output confirms that PortFast is enabled on the server-facing access interfaces of `JB-SRV-SW1`.

![jb-srv-sw1-portfast-verification.png](../images/configuration/jb-srv-sw1-portfast-verification.png)

The running configuration confirms that PortFast and BPDU Guard are configured on the server-facing interfaces.

![jb-srv-sw1-portfast-bpduguard-config.png](../images/configuration/jb-srv-sw1-portfast-bpduguard-config.png)
