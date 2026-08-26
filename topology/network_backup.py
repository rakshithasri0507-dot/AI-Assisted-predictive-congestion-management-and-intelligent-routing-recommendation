from mininet.net import Mininet
from mininet.cli import CLI

net = Mininet()

# Hosts
h1 = net.addHost('h1')
h2 = net.addHost('h2')

# Routers
r1 = net.addHost('r1')
r2 = net.addHost('r2')
r3 = net.addHost('r3')

# Links
net.addLink(h1, r1)
net.addLink(r1, r2)
net.addLink(r2, r3)
net.addLink(r3, h2)

net.start()

# Router IPs
r1.cmd('ifconfig r1-eth0 10.0.1.1/24')
r1.cmd('ifconfig r1-eth1 10.0.12.1/24')

r2.cmd('ifconfig r2-eth0 10.0.12.2/24')
r2.cmd('ifconfig r2-eth1 10.0.23.1/24')

r3.cmd('ifconfig r3-eth0 10.0.23.2/24')
r3.cmd('ifconfig r3-eth1 10.0.3.1/24')

# Host IPs
h1.cmd('ifconfig h1-eth0 10.0.1.2/24')
h2.cmd('ifconfig h2-eth0 10.0.3.2/24')

# Enable forwarding
r1.cmd('sysctl -w net.ipv4.ip_forward=1')
r2.cmd('sysctl -w net.ipv4.ip_forward=1')
r3.cmd('sysctl -w net.ipv4.ip_forward=1')

# Static routes
h1.cmd('route add default gw 10.0.1.1')
h2.cmd('route add default gw 10.0.3.1')

r1.cmd('route add -net 10.0.23.0/24 gw 10.0.12.2')
r1.cmd('route add -net 10.0.3.0/24 gw 10.0.12.2')

r2.cmd('route add -net 10.0.1.0/24 gw 10.0.12.1')
r2.cmd('route add -net 10.0.3.0/24 gw 10.0.23.2')

r3.cmd('route add -net 10.0.1.0/24 gw 10.0.23.1')
r3.cmd('route add -net 10.0.12.0/24 gw 10.0.23.1')

print("Network Started")
CLI(net)

net.stop()
