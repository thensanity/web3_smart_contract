# Web3 Smart Contract Project - Quick Start Guide

## 🚀 Quick Start

### 1. Install Dependencies

```bash
# Install Python dependencies
pip install -r requirements.txt

# Install Solidity compiler
npm install -g solc
```

### 2. Configure Environment

```bash
# Copy environment template
cp env_example.txt .env

# Edit .env with your settings
# - Add your private key
# - Add your Infura/Alchemy RPC URLs
# - Configure gas settings
```

### 3. Compile Contracts

```bash
python scripts/compile.py
```

### 4. Deploy Contracts

```bash
# Deploy to Sepolia testnet
python scripts/deploy.py --network sepolia
```

### 5. Interact with Contracts

```python
from scripts.interact import ContractInteractor

# Create interactor
interactor = ContractInteractor('sepolia')

# Check balance
balance = interactor.get_account_balance()
print(f"Balance: {balance} ETH")

# Get contract addresses
contracts = interactor.get_contract_info()
print(f"Token Contract: {contracts['AdvancedToken']}")
```

## 📋 Contract Addresses

After deployment, your contracts will be available at:

- **AdvancedToken**: `0x...`
- **AdvancedNFT**: `0x...`
- **NFTMarketplace**: `0x...`

## 🔧 Common Operations

### Token Operations

```python
# Check token balance
balance = interactor.token_balance(address)

# Transfer tokens
tx_hash = interactor.token_transfer(to_address, amount)

# Mint tokens (owner only)
tx_hash = interactor.token_mint(to_address, amount)
```

### NFT Operations

```python
# Mint NFT (owner only)
tx_hash = interactor.nft_mint(to_address, quantity=1)

# Check NFT balance
balance = interactor.nft_balance(address)

# Set token URI
tx_hash = interactor.nft_set_token_uri(token_id, "https://...")
```

### Marketplace Operations

```python
# List NFT for sale
tx_hash = interactor.marketplace_list_nft(nft_contract, token_id, price)

# Buy NFT
tx_hash = interactor.marketplace_buy_nft(listing_id)

# Create auction
tx_hash = interactor.marketplace_create_auction(nft_contract, token_id, starting_price, duration)
```

## 🧪 Testing

```bash
# Run all tests
python -m pytest tests/test_contracts.py -v

# Run specific tests
python -m pytest tests/test_contracts.py::TestAdvancedToken -v
```

## 📊 Gas Analysis

```bash
# Generate gas report
python scripts/gas_optimizer.py --report

# Analyze specific contract
python scripts/gas_optimizer.py --contract AdvancedToken
```

## 🆘 Troubleshooting

### Common Issues

1. **"Contract not found"**
   - Make sure contracts are compiled first
   - Check if deployment was successful

2. **"Insufficient funds"**
   - Check your account balance
   - Ensure you have enough ETH for gas

3. **"Not owner"**
   - Some functions require owner privileges
   - Use the account that deployed the contracts

4. **"Gas estimation failed"**
   - Check contract state
   - Verify function parameters
   - Ensure contract is not paused

### Getting Help

- Check the full README.md for detailed documentation
- Review test cases for usage examples
- Create an issue on GitHub for bugs

## 🔗 Useful Links

- [Ethereum Documentation](https://ethereum.org/developers/)
- [Web3.py Documentation](https://web3py.readthedocs.io/)
- [OpenZeppelin Contracts](https://docs.openzeppelin.com/contracts/)
- [Solidity Documentation](https://docs.soliditylang.org/)

---

**Happy coding! 🎉**

