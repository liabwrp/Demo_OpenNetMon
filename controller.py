import struct
import time
import networkx as nx

from ryu.base import app_manager
from ryu.controller import ofp_event
from ryu.controller.handler import CONFIG_DISPATCHER, MAIN_DISPATCHER, set_ev_cls
from ryu.ofproto import ofproto_v1_3
from ryu.lib import hub
from ryu.lib.packet import packet, ethernet, ipv4, tcp, udp, icmp
from ryu.topology import api as topo_api

PROBE_ETHERTYPE = 0x88B6
PROBE_SRC_MAC = '02:00:00:00:00:01'
POLL_MIN_S = 1.0
POLL_MAX_S = 4.0
ADAPT_THRESH = 0.15
FLOW_IDLE_TIMEOUT_S = 15

class RyuOpenNetMon(app_manager.RyuApp):
	OFP_VERSIONS = [ofproto_v1_3.OFP_VERSION]

	def __init__(self, *args, **kwargs):
  		super().__init__(*args, **kwargs)
	  	self.datapaths = {}
	  	self.topo = nx.DiGraph()
		self.logger.info("Khoi dong...")
		'''
	  	self.edge_ports = {}
	  	self.hosts = {}

		self.next_cookie = 1
		self.flows = {}
		self.flow_to_cookie = {}

		self.latest_stats = {}
		self.prev_stats = {}

		self.next_path_id = 1
		self.id_to_path_key = {}
		self.ctrl_rtt = {}

		self.poll_interval = POLL_MIN_S

		self.monitor_thread = hub.spawn(self._monitor_loop)
		self.probe_thread = hub.spawn(self._probe_loop)
		'''
	@set_ev_cls(ofp_event.EventOFPSwitchFeatures, CONFIG_DISPATCHER)
	def switch_features_handler(self, ev):
		dp = ev.msg.datapath
		ofproto = dp.ofproto
		parser = dp.ofproto_parser
		self.datapaths[dp.id] = dp
		match = parser.OFPMatch()
		actions = [parser.OFPActionOutput(ofproto.OFPP_CONTROLLER, ofproto.OFPCML_NO_BUFFER)]
		self.add_flow(dp, 0, match, actions)
		self.logger.info('=== Switch s%s da ket noi va cai Table-miss! ===', dp.id)

	def add_flow(self, dp, priority, match, actions, cookie=0, idle_timeout=0):
		ofproto = dp.ofproto
		parser = dp.ofproto_parser
		inst = [parser.OFPInstructionActions(ofproto.OFPIT_APPLY_ACTIONS, actions)]
		mod = parser.OFPFlowMod(
			datapath=dp, cookie=cookie, priority=priority,
			match=match, instructions=inst, idle_timeout=idle_timeout
		)
		dp.send_msg(mod)
