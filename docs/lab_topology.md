# Lab Topology

## Devices

- Router1
- Router2
- Router3

## Routing

All routers participate in OSPF area 0.

## Addressing

Router-to-router links use /30 point-to-point networks.

Loopbacks use 10.255.0.0/24-style addressing with /32 masks.

## Management

Router1 is reachable from the management workstation through the bridged CML connection. Additional routes allow the workstation to reach Router2 and Router3 loopbacks.