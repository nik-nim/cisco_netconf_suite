from ncclient import manager

def connect_to_device(device):
    """
    Establish NETCONF connection to the device.
    """
    return manager.connect(
        host=device['host'],
        port=device['port'],
        username=device['username'],
        password=device['password'],
        hostkey_verify=device.get('hostkey_verify', False),
        device_params=device.get('device_params', {'name': 'default'})
    )
