#!/usr/bin/env python3
"""
Working Contract Compilation Script
"""
import os
import json
import subprocess
from pathlib import Path

def compile_simple_contracts():
    """Compile simple contracts"""
    print("Compiling Simple Contracts...")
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
            # Compile with solc
            cmd = ['npx', 'solc', contract_path, '--abi', '--bin']
            result = subprocess.run(cmd, capture_output=True, text=True, cwd='.')
            
            if result.returncode != 0:
                print(f"ERROR: {contract_name} compilation failed")
                print(f"Error: {result.stderr}")
                continue
            
            # Parse the output
            output = result.stdout
            
            # Find the contract section
            lines = output.split('\n')
            abi_start = -1
            bin_start = -1
            
            for i, line in enumerate(lines):
                if f'======= {contract_name}:{contract_name} =======' in line:
                    if abi_start == -1:
                        abi_start = i + 1
                    else:
                        bin_start = i + 1
                        break
            
            if abi_start == -1 or bin_start == -1:
                print(f"ERROR: Could not parse {contract_name} output")
                continue
            
            # Extract ABI
            abi_lines = []
            for i in range(abi_start, len(lines)):
                if lines[i].startswith('======='):
                    break
                abi_lines.append(lines[i])
            
            abi_text = '\n'.join(abi_lines).strip()
            
            # Extract bytecode
            bin_lines = []
            for i in range(bin_start, len(lines)):
                if lines[i].startswith('======='):
                    break
                bin_lines.append(lines[i])
            
            bytecode = '\n'.join(bin_lines).strip()
            
            # Parse ABI
            try:
                abi = json.loads(abi_text)
            except:
                print(f"ERROR: Could not parse ABI for {contract_name}")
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
            print(f"  Bytecode: {len(bytecode)} chars")
            success_count += 1
            
        except Exception as e:
            print(f"ERROR: {contract_name} failed: {e}")
    
    print("=" * 40)
    print(f"Compilation Complete: {success_count}/{len(contracts)} contracts")
    
    if success_count > 0:
        print("\nSUCCESS: Contracts compiled!")
        print("Next steps:")
        print("1. Deploy: python scripts/deploy.py --network sepolia")
        print("2. Web dashboard: python web_server.py")
        return True
    else:
        print("ERROR: No contracts compiled successfully")
        return False

if __name__ == "__main__":
    compile_simple_contracts()




