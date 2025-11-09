#!/usr/bin/env python3
"""
Simple Contract Compilation Script
Compiles Solidity contracts using solc
"""
import os
import json
import subprocess
import sys
from pathlib import Path

def compile_contract(contract_file):
    """Compile a single contract"""
    contract_path = Path("contracts") / contract_file
    
    if not contract_path.exists():
        print(f"ERROR: Contract file {contract_file} not found")
        return False
    
    print(f"Compiling {contract_file}...")
    
    try:
        # Compile contract
        cmd = ['npx', 'solc', str(contract_path), '--abi', '--bin']
        
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"ERROR: Compilation failed for {contract_file}")
            print(f"Error: {result.stderr}")
            return False
        
        # Parse output
        lines = result.stdout.strip().split('\n')
        
        # Find contract name from file
        contract_name = contract_file.replace('.sol', '')
        
        # Extract ABI and bytecode
        abi_start = -1
        bin_start = -1
        
        for i, line in enumerate(lines):
            if '======= ' + contract_name + ':' + contract_name + ' =======' in line:
                abi_start = i + 1
            elif '======= ' + contract_name + ':' + contract_name + ' =======' in line and abi_start != -1:
                bin_start = i + 1
                break
        
        if abi_start == -1 or bin_start == -1:
            print(f"ERROR: Could not parse output for {contract_file}")
            return False
        
        # Extract ABI
        abi_lines = []
        for i in range(abi_start, len(lines)):
            if lines[i].startswith('======='):
                break
            abi_lines.append(lines[i])
        
        abi_text = '\n'.join(abi_lines)
        
        # Extract bytecode
        bytecode_lines = []
        for i in range(bin_start, len(lines)):
            if lines[i].startswith('======='):
                break
            bytecode_lines.append(lines[i])
        
        bytecode = '\n'.join(bytecode_lines)
        
        # Create artifact
        try:
            abi = json.loads(abi_text)
        except:
            print(f"ERROR: Could not parse ABI for {contract_file}")
            return False
        
        artifact = {
            'contractName': contract_name,
            'abi': abi,
            'bytecode': bytecode,
            'metadata': {}
        }
        
        # Save to build directory
        build_dir = Path("build/contracts")
        build_dir.mkdir(parents=True, exist_ok=True)
        
        output_file = build_dir / f"{contract_name}.json"
        with open(output_file, 'w') as f:
            json.dump(artifact, f, indent=2)
        
        print(f"SUCCESS: {contract_name} compiled successfully")
        print(f"  ABI: {len(abi)} functions")
        print(f"  Bytecode: {len(bytecode)} characters")
        return True
        
    except Exception as e:
        print(f"ERROR: Error compiling {contract_file}: {str(e)}")
        return False

def main():
    """Main compilation function"""
    print("Starting contract compilation...")
    print("=" * 50)
    
    # Find all Solidity files
    contracts_dir = Path("contracts")
    solidity_files = list(contracts_dir.glob("*.sol"))
    
    if not solidity_files:
        print("ERROR: No Solidity files found in contracts directory")
        return 1
    
    success_count = 0
    total_count = len(solidity_files)
    
    for contract_file in solidity_files:
        if compile_contract(contract_file.name):
            success_count += 1
    
    print("=" * 50)
    print(f"Compilation Summary:")
    print(f"   SUCCESS: {success_count}")
    print(f"   FAILED: {total_count - success_count}")
    print(f"   TOTAL: {total_count}")
    
    if success_count == total_count:
        print("SUCCESS: All contracts compiled successfully!")
        print("\nNext steps:")
        print("1. Deploy contracts: python scripts/deploy.py --network sepolia")
        print("2. Start web dashboard: python web_server.py")
        return 0
    else:
        print("WARNING: Some contracts failed to compile")
        return 1

if __name__ == "__main__":
    exit(main())




