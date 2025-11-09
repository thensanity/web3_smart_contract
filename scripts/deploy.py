"""
Smart Contract Deployment Script
Deploys all contracts to the specified network
"""
import json
import os
from web3 import Web3
from eth_account import Account
from config import Config
import time

class ContractDeployer:
    """Handles smart contract deployment"""
    
    def __init__(self, network='sepolia'):
        self.network = network
        self.w3 = Config.get_web3_instance(network)
        self.account = Config.get_account()
        self.chain_id = Config.get_chain_id(network)
        
        # Contract artifacts (compiled contracts)
        self.contracts = {}
        self.deployed_addresses = {}
        
    def load_contract_artifacts(self):
        """Load compiled contract artifacts"""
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
                    self.contracts[contract_name] = {
                        'abi': artifact['abi'],
                        'bytecode': artifact['bytecode']
                    }
            else:
                print(f"Warning: Contract artifact {filename} not found")
    
    def deploy_contract(self, contract_name, constructor_args=None):
        """Deploy a single contract"""
        if contract_name not in self.contracts:
            raise ValueError(f"Contract {contract_name} not found")
        
        contract_data = self.contracts[contract_name]
        
        # Create contract instance
        contract = self.w3.eth.contract(
            abi=contract_data['abi'],
            bytecode=contract_data['bytecode']
        )
        
        # Build constructor transaction
        if constructor_args:
            constructor = contract.constructor(*constructor_args)
        else:
            constructor = contract.constructor()
        
        # Estimate gas
        gas_estimate = constructor.estimate_gas({'from': self.account.address})
        
        # Build transaction
        transaction = constructor.build_transaction({
            'from': self.account.address,
            'gas': gas_estimate,
            'gasPrice': self.w3.eth.gas_price,
            'nonce': self.w3.eth.get_transaction_count(self.account.address),
            'chainId': self.chain_id
        })
        
        # Sign and send transaction
        signed_txn = self.account.sign_transaction(transaction)
        tx_hash = self.w3.eth.send_raw_transaction(signed_txn.rawTransaction)
        
        # Wait for receipt
        print(f"Deploying {contract_name}...")
        receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        
        if receipt.status == 1:
            contract_address = receipt.contractAddress
            self.deployed_addresses[contract_name] = contract_address
            print(f"✅ {contract_name} deployed at: {contract_address}")
            print(f"   Transaction hash: {tx_hash.hex()}")
            print(f"   Gas used: {receipt.gasUsed}")
            return contract_address
        else:
            raise Exception(f"Contract deployment failed for {contract_name}")
    
    def deploy_all_contracts(self):
        """Deploy all contracts in the correct order"""
        print(f"🚀 Starting deployment to {self.network} network")
        print(f"📝 Deployer address: {self.account.address}")
        print(f"💰 Account balance: {self.w3.eth.get_balance(self.account.address) / 10**18:.4f} ETH")
        print("-" * 50)
        
        try:
            # 1. Deploy AdvancedToken
            token_address = self.deploy_contract(
                'AdvancedToken',
                ['AdvancedToken', 'ADV', self.account.address]  # name, symbol, feeRecipient
            )
            
            # 2. Deploy AdvancedNFT
            nft_address = self.deploy_contract(
                'AdvancedNFT',
                ['AdvancedNFT', 'ANFT', 'https://api.example.com/metadata/', self.account.address]  # name, symbol, baseURI, royaltyRecipient
            )
            
            # 3. Deploy NFTMarketplace
            marketplace_address = self.deploy_contract(
                'NFTMarketplace',
                [self.account.address]  # feeRecipient
            )
            
            print("\n" + "=" * 50)
            print("🎉 All contracts deployed successfully!")
            print("=" * 50)
            
            # Save deployment info
            self.save_deployment_info()
            
            return {
                'AdvancedToken': token_address,
                'AdvancedNFT': nft_address,
                'NFTMarketplace': marketplace_address
            }
            
        except Exception as e:
            print(f"❌ Deployment failed: {str(e)}")
            raise
    
    def save_deployment_info(self):
        """Save deployment information to file"""
        deployment_info = {
            'network': self.network,
            'deployer': self.account.address,
            'timestamp': int(time.time()),
            'contracts': self.deployed_addresses
        }
        
        filename = f"deployments_{self.network}.json"
        with open(filename, 'w') as f:
            json.dump(deployment_info, f, indent=2)
        
        print(f"📄 Deployment info saved to {filename}")
    
    def verify_contracts(self):
        """Verify deployed contracts"""
        print("\n🔍 Verifying deployed contracts...")
        
        for contract_name, address in self.deployed_addresses.items():
            try:
                # Check if contract exists
                code = self.w3.eth.get_code(address)
                if len(code) > 2:  # More than just 0x
                    print(f"✅ {contract_name} verified at {address}")
                else:
                    print(f"❌ {contract_name} not found at {address}")
            except Exception as e:
                print(f"❌ Error verifying {contract_name}: {str(e)}")

def main():
    """Main deployment function"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Deploy smart contracts')
    parser.add_argument('--network', default='sepolia', choices=['mainnet', 'goerli', 'sepolia'],
                       help='Network to deploy to')
    parser.add_argument('--verify', action='store_true', help='Verify contracts after deployment')
    
    args = parser.parse_args()
    
    try:
        deployer = ContractDeployer(args.network)
        deployer.load_contract_artifacts()
        
        # Deploy all contracts
        addresses = deployer.deploy_all_contracts()
        
        if args.verify:
            deployer.verify_contracts()
        
        print("\n📋 Contract Addresses:")
        for name, address in addresses.items():
            print(f"   {name}: {address}")
        
    except Exception as e:
        print(f"❌ Deployment failed: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())

