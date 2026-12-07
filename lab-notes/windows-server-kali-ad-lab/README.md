# 🖥️ Windows Server & Kali Linux — Active Directory Lab

### Practical Lab Environment for AD-AttackPath Research

**Research Project:** AD-AttackPath
**Institution:** King Fahd University of Petroleum and Minerals (KFUPM)

---

## 📖 Overview

This lab documents the practical Windows Server and Kali Linux environment established alongside the AD-AttackPath research project.

The environment was designed to provide a virtualized Active Directory lab for understanding Windows domain infrastructure, network connectivity, and security-relevant relationships.

The practical lab is documented separately from the synthetic ADSynth experiments used for quantitative research evaluation.

## 🏗️ Lab Architecture

The environment was configured using Oracle VirtualBox with an isolated Internal Network.


### Network Topology

The following diagram illustrates the virtualized
Windows Server and Kali Linux lab architecture.

![AD Lab Network Topology](ad_lab_network_topology.png)


| Component | Configuration |
|---|---|
| Hypervisor | Oracle VirtualBox |
| Windows Server | Windows Server 2025 |
| Windows Server hostname | `DC01` |
| Windows Server IP | `10.10.50.10` |
| Kali Linux IP | `10.10.50.20` |
| Network name | `AD-LAB` |
| Network mode | Internal Network |
| Subnet | `10.10.50.0/24` |
| Intended domain | `adlab.test` |

## 🪟 Windows Server Configuration

The Windows Server virtual machine was prepared as the Windows-based component of the lab.

Documented activities:

- Windows Server 2025 ISO installation.
- Virtual machine configuration in VirtualBox.
- Server hostname configuration as `DC01`.
- Static network configuration.
- Active Directory Domain Services (AD DS) role installation.

The domain name `adlab.test` was used in the lab configuration. Final domain-controller promotion status requires independent verification.

## 🐉 Kali Linux Configuration

Kali Linux was configured as the Linux-based system in the lab.

Documented network configuration:

- IP address: `10.10.50.20`
- Subnet mask: `255.255.255.0`
- VirtualBox network: `AD-LAB`

## 🌐 Network Connectivity

Both virtual machines were connected through the same VirtualBox Internal Network.

Connectivity was checked using ICMP ping.

**Recorded connectivity result:**

- Packets transmitted: 4
- Packets received: 4
- Packet loss: 0%

ARP connectivity was also inspected during network troubleshooting.

A scoped Windows Firewall ICMP rule was enabled to permit the connectivity test.

## 🔧 Tools and Technologies

| Technology | Purpose |
|---|---|
| Oracle VirtualBox | Virtual machine virtualization |
| Windows Server 2025 | Windows server environment |
| Active Directory Domain Services | Domain infrastructure |
| Kali Linux | Linux-based lab system |
| ICMP | Network connectivity verification |
| ARP | Local network address resolution |

## ⚠️ Verification Status

The following activities are documented from the available lab records:

- Windows Server installation.
- VirtualBox network configuration.
- Static IP configuration.
- Successful Kali-to-Windows network connectivity.
- AD DS role installation.

The following details are not independently verified in the available records:

- Successful promotion of `DC01` into the `adlab.test` domain.
- Domain authentication from Kali Linux.
- Active Directory enumeration.
- BloodHound data collection.
- Nmap or NetExec assessment results.

These activities are intentionally not presented as completed experiments.

## 🔬 Relationship to AD-AttackPath Research

This practical environment complements the broader Active Directory security research project.

The quantitative research experiments use synthetic ADSynth graphs to investigate:

1. Structural exposure-ranking stability.
2. Relationship-category sensitivity.
3. Graph-level machine learning evaluation.

The Windows Server and Kali Linux environment represents a separate practical lab component. Its configuration and connectivity observations should not be interpreted as empirical validation of the synthetic graph results.

## 🔐 Lab Isolation and Safety

The environment was configured using a VirtualBox Internal Network.

The lab is intended for controlled academic learning and authorized security experimentation. No production Active Directory infrastructure was targeted or modified.

## 👨‍💻 Author

**Zaeem Ahmad**

King Fahd University of Petroleum and Minerals (KFUPM)
Dhahran, Saudi Arabia