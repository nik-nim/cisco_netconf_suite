import xmltodict
from lxml import etree

def detect_config_drift(m, golden_config_path):
    """
    Detect config drift by comparing current running config with golden config.
    """
    try:
        # Get current config
        current_reply = m.get_config(source='running')
        current_xml = current_reply.data_xml
        current_dict = xmltodict.parse(current_xml)
        
        # Load golden config
        with open(golden_config_path, 'r') as f:
            golden_xml = f.read()
        golden_dict = xmltodict.parse(golden_xml)
        
        # Simple comparison (can be enhanced with deep diff)
        if current_dict == golden_dict:
            return "No config drift detected. Configurations match."
        else:
            return "Config drift detected! Current config differs from golden config."
            # TODO: Implement detailed diff
    except Exception as e:
        return f"Error detecting drift: {str(e)}"
