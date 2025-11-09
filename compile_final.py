#!/usr/bin/env python3
"""
Final Working Contract Compilation Script
"""
import os
import json
import subprocess
from pathlib import Path

def compile_contracts():
    """Compile contracts and create artifacts"""
    print("Web3 Smart Contract Compilation")
    print("=" * 40)
    
    # Create build directory
    build_dir = Path("build/contracts")
    build_dir.mkdir(parents=True, exist_ok=True)
    
    contracts = [
        ("SimpleToken", "contracts/SimpleToken.sol"),
        ("SimpleNFT", "contracts/SimpleNFT.sol")
    ]
    
    success_count = 0
    
    for contract_name, contract_path in contracts:
        print(f"Compiling {contract_name}...")
        
        try:
            # Compile ABI
            abi_cmd = ['npx', 'solc', contract_path, '--abi']
            abi_result = subprocess.run(abi_cmd, capture_output=True, text=True, shell=True)
            
            # Compile bytecode
            bin_cmd = ['npx', 'solc', contract_path, '--bin']
            bin_result = subprocess.run(bin_cmd, capture_output=True, text=True, shell=True)
            
            if abi_result.returncode != 0 or bin_result.returncode != 0:
                print(f"ERROR: {contract_name} compilation failed")
                if abi_result.stderr:
                    print(f"ABI Error: {abi_result.stderr}")
                if bin_result.stderr:
                    print(f"Bin Error: {bin_result.stderr}")
                continue
            
            # Parse ABI output
            abi_lines = abi_result.stdout.strip().split('\n')
            abi_text = ""
            
            for line in abi_lines:
                if line.startswith('=======') and contract_name in line:
                    continue
                elif line.startswith('======='):
                    break
                else:
                    abi_text += line + '\n'
            
            abi_text = abi_text.strip()
            
            # Parse bytecode output
            bin_lines = bin_result.stdout.strip().split('\n')
            bytecode = ""
            
            for line in bin_lines:
                if line.startswith('=======') and contract_name in line:
                    continue
                elif line.startswith('======='):
                    break
                else:
                    bytecode += line
            
            bytecode = bytecode.strip()
            
            # Parse ABI JSON
            try:
                abi = json.loads(abi_text)
            except:
                print(f"ERROR: Could not parse ABI for {contract_name}")
                print(f"ABI text: {abi_text[:100]}...")
                continue
            
            # Create artifact
            artifact = {
                'contractName': contract_name,
                'abi': abi,
                'bytecode': bytecode,
                'metadata': {}
            }
            
            # Save artifact
            output_file = build_dir / f"{contract_name}.json"
            with open(output_file, 'w') as f:
                json.dump(artifact, f, indent=2)
            
            print(f"SUCCESS: {contract_name} compiled")
            print(f"  ABI: {len(abi)} functions")
            print(f"  Bytecode: {len(bytecode)} characters")
            print(f"  Saved to: {output_file}")
            success_count += 1
            
        except Exception as e:
            print(f"ERROR: {contract_name} failed: {e}")
    
    print("=" * 40)
    print(f"Compilation Complete: {success_count}/{len(contracts)} contracts")
    
    if success_count > 0:
        print("\nSUCCESS: Contracts compiled successfully!")
        print("\nNext steps:")
        print("1. Configure .env file with your RPC URLs and private key")
        print("2. Deploy contracts: python scripts/deploy.py --network sepolia")
        print("3. Start web dashboard: python web_server.py")
        print("4. View contracts on block explorer")
        return True
    else:
        print("ERROR: No contracts compiled successfully")
        return False

if __name__ == "__main__":
    compile_contracts()




