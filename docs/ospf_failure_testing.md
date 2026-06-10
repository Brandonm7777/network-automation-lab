# OSPF Failure Testing

## Test 1: Interface Shutdown

### Goal

Validate that the network health tool detects a failed interface.

### Action

Shut down a routed interface in Cisco CML.

### Expected Result

The interface health checker should alert that an expected interface is down.

### Result

The script successfully detected the failed interface and reported an alert.