"""
Configuration settings for the Web3 smart contract project.
"""
import os
from dotenv import load_dotenv
from web3 import Web3
from eth_account import Account

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for the smart contract project."""
    
    # Network configurations
    NETWORKS = {
        'mainnet': {
            'rpc_url': os.getenv('ETHEREUM_RPC_URL'),
            'chain_id': 1,
            'name': 'Ethereum Mainnet'
        },
        'goerli': {
            'rpc_url': os.getenv('GOERLI_RPC_URL'),
            'chain_id': 5,
            'name': 'Goerli Testnet'
        },
        'sepolia': {
            'rpc_url': os.getenv('SEPOLIA_RPC_URL'),
            'chain_id': 11155111,
            'name': 'Sepolia Testnet'
        }
    }
    
    # Gas settings
    GAS_LIMIT = int(os.getenv('GAS_LIMIT', 500000))
    GAS_PRICE = int(os.getenv('GAS_PRICE', 20000000000))  # 20 gwei
    
    # Contract addresses
    TOKEN_CONTRACT_ADDRESS = os.getenv('TOKEN_CONTRACT_ADDRESS')
    NFT_CONTRACT_ADDRESS = os.getenv('NFT_CONTRACT_ADDRESS')
    MARKETPLACE_CONTRACT_ADDRESS = os.getenv('MARKETPLACE_CONTRACT_ADDRESS')
    
    # IPFS settings
    IPFS_GATEWAY = os.getenv('IPFS_GATEWAY', 'https://ipfs.io/ipfs/')
    
    @classmethod
    def get_web3_instance(cls, network='sepolia'):
        """Get Web3 instance for specified network."""
        if network not in cls.NETWORKS:
            raise ValueError(f"Network {network} not supported")
        
        rpc_url = cls.NETWORKS[network]['rpc_url']
        if not rpc_url:
            raise ValueError(f"RPC URL not configured for {network}")
        
        return Web3(Web3.HTTPProvider(rpc_url))
    
    @classmethod
    def get_account(cls, private_key=None):
        """Get account from private key."""
        if private_key is None:
            private_key = os.getenv('PRIVATE_KEY')
        
        if not private_key:
            raise ValueError("Private key not provided")
        
        return Account.from_key(private_key)
    
    @classmethod
    def get_chain_id(cls, network='sepolia'):
        """Get chain ID for specified network."""
        return cls.NETWORKS[network]['chain_id']

