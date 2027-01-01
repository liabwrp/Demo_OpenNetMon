from mininet.net import Mininet
from mininet.node import RemoteController, OVSKernelSwitch
from mininet.link import TCLink
from mininet.cli import CLI

def run_topo():
	net = Mininet(controller=None, switch=OVSKernelSwitch, link=TCLink, autoSetMacs=True)
	net.addController('c0', controller=RemoteController, ip='127.0.0.1', port=6633)
	
	h1 = net.addHost('h1', ip='10.0.0.1/24')
	h2 = net.addHost('h2', ip='10.0.0.2/24')
	
	s1, s2, s3, s4 = [net.addSwitch(f's{i}', protocols='OpenFlow13') for i in range(1,5)]
	
	net.addLink(h1, s1, bw=100)
	net.addLink(s1, s2, bw=50)
	net.addLink(s2, s3, bw=10, max_queue_size=40)
	net.addLink(s3, s4, bw=50)
	net.addLink(s4, h2, bw=100)
	
	net.start()
	CLI(net)
	net.stop()

if __name__ ==  '__main__':
	run_topo()
