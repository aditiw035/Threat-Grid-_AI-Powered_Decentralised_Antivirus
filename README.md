# 🛡️ Hive-Mind Defense: Decentralized Threat Detection System
 
A decentralized cybersecurity system that combines **Machine Learning** and **Blockchain** to detect malware and share threat intelligence instantly across connected systems, with no central server.
 
**Authors:** Aditya Yeola, Aditi Waghulde
 
---
 
## 📌 Problem
 
Traditional security tools rely on centralized servers and signature databases. They are slow to detect new malware and zero-day attacks, and there is a delay between spotting a threat and distributing updates worldwide. In that gap, malware spreads.
 
## 🎯 Objectives
 
- Build a decentralized malware detection system
- Use Machine Learning to identify malicious files
- Share threat intelligence instantly using blockchain
- Reduce dependency on centralized security servers
- Provide faster protection against zero-day attacks
 
## 💡 Solution
 
Hive-Mind Defense scans files, classifies them with a Random Forest model, and publishes the hashes of detected malware to a blockchain smart contract. Every connected node can then check against the shared ledger and block known threats immediately.
 
### Key Features
 
- 🌐 Decentralized threat sharing
- 🔒 Immutable, blockchain-based records
- 🤖 AI-powered malware detection
- 🕵️ Privacy-first approach (only hashes are shared, not files)
 
## ⚙️ How It Works
 
```
User Uploads File
        ↓
   File Scanning
        ↓
PE Header Feature Extraction
        ↓
Random Forest Prediction
        ↓
  ┌─────┴──────┐
SAFE         MALWARE
  ↓              ↓
Allow Access   Generate Hash
                 ↓
           Upload Hash to Blockchain
                 ↓
         Share Threat Across Network
```
 
## 🧰 Tech Stack
 
| Category | Tools |
|---|---|
| Languages | Python, Solidity |
| AI / ML | Random Forest, Scikit-Learn, Pandas |
| Blockchain | Ethereum / Polygon Testnet, Smart Contracts, Web3.py |
| Frontend | Streamlit |
| Concepts | Malware Detection, Threat Intelligence, PE Header Analysis, Blockchain Security |
 
## 🚀 Getting Started
 
> Update the file names and commands below to match your repository.
 
```bash
# Clone the repository
git clone <your-repo-url>
cd <your-repo-folder>
 
# Install dependencies
pip install -r requirements.txt
 
# Run the Streamlit dashboard
streamlit run app.py
```
 
You will also need to configure your blockchain connection (testnet RPC URL, wallet/private key, and deployed contract address), preferably through environment variables or a `.env` file. **Never commit private keys.**
 
## 📊 Output
 
1. Files are scanned and labelled as safe or malicious.
2. Malware hashes are uploaded to the blockchain.
3. Connected systems receive instant threat updates.
4. The Streamlit dashboard (**Threat-Grid: Protected Node**) shows the analysis results, including an "Immunity Triggered" alert when a file matches a hash already in the decentralized registry.
 
## ✅ Results
 
- AI-based malware classification
- Blockchain-enabled threat sharing
- Reduced dependency on centralized databases
- Faster response to emerging threats
- Privacy-preserving security mechanisms
 
## 🔮 Future Enhancements
 
- Real-time distributed node synchronization
- Advanced deep learning malware analysis
- Large-scale enterprise deployment
- Cloud-based security integration
 
## 📄 License
 
Add your license here (e.g., MIT).
 
