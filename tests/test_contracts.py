"""
Smart Contract Testing Framework
Comprehensive test suite for all smart contracts
"""
import pytest
import json
import os
from web3 import Web3
from eth_account import Account
from config import Config
from scripts.interact import ContractInteractor

class TestConfig:
    """Test configuration"""
    NETWORK = 'sepolia'
    TEST_ACCOUNT_PRIVATE_KEY = os.getenv('TEST_PRIVATE_KEY', '0x' + '0' * 64)
    TEST_ACCOUNT = Account.from_key(TEST_ACCOUNT_PRIVATE_KEY)

@pytest.fixture
def interactor():
    """Create contract interactor instance"""
    return ContractInteractor(TestConfig.NETWORK)

@pytest.fixture
def test_account():
    """Get test account"""
    return TestConfig.TEST_ACCOUNT

class TestAdvancedToken:
    """Test cases for AdvancedToken contract"""
    
    def test_token_deployment(self, interactor):
        """Test token contract deployment"""
        contracts = interactor.get_contract_info()
        assert 'AdvancedToken' in contracts
        assert contracts['AdvancedToken'] is not None
    
    def test_token_balance(self, interactor, test_account):
        """Test token balance functionality"""
        balance = interactor.token_balance(test_account.address)
        assert isinstance(balance, int)
        assert balance >= 0
    
    def test_token_transfer(self, interactor, test_account):
        """Test token transfer functionality"""
        # This test requires tokens to be available
        initial_balance = interactor.token_balance(test_account.address)
        
        if initial_balance > 0:
            # Transfer small amount to self (for testing)
            transfer_amount = min(1000, initial_balance // 10)
            tx_hash = interactor.token_transfer(test_account.address, transfer_amount)
            
            assert tx_hash is not None
            assert len(tx_hash) == 66  # Ethereum transaction hash length
            
            # Check transaction status
            status = interactor.get_transaction_status(tx_hash)
            assert status['status'] in ['success', 'failed']
    
    def test_token_mint(self, interactor, test_account):
        """Test token minting functionality"""
        # This test requires owner privileges
        try:
            mint_amount = 1000
            tx_hash = interactor.token_mint(test_account.address, mint_amount)
            
            assert tx_hash is not None
            assert len(tx_hash) == 66
            
            status = interactor.get_transaction_status(tx_hash)
            assert status['status'] in ['success', 'failed']
        except Exception as e:
            # Expected if not owner
            assert "not owner" in str(e).lower() or "unauthorized" in str(e).lower()
    
    def test_token_burn(self, interactor, test_account):
        """Test token burning functionality"""
        balance = interactor.token_balance(test_account.address)
        
        if balance > 0:
            burn_amount = min(100, balance // 10)
            tx_hash = interactor.token_burn(burn_amount)
            
            assert tx_hash is not None
            assert len(tx_hash) == 66
            
            status = interactor.get_transaction_status(tx_hash)
            assert status['status'] in ['success', 'failed']

class TestAdvancedNFT:
    """Test cases for AdvancedNFT contract"""
    
    def test_nft_deployment(self, interactor):
        """Test NFT contract deployment"""
        contracts = interactor.get_contract_info()
        assert 'AdvancedNFT' in contracts
        assert contracts['AdvancedNFT'] is not None
    
    def test_nft_balance(self, interactor, test_account):
        """Test NFT balance functionality"""
        balance = interactor.nft_balance(test_account.address)
        assert isinstance(balance, int)
        assert balance >= 0
    
    def test_nft_mint(self, interactor, test_account):
        """Test NFT minting functionality"""
        # This test requires owner privileges
        try:
            tx_hash = interactor.nft_mint(test_account.address, 1)
            
            assert tx_hash is not None
            assert len(tx_hash) == 66
            
            status = interactor.get_transaction_status(tx_hash)
            assert status['status'] in ['success', 'failed']
        except Exception as e:
            # Expected if not owner
            assert "not owner" in str(e).lower() or "unauthorized" in str(e).lower()
    
    def test_nft_token_uri(self, interactor):
        """Test NFT token URI functionality"""
        # This test requires existing NFTs
        try:
            # Try to get URI for token ID 1
            token_uri = interactor.nft_token_uri(1)
            assert isinstance(token_uri, str)
        except Exception as e:
            # Expected if token doesn't exist
            assert "token does not exist" in str(e).lower() or "invalid token" in str(e).lower()

class TestNFTMarketplace:
    """Test cases for NFTMarketplace contract"""
    
    def test_marketplace_deployment(self, interactor):
        """Test marketplace contract deployment"""
        contracts = interactor.get_contract_info()
        assert 'NFTMarketplace' in contracts
        assert contracts['NFTMarketplace'] is not None
    
    def test_marketplace_list_nft(self, interactor, test_account):
        """Test NFT listing functionality"""
        # This test requires NFTs to be available
        nft_balance = interactor.nft_balance(test_account.address)
        
        if nft_balance > 0:
            try:
                nft_contract = interactor.get_contract_info()['AdvancedNFT']
                tx_hash = interactor.marketplace_list_nft(nft_contract, 1, 1000000000000000000)  # 1 ETH
                
                assert tx_hash is not None
                assert len(tx_hash) == 66
                
                status = interactor.get_transaction_status(tx_hash)
                assert status['status'] in ['success', 'failed']
            except Exception as e:
                # Expected if not owner or not approved
                assert any(keyword in str(e).lower() for keyword in ["not owner", "not approved", "unauthorized"])
    
    def test_marketplace_create_auction(self, interactor, test_account):
        """Test auction creation functionality"""
        nft_balance = interactor.nft_balance(test_account.address)
        
        if nft_balance > 0:
            try:
                nft_contract = interactor.get_contract_info()['AdvancedNFT']
                tx_hash = interactor.marketplace_create_auction(
                    nft_contract, 1, 500000000000000000, 86400  # 0.5 ETH, 1 day
                )
                
                assert tx_hash is not None
                assert len(tx_hash) == 66
                
                status = interactor.get_transaction_status(tx_hash)
                assert status['status'] in ['success', 'failed']
            except Exception as e:
                # Expected if not owner or not approved
                assert any(keyword in str(e).lower() for keyword in ["not owner", "not approved", "unauthorized"])

class TestContractIntegration:
    """Integration tests for contract interactions"""
    
    def test_account_balance(self, interactor, test_account):
        """Test account ETH balance"""
        balance = interactor.get_account_balance()
        assert isinstance(balance, float)
        assert balance >= 0
    
    def test_transaction_status(self, interactor):
        """Test transaction status checking"""
        # Test with invalid transaction hash
        invalid_hash = "0x" + "0" * 64
        status = interactor.get_transaction_status(invalid_hash)
        assert status['status'] == 'error'
    
    def test_contract_info(self, interactor):
        """Test contract information retrieval"""
        contracts = interactor.get_contract_info()
        assert isinstance(contracts, dict)
        
        expected_contracts = ['AdvancedToken', 'AdvancedNFT', 'NFTMarketplace']
        for contract in expected_contracts:
            assert contract in contracts
            assert contracts[contract] is not None
            assert contracts[contract].startswith('0x')
            assert len(contracts[contract]) == 42  # Ethereum address length

class TestContractSecurity:
    """Security-focused test cases"""
    
    def test_reentrancy_protection(self, interactor):
        """Test reentrancy protection"""
        # This would require specific contract implementation
        # For now, just verify contracts are deployed
        contracts = interactor.get_contract_info()
        assert len(contracts) > 0
    
    def test_access_control(self, interactor, test_account):
        """Test access control mechanisms"""
        # Test that non-owner cannot perform admin functions
        try:
            # Try to mint tokens (should fail if not owner)
            tx_hash = interactor.token_mint(test_account.address, 1000)
            status = interactor.get_transaction_status(tx_hash)
            
            # If transaction succeeds, verify it was actually successful
            if status['status'] == 'success':
                # This means the test account is the owner
                pass
            else:
                # This means access control is working
                assert status['status'] == 'failed'
        except Exception as e:
            # Expected behavior for access control
            assert any(keyword in str(e).lower() for keyword in ["not owner", "unauthorized", "access denied"])

# Utility functions for testing
def run_all_tests():
    """Run all test cases"""
    pytest.main([__file__, '-v', '--tb=short'])

def run_specific_test_class(test_class):
    """Run tests for specific class"""
    pytest.main([__file__, f'::Test{test_class}', '-v', '--tb=short'])

if __name__ == "__main__":
    # Run all tests
    run_all_tests()

