from ncclient.xml_ import to_ele
import xmltodict
from lxml import etree

def get_interface_status(m):
    """
    Get interface status using NETCONF.
    Uses ietf-interfaces YANG model.
    """
    # Subtree filter for interfaces-state
    filter_xml = """
    <filter>
        <interfaces-state xmlns="urn:ietf:params:xml:ns:yang:ietf-interfaces">
            <interface>
                <name/>
                <oper-status/>
                <statistics/>
            </interface>
        </interfaces-state>
    </filter>
    """
    
    try:
        reply = m.get(filter=filter_xml)
        data = xmltodict.parse(reply.xml)['rpc-reply']['data']
        
        interfaces = data.get('interfaces-state', {}).get('interface', [])
        if not isinstance(interfaces, list):
            interfaces = [interfaces]
        
        status_report = "Interface Status:\n"
        for intf in interfaces:
            name = intf.get('name', 'Unknown')
            oper_status = intf.get('oper-status', 'Unknown')
            stats = intf.get('statistics', {})
            status_report += f"- {name}: {oper_status}\n"
            if stats:
                status_report += f"  In Octets: {stats.get('in-octets', 'N/A')}, "
                status_report += f"Out Octets: {stats.get('out-octets', 'N/A')}\n"
        
        return status_report
    except Exception as e:
        return f"Error getting interface status: {str(e)}"
