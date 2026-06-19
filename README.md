# Cisco NETCONF Automation Suite

A modular Python CLI tool for automating Cisco routers and switches using the **NETCONF** protocol.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Features

- Retrieve interface operational status
- Configure VLANs
- Backup running configuration as XML
- Detect configuration drift against golden config
- Clean, modular, and extensible design
- Supports Cisco IOS XE / CSR1000v (easily adaptable for Nexus)

## 🛠 Tech Stack

- Python 3.8+
- [ncclient](https://github.com/ncclient/ncclient) — NETCONF client library
- lxml + xmltodict — XML parsing and handling
- YANG models (IETF + Cisco native)

## 📁 Project Structure

```bash
cisco-netconf-suite/
├── netconf_suite.py              # Main CLI entry point
├── README.md
├── requirements.txt
├── modules/
│   ├── __init__.py
│   ├── connection.py
│   ├── interfaces.py
│   ├── vlans.py
│   ├── backup.py
│   └── drift.py
├── configs/                      # Backups and golden configs go here
└── filters/                      # Optional XML filters
```

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/cisco-netconf-suite.git
cd cisco-netconf-suite
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Enable NETCONF on Cisco Device (IOS XE)

```bash
configure terminal
netconf-yang
username netconf privilege 15 secret YourStrongPassword
end
write memory
```

### 4. Usage Examples

```bash
# Show help
python netconf_suite.py --help

# Get interface status
python netconf_suite.py --host 192.168.1.1 --username netconf --password cisco interfaces

# Configure VLAN
python netconf_suite.py --host 192.168.1.1 --username netconf --password cisco vlan --vlan-id 100 --name WEB_VLAN

# Backup running config
python netconf_suite.py --host 192.168.1.1 --username netconf --password cisco backup

# Detect drift
python netconf_suite.py --host 192.168.1.1 --username netconf --password cisco drift --golden configs/golden.xml
```

## 🔧 Available Commands

| Command      | Description                          | Extra Options                     |
|--------------|--------------------------------------|-----------------------------------|
| `interfaces` | Show interface status                | —                                 |
| `vlan`       | Create / update VLAN                 | `--vlan-id`, `--name`             |
| `backup`     | Backup running config                | `--output` (default: configs/)    |
| `drift`      | Compare current vs golden config     | `--golden`                        |

## 📝 Important Notes

- **No real device yet?** The script will show connection errors (e.g., "Connection refused"). This is **normal**.
- Always test in a lab environment (GNS3, Cisco CML, DevNet Sandbox, etc.).
- For **Nexus**, use `--device_type nexus` and update VLAN XML if needed.
- Passwords are passed via command line (for learning). Use environment variables or `keyring` in production.

## 🌐 Web Dashboard (New!)

Run a beautiful interactive dashboard:

```bash
streamlit run dashboard.py
```

Features:
- Clean UI with tabs
- Tooltips (?) explaining every field
- **Mock Mode** for learning without real device
- One-click execution of all operations

## Future Enhancements

- Multi-device inventory (CSV/YAML)
- Jinja2 templates for complex configurations
- Better logging and HTML reports
- Secure credential management
- Advanced YANG model browser

## Troubleshooting

- **Connection refused**: NETCONF not enabled or firewall blocking port 830.
- **Authentication failed**: Check username/password and privilege level.
- **XML errors**: Device YANG model may differ — adjust filters accordingly.

---

**Made for Network Automation learning & practice.**

Feel free to open issues or contribute!
