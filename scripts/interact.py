"""
Smart Contract Interaction Script
Provides easy-to-use functions for interacting with deployed contracts
"""
import json
import os
from web3 import Web3
from eth_account import Account
from config import Config
from typing import Dict, Any, Optional

class ContractInteractor:
    """Handles interaction with deployed smart contracts"""
    
    def __init__(self, network='sepolia'):
        self.network = network
        self.w3 = Config.get_web3_instance(network)
        self.account = Config.get_account()
        self.chain_id = Config.get_chain_id(network)
        
        # Load deployed contracts
        self.contracts = {}
        self.deployed_addresses = {}
        self.load_deployment_info()
        self.load_contract_instances()
    
    def load_deployment_info(self):
        """Load deployment information"""
        filename = f"deployments_{self.network}.json"
        if os.path.exists(filename):
            with open(filename, 'r') as f:
                deployment_info = json.load(f)
                self.deployed_addresses = deployment_info.get('contracts', {})
        else:
            print(f"Warning: Deployment file {filename} not found")
    
    def load_contract_instances(self):
        """Load contract instances for interaction"""
        contracts_dir = "build/contracts"
        
        contract_files = {
            'AdvancedToken': 'AdvancedToken.json',
            'AdvancedNFT': 'AdvancedNFT.json',
            'NFTMarketplace': 'NFTMarketplace.json'
        }
        
        for contract_name, filename in contract_files.items():
            filepath = os.path.join(contracts_dir, filename)
            if os.path.exists(filepath):
                with open(filepath, 'r') as f:
                    artifact = json.load(f)
                    
                if contract_name in self.deployed_addresses:
                    contract_instance = self.w3.eth.contract(
                        address=self.deployed_addresses[contract_name],
                        abi=artifact['abi']
                    )
                    self.contracts[contract_name] = contract_instance
                else:
                    print(f"Warning: {contract_name} not deployed")
    
    def get_contract(self, contract_name: str):
        """Get contract instance"""
        if contract_name not in self.contracts:
            raise ValueError(f"Contract {contract_name} not available")
        return self.contracts[contract_name]
    
    # AdvancedToken interactions
    def token_balance(self, address: str) -> int:
        """Get token balance for address"""
        token = self.get_contract('AdvancedToken')
        return token.functions.balanceOf(address).call()
    
    def token_transfer(self, to_address: str, amount: int) -> str:
        """Transfer tokens"""
        token = self.get_contract('AdvancedToken')
        
        transaction = token.functions.transfer(to_address, amount).build_transaction({
            'from': self.account.address,
            'gas': 100000,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id
        })
        
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.transactionHash.hex()
    
    def token_mint(self, to_address: str, amount: int) -> str:
        """Mint new tokens (owner only)"""
        token = self.get_contract('AdvancedToken')
        
        transaction = token.functions.mint(to_address, amount).build_transaction({
            'from': self.account.address,
            'gas': 200000,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id
        })
        
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.transactionHash.hex()
    
    def token_burn(self, amount: int) -> str:
        """Burn tokens"""
        token = self.get_contract('AdvancedToken')
        
        transaction = token.functions.burn(amount).build_transaction({
            'from': self.account.address,
            'gas': 100000,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id
        })
        
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.transactionHash.hex()
    
    # AdvancedNFT interactions
    def nft_mint(self, to_address: str, quantity: int = 1) -> str:
        """Mint NFT (owner only)"""
        nft = self.get_contract('AdvancedNFT')
        
        transaction = nft.functions.ownerMint(to_address, quantity).build_transaction({
            'from': self.account.address,
            'gas': 300000,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id
        })
        
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.transactionHash.hex()
    
    def nft_balance(self, address: str) -> int:
        """Get NFT balance for address"""
        nft = self.get_contract('AdvancedNFT')
        return nft.functions.balanceOf(address).call()
    
    def nft_owner(self, token_id: int) -> str:
        """Get NFT owner"""
        nft = self.get_contract('AdvancedNFT')
        return nft.functions.ownerOf(token_id).call()
    
    def nft_token_uri(self, token_id: int) -> str:
        """Get NFT token URI"""
        nft = self.get_contract('AdvancedNFT')
        return nft.functions.tokenURI(token_id).call()
    
    def nft_set_token_uri(self, token_id: int, token_uri: str) -> str:
        """Set NFT token URI (owner only)"""
        nft = self.get_contract('AdvancedNFT')
        
        transaction = nft.functions.setTokenURI(token_id, token_uri).build_transaction({
            'from': self.account.address,
            'gas': 100000,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id
        })
        
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.transactionHash.hex()
    
    # NFTMarketplace interactions
    def marketplace_list_nft(self, nft_contract: str, token_id: int, price: int, payment_token: str = None) -> str:
        """List NFT for sale"""
        marketplace = self.get_contract('NFTMarketplace')
        
        if payment_token is None:
            payment_token = "0x0000000000000000000000000000000000000000"  # ETH
        
        transaction = marketplace.functions.listNFT(
            nft_contract, token_id, price, payment_token
        ).build_transaction({
            'from': self.account.address,
            'gas': 200000,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id
        })
        
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.transactionHash.hex()
    
    def marketplace_buy_nft(self, listing_id: int, value: int = 0) -> str:
        """Buy listed NFT"""
        marketplace = self.get_contract('NFTMarketplace')
        
        transaction = marketplace.functions.buyNFT(listing_id).build_transaction({
            'from': self.account.address,
            'gas': 200000,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id,
            'value': value
        })
        
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.transactionHash.hex()
    
    def marketplace_cancel_listing(self, listing_id: int) -> str:
        """Cancel NFT listing"""
        marketplace = self.get_contract('NFTMarketplace')
        
        transaction = marketplace.functions.cancelListing(listing_id).build_transaction({
            'from': self.account.address,
            'gas': 100000,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id
        })
        
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.transactionHash.hex()
    
    def marketplace_create_auction(self, nft_contract: str, token_id: int, starting_price: int, duration: int, payment_token: str = None) -> str:
        """Create NFT auction"""
        marketplace = self.get_contract('NFTMarketplace')
        
        if payment_token is None:
            payment_token = "0x0000000000000000000000000000000000000000"  # ETH
        
        transaction = marketplace.functions.createAuction(
            nft_contract, token_id, starting_price, duration, payment_token
        ).build_transaction({
            'from': self.account.address,
            'gas': 300000,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id
        })
        
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.transactionHash.hex()
    
    def marketplace_place_bid(self, auction_id: int, bid_amount: int) -> str:
        """Place bid on auction"""
        marketplace = self.get_contract('NFTMarketplace')
        
        transaction = marketplace.functions.placeBid(auction_id).build_transaction({
            'from': self.account.address,
            'gas': 150000,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id,
            'value': bid_amount
        })
        
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        return receipt.transactionHash.hex()
    
    # Utility functions
    def get_account_balance(self) -> float:
        """Get ETH balance of account"""
        balance_wei = self.w3.eth.get_balance(self.account.address)
        return self.w3.from_wei(balance_wei, 'ether')
    
    def get_transaction_status(self, tx_hash: str) -> Dict[str, Any]:
        """Get transaction status"""
        try:
            receipt = self.w3.eth.get_transaction_receipt(tx_hash)
            return {
                'status': 'success' if receipt.status == 1 else 'failed',
                'gas_used': receipt.gasUsed,
                'block_number': receipt.blockNumber,
                'transaction_hash': tx_hash
            }
        except Exception as e:
            return {'status': 'error', 'message': str(e)}
    
    def get_contract_info(self) -> Dict[str, str]:
        """Get deployed contract addresses"""
        return self.deployed_addresses.copy()

def main():
    """Example usage of ContractInteractor"""
    interactor = ContractInteractor('sepolia')
    
    print("🔗 Contract Interactor Demo")
    print("=" * 30)
    
    # Show account info
    print(f"Account: {interactor.account.address}")
    print(f"Balance: {interactor.get_account_balance():.4f} ETH")
    
    # Show deployed contracts
    print("\n📋 Deployed Contracts:")
    contracts = interactor.get_contract_info()
    for name, address in contracts.items():
        print(f"   {name}: {address}")
    
    # Example interactions (uncomment to use)
    # print("\n🪙 Token Operations:")
    # balance = interactor.token_balance(interactor.account.address)
    # print(f"Token balance: {balance}")
    
    # print("\n🎨 NFT Operations:")
    # nft_balance = interactor.nft_balance(interactor.account.address)
    # print(f"NFT balance: {nft_balance}")

if __name__ == "__main__":
    main()

