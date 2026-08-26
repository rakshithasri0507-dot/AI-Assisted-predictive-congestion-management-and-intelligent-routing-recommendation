# NetPilot AI - Week 3 Progress Report

## Completed Tasks

### Network Emulation
- Installed Mininet
- Built custom topology:
  h1 -- r1 -- r2 -- r3 -- h2
- Verified node connectivity

### Routing Environment
- Installed FRRouting
- Enabled OSPF daemon
- Verified FRR service status

### Monitoring System
- Installed:
  - pandas
  - numpy
  - scikit-learn
  - NetworkX
  - psutil

- Developed monitoring scripts for:
  - CPU utilization
  - Memory utilization
  - Network traffic statistics
  - Latency monitoring

- Generated CSV datasets

### Traffic Generation
- Installed iperf3
- Verified traffic generation capability

### Graph Computation
- Implemented NetworkX shortest-path test
- Verified path selection:
  R1 → R2 → R3

## Outputs
- system_metrics.csv
- network_metrics.csv
- path_test.py

## Next Week Plan
- Configure OSPF neighbors inside Mininet
- Generate traffic between hosts
- Collect congestion datasets
- Implement K-Shortest Paths
- Develop Network Health Score
- Begin ML congestion prediction model
