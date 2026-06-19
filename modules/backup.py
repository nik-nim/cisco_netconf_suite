import os
from lxml import etree

def backup_running_config(m, output_dir, hostname):
    """
    Backup running configuration to XML file.
    """
    try:
        reply = m.get_config(source='running')
        config_xml = reply.data_xml
        
        # Pretty print
        parsed = etree.fromstring(config_xml)
        pretty_xml = etree.tostring(parsed, pretty_print=True, encoding='unicode')
        
        os.makedirs(output_dir, exist_ok=True)
        backup_file = os.path.join(output_dir, f"{hostname}_running_config.xml")
        
        with open(backup_file, 'w') as f:
            f.write(pretty_xml)
        
        return f"Backup saved to {backup_file}"
    except Exception as e:
        return f"Error backing up config: {str(e)}"
