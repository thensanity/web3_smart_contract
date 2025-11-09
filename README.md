# Web3 Smart Contract Project

A comprehensive Web3 smart contract project with advanced features, built using Python and Solidity. This project includes multiple smart contracts with advanced functionality, deployment scripts, testing framework, and utilities.

## 🚀 Features

### Smart Contracts

#### 1. AdvancedToken (ERC20)
- **Snapshot functionality** - Take snapshots of token balances at specific points
- **Burnable tokens** - Users can burn their own tokens
- **Pausable transfers** - Owner can pause/unpause token transfers
- **Fee system** - Configurable transfer and burn fees
- **Whitelist/Blacklist** - Control who can transfer tokens
- **Batch operations** - Transfer to multiple addresses at once
- **Reentrancy protection** - Secure against reentrancy attacks

#### 2. AdvancedNFT (ERC721)
- **Enumerable tokens** - Query tokens by owner
- **URI storage** - Store metadata URIs for each token
- **Burnable NFTs** - Users can burn their own NFTs
- **Royalty system** - Automatic royalty payments
- **Batch minting** - Mint multiple NFTs at once
- **Whitelist presale** - Controlled presale functionality
- **Pausable transfers** - Owner can pause/unpause NFT transfers

#### 3. NFTMarketplace
- **Buy/Sell NFTs** - Standard marketplace functionality
- **Auction system** - Create and participate in NFT auctions
- **Offer system** - Make offers on NFTs
- **Multi-token support** - Support for ETH and ERC20 tokens
- **Escrow functionality** - Secure transaction handling
- **Fee management** - Configurable platform fees

### Python Tools

#### 1. Deployment Script (`scripts/deploy.py`)
- Deploy all contracts to specified networks
- Automatic gas estimation
- Transaction verification
- Deployment information storage

#### 2. Interaction Script (`scripts/interact.py`)
- Easy-to-use functions for contract interaction
- Token operations (transfer, mint, burn)
- NFT operations (mint, transfer, set URI)
- Marketplace operations (list, buy, auction, offer)

#### 3. Compilation Script (`scripts/compile.py`)
- Compile Solidity contracts
- Generate contract artifacts
- Error handling and reporting

#### 4. Gas Optimizer (`scripts/gas_optimizer.py`)
- Analyze gas usage
- Provide optimization recommendations
- Estimate transaction costs

#### 5. Testing Framework (`tests/test_contracts.py`)
- Comprehensive test suite
- Unit tests for all contracts
- Integration tests
- Security tests

## 📁 Project Structure

```
web3_smart_contract/
├── contracts/                 # Solidity smart contracts
│   ├── AdvancedToken.sol     # Advanced ERC20 token
│   ├── AdvancedNFT.sol       # Advanced ERC721 NFT
│   └── NFTMarketplace.sol    # NFT marketplace
├── scripts/                   # Python scripts
│   ├── deploy.py             # Deployment script
│   ├── interact.py           # Interaction script
│   ├── compile.py            # Compilation script
│   └── gas_optimizer.py     # Gas optimization
├── tests/                     # Test files
│   └── test_contracts.py     # Contract tests
├── build/                     # Compiled contracts (generated)
│   └── contracts/
├── config.py                  # Configuration settings
├── requirements.txt           # Python dependencies
├── env_example.txt            # Environment variables example
└── README.md                  # This file
```

## 🛠️ Installation

### Prerequisites

1. **Python 3.8+**
2. **Node.js** (for solc compiler)
3. **Git**

### Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd web3_smart_contract
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Solidity compiler**
   ```bash
   npm install -g solc
   ```

4. **Set up environment variables**
   ```bash
   cp env_example.txt .env
   # Edit .env with your configuration
   ```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
# Ethereum Network Configuration
ETHEREUM_RPC_URL=https://mainnet.infura.io/v3/YOUR_PROJECT_ID
GOERLI_RPC_URL=https://goerli.infura.io/v3/YOUR_PROJECT_ID
SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_PROJECT_ID

# Private Key (NEVER commit this to version control)
PRIVATE_KEY=your_private_key_here

# Contract Addresses (will be populated after deployment)
TOKEN_CONTRACT_ADDRESS=
NFT_CONTRACT_ADDRESS=
MARKETPLACE_CONTRACT_ADDRESS=

# Gas Configuration
GAS_LIMIT=500000
GAS_PRICE=20000000000

# IPFS Configuration (for NFT metadata)
IPFS_GATEWAY=https://ipfs.io/ipfs/
```

### Network Configuration

The project supports multiple networks:
- **Mainnet** - Ethereum mainnet
- **Goerli** - Goerli testnet
- **Sepolia** - Sepolia testnet

## 🚀 Usage

### 1. Compile Contracts

```bash
python scripts/compile.py
```

### 2. Deploy Contracts

```bash
# Deploy to Sepolia testnet
python scripts/deploy.py --network sepolia

# Deploy to Goerli testnet
python scripts/deploy.py --network goerli

# Deploy with verification
python scripts/deploy.py --network sepolia --verify
```

### 3. Interact with Contracts

```python
from scripts.interact import ContractInteractor

# Create interactor instance
interactor = ContractInteractor('sepolia')

# Get account balance
balance = interactor.get_account_balance()
print(f"Balance: {balance} ETH")

# Token operations
token_balance = interactor.token_balance(interactor.account.address)
print(f"Token balance: {token_balance}")

# NFT operations
nft_balance = interactor.nft_balance(interactor.account.address)
print(f"NFT balance: {nft_balance}")

# Marketplace operations
nft_contract = interactor.get_contract_info()['AdvancedNFT']
tx_hash = interactor.marketplace_list_nft(nft_contract, 1, 1000000000000000000)  # 1 ETH
```

### 4. Run Tests

```bash
# Run all tests
python -m pytest tests/test_contracts.py -v

# Run specific test class
python -m pytest tests/test_contracts.py::TestAdvancedToken -v
```

### 5. Gas Optimization

```bash
# Generate gas report
python scripts/gas_optimizer.py --report

# Analyze specific contract
python scripts/gas_optimizer.py --contract AdvancedToken
```

## 🔧 Advanced Features

### Token Features

#### Snapshot Functionality
```python
# Take snapshot
tx_hash = interactor.token_snapshot()

# Get balance at snapshot
balance = interactor.get_balance_at_snapshot(address, snapshot_id)
```

#### Fee System
```python
# Update fees (owner only)
tx_hash = interactor.update_fees(transfer_fee=50, burn_fee=10)  # 0.5% and 0.1%
```

#### Whitelist Management
```python
# Add to whitelist
tx_hash = interactor.update_whitelist(address, True)

# Batch whitelist update
addresses = [address1, address2, address3]
statuses = [True, True, False]
tx_hash = interactor.batch_update_whitelist(addresses, statuses)
```

### NFT Features

#### Batch Minting
```python
# Mint multiple NFTs
tx_hash = interactor.nft_mint(address, quantity=5)
```

#### Royalty System
```python
# Update royalty settings
tx_hash = interactor.update_royalty(percentage=500, recipient=address)  # 5%
```

#### Presale Functionality
```python
# Enable public minting
tx_hash = interactor.toggle_public_minting()

# Whitelist minting
tx_hash = interactor.whitelist_mint(quantity=3)
```

### Marketplace Features

#### Auction System
```python
# Create auction
tx_hash = interactor.marketplace_create_auction(
    nft_contract=nft_address,
    token_id=1,
    starting_price=1000000000000000000,  # 1 ETH
    duration=86400,  # 1 day
    payment_token="0x0000000000000000000000000000000000000000"  # ETH
)

# Place bid
tx_hash = interactor.marketplace_place_bid(auction_id=1, bid_amount=1100000000000000000)  # 1.1 ETH
```

#### Offer System
```python
# Make offer
tx_hash = interactor.marketplace_make_offer(
    nft_contract=nft_address,
    token_id=1,
    amount=900000000000000000,  # 0.9 ETH
    payment_token="0x0000000000000000000000000000000000000000",
    expiration_time=int(time.time()) + 86400  # 1 day
)

# Accept offer
tx_hash = interactor.marketplace_accept_offer(offer_id=1)
```

## 🧪 Testing

The project includes comprehensive tests covering:

- **Unit Tests** - Individual contract functions
- **Integration Tests** - Contract interactions
- **Security Tests** - Access control and reentrancy protection
- **Gas Tests** - Gas usage optimization

### Running Tests

```bash
# Run all tests
pytest tests/test_contracts.py -v

# Run specific test class
pytest tests/test_contracts.py::TestAdvancedToken -v

# Run with coverage
pytest tests/test_contracts.py --cov=scripts --cov-report=html
```

## 🔒 Security Features

### Access Control
- Owner-only functions for critical operations
- Role-based access control
- Whitelist/blacklist functionality

### Reentrancy Protection
- ReentrancyGuard modifier on all external functions
- Secure state management

### Pausable Operations
- Emergency pause functionality
- Controlled contract operations

### Fee Management
- Configurable fee structures
- Secure fee collection

## 📊 Gas Optimization

### Optimization Techniques
- Efficient storage packing
- Minimal external calls
- Optimized function parameters
- Library usage for reusable code

### Gas Analysis Tools
- Contract size analysis
- Function gas estimation
- Transaction cost calculation
- Optimization recommendations

## 🌐 Network Support

### Supported Networks
- **Ethereum Mainnet** - Production deployment
- **Goerli Testnet** - Testing and development
- **Sepolia Testnet** - Testing and development

### Network Configuration
- Automatic network detection
- Configurable RPC endpoints
- Chain ID validation

## 📝 API Reference

### ContractInteractor Class

#### Token Operations
- `token_balance(address)` - Get token balance
- `token_transfer(to, amount)` - Transfer tokens
- `token_mint(to, amount)` - Mint tokens (owner only)
- `token_burn(amount)` - Burn tokens

#### NFT Operations
- `nft_balance(address)` - Get NFT balance
- `nft_mint(to, quantity)` - Mint NFTs (owner only)
- `nft_owner(token_id)` - Get NFT owner
- `nft_token_uri(token_id)` - Get NFT metadata URI

#### Marketplace Operations
- `marketplace_list_nft(nft_contract, token_id, price)` - List NFT for sale
- `marketplace_buy_nft(listing_id)` - Buy listed NFT
- `marketplace_create_auction(...)` - Create auction
- `marketplace_place_bid(auction_id, amount)` - Place bid

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Run the test suite
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Review the test cases for examples

## 🔮 Future Enhancements

- Layer 2 integration (Polygon, Arbitrum)
- Cross-chain functionality
- Advanced analytics dashboard
- Automated testing on multiple networks
- Gas price monitoring and optimization
- Contract upgrade mechanisms

---

**⚠️ Disclaimer**: This is a development project. Always test thoroughly on testnets before deploying to mainnet. Use at your own risk.

