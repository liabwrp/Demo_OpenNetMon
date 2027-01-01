from ryu.base import app_manager
from ryu.controller import ofp_event
from ryu.controller.handler import CONFIG_DISPATCHER, MAIN_DISPATCHER, set_ev_cls
from ryu.ofproto import ofproto_v1_3

class RyuOpenNetMon(app_manager.RyuApp):
    OFP_VERSIONS = [ofproto_v1_3.OFP_VERSION]

    '''=== init & table-miss ==='''
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.datapaths = {}
        self.topo = nx.DiGraph()
        self.logger.info("Khoi dong...")

    def _add_flow(self, dp, priority, match, actions, cookie=0, idle_timeout=0, flags=0):
	ofp = dp.ofproto
	parser = dp.ofproto_parser
	inst = [parser.OFPInstructionActions(ofp.OFPIT_APPLY_ACTIONS, actions)]
	mod = parser.OFPFlowMod(
	    datapath=dp, cookie=cookie, priority=priority,
	    idle_timeout=idle_timeout, flags=flags,
	    match=match, instructions=inst
	)
	dp.send_msg(mod)

    @set_ev_cls(ofp_event.EventOFPSwitchFeatures, CONFIG_DISPATCHER)
    def switch_features_handler(self, ev):
        dp = ev.msg.datapath
        self.datapaths[dp.id] = dp
	ofp = dp.ofproto
        parser = dp.ofproto_parser

	self._add_flow(
	    dp, priority=0, match = parser.OFPMatch(),
	    actions=[parser.OFPActionOutput(ofp.OFPP_CONTROLLER, ofp.OFPCML_NO_BUFFER)]
	)
        self.logger.info('Switch s%s da ket noi va cai luat  Table-miss', dp.id)
    '''=== Topo & edge_ports ==='''
