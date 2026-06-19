import streamlit as st
import os
import sys
import subprocess
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent))

st.set_page_config(
    page_title="Cisco NETCONF Suite",
    page_icon="🌐",
    layout="wide"
)

st.title("🌐 Cisco NETCONF Automation Dashboard")
st.markdown("**Learn & Automate Cisco Devices via NETCONF**")

# Sidebar for connection settings
st.sidebar.header("🔗 Device Connection")
host = st.sidebar.text_input("Host / IP Address", value="192.168.1.1", help="IP address or hostname of the Cisco device")
port = st.sidebar.number_input("Port", value=830, min_value=1, max_value=65535, help="NETCONF port (default is 830)")
username = st.sidebar.text_input("Username", value="netconf", help="Device username with NETCONF privileges")
password = st.sidebar.text_input("Password", value="cisco", type="password", help="Device password")
device_type = st.sidebar.selectbox("Device Type", ["csr", "iosxe", "nexus"], help="Select your Cisco platform")

mock_mode = st.sidebar.checkbox("🧪 Use Mock Mode (No real device needed)", value=True, help="Simulate responses for learning")

# Tabs for different functions
tab1, tab2, tab3, tab4 = st.tabs(["📡 Interfaces", "🔧 VLAN Config", "💾 Backup", "🔍 Drift Detection"])

with tab1:
    st.subheader("Interface Status")
    st.info("📌 **What it does**: Retrieves operational status of all interfaces (Up/Down, statistics).")
    if st.button("Get Interface Status", type="primary"):
        with st.spinner("Fetching interface data..."):
            try:
                result = subprocess.run([
                    sys.executable, "netconf_suite.py",
                    "--host", host, "--port", str(port),
                    "--username", username, "--password", password,
                    "--device_type", device_type,
                    "interfaces"
                ] + (["--mock"] if mock_mode else []), 
                capture_output=True, text=True, cwd=str(Path(__file__).parent))
                
                st.success("✅ Operation Completed!")
                st.code(result.stdout, language="text")
                if result.stderr:
                    st.error(result.stderr)
            except Exception as e:
                st.error(f"Error: {e}")

with tab2:
    st.subheader("Configure VLAN")
    st.info("📌 **What it does**: Creates or updates a VLAN on the device.")
    vlan_id = st.number_input("VLAN ID", value=100, min_value=1, max_value=4094, help="VLAN number (1-4094)")
    vlan_name = st.text_input("VLAN Name", value="WEB_VLAN", help="Friendly name for the VLAN")
    
    if st.button("Configure VLAN", type="primary"):
        with st.spinner("Applying VLAN configuration..."):
            try:
                result = subprocess.run([
                    sys.executable, "netconf_suite.py",
                    "--host", host, "--port", str(port),
                    "--username", username, "--password", password,
                    "--device_type", device_type,
                    "vlan", "--vlan-id", str(vlan_id), "--name", vlan_name
                ] + (["--mock"] if mock_mode else []), 
                capture_output=True, text=True, cwd=str(Path(__file__).parent))
                
                st.success("✅ VLAN Config Applied!")
                st.code(result.stdout, language="text")
            except Exception as e:
                st.error(f"Error: {e}")

with tab3:
    st.subheader("Backup Running Config")
    st.info("📌 **What it does**: Saves the current running configuration as XML file.")
    output_dir = st.text_input("Output Directory", value="configs", help="Folder where backup will be saved")
    
    if st.button("Backup Configuration", type="primary"):
        with st.spinner("Backing up configuration..."):
            try:
                result = subprocess.run([
                    sys.executable, "netconf_suite.py",
                    "--host", host, "--port", str(port),
                    "--username", username, "--password", password,
                    "--device_type", device_type,
                    "backup", "--output", output_dir
                ] + (["--mock"] if mock_mode else []), 
                capture_output=True, text=True, cwd=str(Path(__file__).parent))
                
                st.success("✅ Backup Completed!")
                st.code(result.stdout, language="text")
            except Exception as e:
                st.error(f"Error: {e}")

with tab4:
    st.subheader("Config Drift Detection")
    st.info("📌 **What it does**: Compares current config with a golden (reference) config.")
    golden_file = st.text_input("Golden Config Path", value="configs/golden.xml", help="Path to your reference/golden config XML")
    
    if st.button("Check for Drift", type="primary"):
        with st.spinner("Comparing configurations..."):
            try:
                result = subprocess.run([
                    sys.executable, "netconf_suite.py",
                    "--host", host, "--port", str(port),
                    "--username", username, "--password", password,
                    "--device_type", device_type,
                    "drift", "--golden", golden_file
                ] + (["--mock"] if mock_mode else []), 
                capture_output=True, text=True, cwd=str(Path(__file__).parent))
                
                st.success("✅ Drift Check Completed!")
                st.code(result.stdout, language="text")
            except Exception as e:
                st.error(f"Error: {e}")

# Footer
st.markdown("---")
st.caption("Cisco NETCONF Automation Suite • Built for Learning & Practice")
st.caption("Use **Mock Mode** when you don't have a real device")
