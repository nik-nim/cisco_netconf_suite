#!/usr/bin/env python3
"""
Cisco NETCONF Automation Suite
Main script to manage Cisco devices via NETCONF.
"""

import argparse
import sys
import os
from modules.connection import connect_to_device
from modules.interfaces import get_interface_status
from modules.vlans import configure_vlan
from modules.backup import backup_running_config
from modules.drift import detect_config_drift
from modules.mock import (
    mock_get_interface_status,
    mock_configure_vlan,
    mock_backup_config,
    mock_detect_drift
)

def main():
    parser = argparse.ArgumentParser(description="Cisco NETCONF Automation Suite")
    parser.add_argument('--host', required=True, help='Device IP or hostname')
    parser.add_argument('--port', type=int, default=830, help='NETCONF port (default 830)')
    parser.add_argument('--username', required=True, help='Username')
    parser.add_argument('--password', required=True, help='Password')
    parser.add_argument('--device_type', default='csr', choices=['csr', 'nexus', 'iosxe'], help='Device type')
    parser.add_argument('--mock', action='store_true', help='Run in mock/testing mode (no real device needed)')
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Interface status
    int_parser = subparsers.add_parser('interfaces', help='Get interface status')
    
    # Configure VLAN
    vlan_parser = subparsers.add_parser('vlan', help='Configure VLAN')
    vlan_parser.add_argument('--vlan-id', type=int, required=True, help='VLAN ID')
    vlan_parser.add_argument('--name', help='VLAN name')
    
    # Backup config
    backup_parser = subparsers.add_parser('backup', help='Backup running config')
    backup_parser.add_argument('--output', default='configs/', help='Output directory')
    
    # Detect drift
    drift_parser = subparsers.add_parser('drift', help='Detect config drift')
    drift_parser.add_argument('--golden', required=True, help='Path to golden config XML')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    if args.mock:
        print(f"🧪 Running in MOCK mode for {args.host}")
        
        if args.command == 'interfaces':
            print(mock_get_interface_status())
        elif args.command == 'vlan':
            print(mock_configure_vlan(args.vlan_id, args.name))
        elif args.command == 'backup':
            print(mock_backup_config(args.host))
        elif args.command == 'drift':
            print(mock_detect_drift())
        
    else:
        device = {
            'host': args.host,
            'port': args.port,
            'username': args.username,
            'password': args.password,
            'hostkey_verify': False,
            'device_params': {'name': args.device_type}
        }
        
        try:
            with connect_to_device(device) as m:
                print(f"✅ Connected to {args.host}")
                
                if args.command == 'interfaces':
                    status = get_interface_status(m)
                    print(status)
                
                elif args.command == 'vlan':
                    result = configure_vlan(m, args.vlan_id, args.name)
                    print(result)
                
                elif args.command == 'backup':
                    backup_running_config(m, args.output, args.host)
                    print(f"Backup completed for {args.host}")
                
                elif args.command == 'drift':
                    result = detect_config_drift(m, args.golden)
                    print(result)
        
        except Exception as e:
            print(f"❌ Error: {str(e)}")
            sys.exit(1)

if __name__ == "__main__":
    main()
