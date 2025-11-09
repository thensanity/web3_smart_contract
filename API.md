# Web3 Smart Contract Project - API Documentation

## ContractInteractor Class

The `ContractInteractor` class provides a high-level interface for interacting with deployed smart contracts.

### Initialization

```python
from scripts.interact import ContractInteractor

# Create interactor instance
interactor = ContractInteractor(network='sepolia')
```

**Parameters:**
- `network` (str): Network to connect to ('mainnet', 'goerli', 'sepolia')

### Utility Methods

#### `get_account_balance() -> float`
Get ETH balance of the connected account.

```python
balance = interactor.get_account_balance()
print(f"Balance: {balance} ETH")
```

#### `get_transaction_status(tx_hash: str) -> dict`
Get status of a transaction.

```python
status = interactor.get_transaction_status("0x...")
print(f"Status: {status['status']}")
```

#### `get_contract_info() -> dict`
Get deployed contract addresses.

```python
contracts = interactor.get_contract_info()
print(f"Token Contract: {contracts['AdvancedToken']}")
```

## AdvancedToken Methods

### Balance Operations

#### `token_balance(address: str) -> int`
Get token balance for an address.

```python
balance = interactor.token_balance("0x...")
print(f"Token balance: {balance}")
```

### Transfer Operations

#### `token_transfer(to_address: str, amount: int) -> str`
Transfer tokens to another address.

```python
tx_hash = interactor.token_transfer("0x...", 1000)
print(f"Transfer tx: {tx_hash}")
```

#### `token_burn(amount: int) -> str`
Burn tokens from your account.

```python
tx_hash = interactor.token_burn(500)
print(f"Burn tx: {tx_hash}")
```

### Admin Operations (Owner Only)

#### `token_mint(to_address: str, amount: int) -> str`
Mint new tokens to an address.

```python
tx_hash = interactor.token_mint("0x...", 10000)
print(f"Mint tx: {tx_hash}")
```

## AdvancedNFT Methods

### Balance Operations

#### `nft_balance(address: str) -> int`
Get NFT balance for an address.

```python
balance = interactor.nft_balance("0x...")
print(f"NFT balance: {balance}")
```

### Ownership Operations

#### `nft_owner(token_id: int) -> str`
Get owner of a specific NFT.

```python
owner = interactor.nft_owner(1)
print(f"Owner: {owner}")
```

#### `nft_token_uri(token_id: int) -> str`
Get metadata URI for a specific NFT.

```python
uri = interactor.nft_token_uri(1)
print(f"Token URI: {uri}")
```

### Admin Operations (Owner Only)

#### `nft_mint(to_address: str, quantity: int = 1) -> str`
Mint new NFTs to an address.

```python
tx_hash = interactor.nft_mint("0x...", 5)
print(f"Mint tx: {tx_hash}")
```

#### `nft_set_token_uri(token_id: int, token_uri: str) -> str`
Set metadata URI for a specific NFT.

```python
tx_hash = interactor.nft_set_token_uri(1, "https://api.example.com/metadata/1")
print(f"Set URI tx: {tx_hash}")
```

## NFTMarketplace Methods

### Listing Operations

#### `marketplace_list_nft(nft_contract: str, token_id: int, price: int, payment_token: str = None) -> str`
List an NFT for sale.

```python
nft_contract = interactor.get_contract_info()['AdvancedNFT']
tx_hash = interactor.marketplace_list_nft(nft_contract, 1, 1000000000000000000)  # 1 ETH
print(f"List tx: {tx_hash}")
```

#### `marketplace_buy_nft(listing_id: int, value: int = 0) -> str`
Buy a listed NFT.

```python
tx_hash = interactor.marketplace_buy_nft(1, 1000000000000000000)  # 1 ETH
print(f"Buy tx: {tx_hash}")
```

#### `marketplace_cancel_listing(listing_id: int) -> str`
Cancel an NFT listing.

```python
tx_hash = interactor.marketplace_cancel_listing(1)
print(f"Cancel tx: {tx_hash}")
```

### Auction Operations

#### `marketplace_create_auction(nft_contract: str, token_id: int, starting_price: int, duration: int, payment_token: str = None) -> str`
Create an auction for an NFT.

```python
nft_contract = interactor.get_contract_info()['AdvancedNFT']
tx_hash = interactor.marketplace_create_auction(
    nft_contract, 1, 500000000000000000, 86400  # 0.5 ETH, 1 day
)
print(f"Create auction tx: {tx_hash}")
```

#### `marketplace_place_bid(auction_id: int, bid_amount: int) -> str`
Place a bid on an auction.

```python
tx_hash = interactor.marketplace_place_bid(1, 600000000000000000)  # 0.6 ETH
print(f"Bid tx: {tx_hash}")
```

## Error Handling

### Common Exceptions

#### `ValueError`
Raised when invalid parameters are provided.

```python
try:
    balance = interactor.token_balance("invalid_address")
except ValueError as e:
    print(f"Error: {e}")
```

#### `Exception`
Raised when contract operations fail.

```python
try:
    tx_hash = interactor.token_mint("0x...", 1000)
except Exception as e:
    print(f"Transaction failed: {e}")
```

### Transaction Status Checking

Always check transaction status after sending:

```python
tx_hash = interactor.token_transfer("0x...", 1000)
status = interactor.get_transaction_status(tx_hash)

if status['status'] == 'success':
    print("Transaction successful!")
elif status['status'] == 'failed':
    print("Transaction failed!")
else:
    print(f"Error: {status.get('message', 'Unknown error')}")
```

## Best Practices

### 1. Always Check Balances

```python
# Check ETH balance before transactions
eth_balance = interactor.get_account_balance()
if eth_balance < 0.01:  # Minimum 0.01 ETH
    print("Insufficient ETH balance")

# Check token balance before transfers
token_balance = interactor.token_balance(interactor.account.address)
if token_balance < amount:
    print("Insufficient token balance")
```

### 2. Handle Gas Estimation

```python
try:
    tx_hash = interactor.token_transfer("0x...", 1000)
except Exception as e:
    if "gas" in str(e).lower():
        print("Gas estimation failed - check contract state")
    else:
        print(f"Other error: {e}")
```

### 3. Use Appropriate Gas Limits

```python
# For simple transfers
gas_limit = 100000

# For complex operations
gas_limit = 300000

# For contract deployments
gas_limit = 500000
```

### 4. Monitor Transaction Status

```python
import time

tx_hash = interactor.token_transfer("0x...", 1000)

# Wait for confirmation
while True:
    status = interactor.get_transaction_status(tx_hash)
    if status['status'] in ['success', 'failed']:
        break
    time.sleep(5)  # Wait 5 seconds

print(f"Transaction {status['status']}")
```

## Examples

### Complete Token Transfer Example

```python
from scripts.interact import ContractInteractor

# Initialize
interactor = ContractInteractor('sepolia')

# Check balances
eth_balance = interactor.get_account_balance()
token_balance = interactor.token_balance(interactor.account.address)

print(f"ETH Balance: {eth_balance:.4f}")
print(f"Token Balance: {token_balance}")

# Transfer tokens
if token_balance > 1000:
    tx_hash = interactor.token_transfer("0x...", 1000)
    print(f"Transfer tx: {tx_hash}")
    
    # Check status
    status = interactor.get_transaction_status(tx_hash)
    print(f"Status: {status['status']}")
```

### Complete NFT Minting Example

```python
from scripts.interact import ContractInteractor

# Initialize
interactor = ContractInteractor('sepolia')

# Mint NFT
tx_hash = interactor.nft_mint("0x...", 1)
print(f"Mint tx: {tx_hash}")

# Check NFT balance
balance = interactor.nft_balance("0x...")
print(f"NFT Balance: {balance}")

# Set token URI
tx_hash = interactor.nft_set_token_uri(1, "https://api.example.com/metadata/1")
print(f"Set URI tx: {tx_hash}")
```

### Complete Marketplace Example

```python
from scripts.interact import ContractInteractor

# Initialize
interactor = ContractInteractor('sepolia')

# Get contract addresses
contracts = interactor.get_contract_info()
nft_contract = contracts['AdvancedNFT']

# List NFT for sale
tx_hash = interactor.marketplace_list_nft(nft_contract, 1, 1000000000000000000)  # 1 ETH
print(f"List tx: {tx_hash}")

# Buy NFT
tx_hash = interactor.marketplace_buy_nft(1, 1000000000000000000)  # 1 ETH
print(f"Buy tx: {tx_hash}")
```

---

For more examples and advanced usage, see the test files in the `tests/` directory.

