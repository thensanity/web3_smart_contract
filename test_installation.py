#!/usr/bin/env python3
"""
Web3 Smart Contract Project - Python Installation Test
Test script to verify Python and Web3 dependencies are working correctly
"""

import sys
import os
from pathlib import Path

def test_python_version():
    """Test Python version compatibility"""
    print("Python Version Test")
    print("=" * 30)
    
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    print(f"Python Path: {sys.executable}")
    
    if version.major == 3 and version.minor >= 8:
        print("PASS: Python version is compatible")
        return True
    else:
        print("FAIL: Python version is not compatible (requires 3.8+)")
        return False

def test_web3_imports():
    """Test Web3 library imports"""
    print("\nWeb3 Library Test")
    print("=" * 30)
    
    try:
        import web3
        print(f"PASS: Web3 imported successfully (version: {web3.__version__})")
        
        import eth_account
        print(f"PASS: Eth-account imported successfully (version: {eth_account.__version__})")
        
        import eth_utils
        print(f"PASS: Eth-utils imported successfully (version: {eth_utils.__version__})")
        
        import hexbytes
        print(f"PASS: Hexbytes imported successfully")
        
        import requests
        print(f"PASS: Requests imported successfully (version: {requests.__version__})")
        
        return True
    except ImportError as e:
        print(f"FAIL: Import error: {e}")
        return False

def test_web3_functionality():
    """Test basic Web3 functionality"""
    print("\nWeb3 Functionality Test")
    print("=" * 30)
    
    try:
        from web3 import Web3
        from eth_account import Account
        
        # Test Web3 instance creation
        w3 = Web3()
        print("PASS: Web3 instance created")
        
        # Test account creation
        account = Account.create()
        print(f"PASS: Test account created: {account.address}")
        
        # Test Web3 utilities
        test_address = "0x742d35Cc6634C0532925a3b8D0C0E1C2C3C4C5C6"
        is_valid = Web3.is_address(test_address)
        print(f"PASS: Address validation test: {is_valid}")
        
        return True
    except Exception as e:
        print(f"FAIL: Web3 functionality error: {e}")
        return False

def test_project_structure():
    """Test project structure"""
    print("\nProject Structure Test")
    print("=" * 30)
    
    required_files = [
        "config.py",
        "requirements.txt",
        "scripts/deploy.py",
        "scripts/interact.py",
        "contracts/AdvancedToken.sol",
        "contracts/AdvancedNFT.sol",
        "contracts/NFTMarketplace.sol"
    ]
    
    all_present = True
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"PASS: {file_path}")
        else:
            print(f"FAIL: {file_path} - Missing")
            all_present = False
    
    return all_present

def test_config():
    """Test configuration"""
    print("\nConfiguration Test")
    print("=" * 30)
    
    try:
        from config import Config
        
        # Test network configuration
        networks = Config.NETWORKS
        print(f"PASS: Networks configured: {list(networks.keys())}")
        
        # Test Web3 instance creation
        try:
            w3 = Config.get_web3_instance('sepolia')
            print("PASS: Web3 instance creation test passed")
        except Exception as e:
            print(f"WARN: Web3 instance creation failed (expected if no RPC URL): {e}")
        
        return True
    except Exception as e:
        print(f"FAIL: Configuration error: {e}")
        return False

def main():
    """Main test function"""
    print("Web3 Smart Contract Project - Installation Test")
    print("=" * 60)
    
    tests = [
        ("Python Version", test_python_version),
        ("Web3 Imports", test_web3_imports),
        ("Web3 Functionality", test_web3_functionality),
        ("Project Structure", test_project_structure),
        ("Configuration", test_config)
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"FAIL: {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name:20} {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("\nSUCCESS: All tests passed! Your Web3 environment is ready!")
        print("\nNext steps:")
        print("1. Configure your .env file with RPC URLs and private key")
        print("2. Deploy contracts: python scripts/deploy.py --network sepolia")
        print("3. Start interacting: python scripts/interact.py")
    else:
        print(f"\nWARNING: {total - passed} test(s) failed. Please check the errors above.")
    
    return 0 if passed == total else 1

if __name__ == "__main__":
    exit(main())