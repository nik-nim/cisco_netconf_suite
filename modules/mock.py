"""Mock responses for testing without real device"""

def mock_get_interface_status():
    return """Interface Status:
- GigabitEthernet1: up
  In Octets: 12345678, Out Octets: 87654321
- GigabitEthernet2: down
- Loopback0: up"""

def mock_configure_vlan(vlan_id, name):
    return f"VLAN {vlan_id} ({name}) configured successfully (Mock Mode)."

def mock_backup_config(hostname):
    return f"Backup saved to configs/{hostname}_running_config.xml (Mock Mode)"

def mock_detect_drift():
    return "No config drift detected. Configurations match. (Mock Mode)"
