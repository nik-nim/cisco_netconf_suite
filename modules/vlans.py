from ncclient.xml_ import to_ele
import xmltodict

def configure_vlan(m, vlan_id, name=None):
    """
    Configure a VLAN on Cisco device using NETCONF.
    Example for IOS XE / CSR.
    """
    vlan_name = name or f"VLAN{vlan_id}"
    
    # Cisco native YANG for VLAN config (adjust for specific device)
    config_xml = f"""
    <config>
        <native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native">
            <vlan>
                <vlan-list>
                    <id>{vlan_id}</id>
                    <name>{vlan_name}</name>
                </vlan-list>
            </vlan>
        </native>
    </config>
    """
    
    try:
        reply = m.edit_config(target='running', config=config_xml)
        if reply.ok:
            return f"VLAN {vlan_id} configured successfully."
        else:
            return f"Failed to configure VLAN: {reply}"
    except Exception as e:
        return f"Error configuring VLAN: {str(e)}"
