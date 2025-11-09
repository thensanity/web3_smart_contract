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

class ContractCompiler:
    """Handles Solidity contract compilation"""
    
    def __init__(self):
        self.contracts_dir = Path("contracts")
        self.build_dir = Path("build/contracts")
        self.build_dir.mkdir(parents=True, exist_ok=True)
    
    def check_solc_installation(self):
        """Check if solc is installed"""
        try:
            result = subprocess.run(['npx', 'solc', '--version'], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"SUCCESS: Solc found: {result.stdout.strip()}")
                return True
            else:
                print("ERROR: Solc not found or not working properly")
                print(f"Error: {result.stderr}")
                return False
        except Exception as e:
            print(f"ERROR: Solc not found: {e}")
            print("Please install solc: npm install -g solc")
            return False
    
    def compile_contract(self, contract_file):
        """Compile a single contract"""
        contract_path = self.contracts_dir / contract_file
        
        if not contract_path.exists():
            print(f"ERROR: Contract file {contract_file} not found")
            return False
        
        print(f"Compiling {contract_file}...")
        
        try:
            # Compile contract
            cmd = [
                'npx', 'solc',
                '--optimize',
                '--optimize-runs', '200',
                '--combined-json', 'abi,bin,metadata',
                '--allow-paths', '.',
                str(contract_path)
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"ERROR: Compilation failed for {contract_file}")
                print(f"Error: {result.stderr}")
                return False
            
            # Parse output
            output = json.loads(result.stdout)
            contracts = output.get('contracts', {})
            
            # Save each contract
            for contract_key, contract_data in contracts.items():
                # Extract contract name from key (format: "file.sol:ContractName")
                contract_name = contract_key.split(':')[-1]
                
                # Create artifact
                artifact = {
                    'contractName': contract_name,
                    'abi': json.loads(contract_data['abi']),
                    'bytecode': contract_data['bin'],
                    'metadata': json.loads(contract_data['metadata'])
                }
                
                # Save to build directory
                output_file = self.build_dir / f"{contract_name}.json"
                with open(output_file, 'w') as f:
                    json.dump(artifact, f, indent=2)
                
                print(f"   SUCCESS: {contract_name} compiled successfully")
            
            return True
            
        except Exception as e:
            print(f"ERROR: Error compiling {contract_file}: {str(e)}")
            return False
    
    def compile_all_contracts(self):
        """Compile all contracts in the contracts directory"""
        print("Starting contract compilation...")
        print("=" * 50)
        
        if not self.check_solc_installation():
            return False
        
        # Find all Solidity files
        solidity_files = list(self.contracts_dir.glob("*.sol"))
        
        if not solidity_files:
            print("ERROR: No Solidity files found in contracts directory")
            return False
        
        success_count = 0
        total_count = len(solidity_files)
        
        for contract_file in solidity_files:
            if self.compile_contract(contract_file.name):
                success_count += 1
        
        print("=" * 50)
        print(f"Compilation Summary:")
        print(f"   SUCCESS: {success_count}")
        print(f"   FAILED: {total_count - success_count}")
        print(f"   TOTAL: {total_count}")
        
        if success_count == total_count:
            print("SUCCESS: All contracts compiled successfully!")
            return True
        else:
            print("WARNING: Some contracts failed to compile")
            return False
    
    def clean_build_directory(self):
        """Clean build directory"""
        if self.build_dir.exists():
            import shutil
            shutil.rmtree(self.build_dir)
            print("Build directory cleaned")
        
        self.build_dir.mkdir(parents=True, exist_ok=True)

def main():
    """Main compilation function"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Compile Solidity contracts')
    parser.add_argument('--contract', help='Compile specific contract file')
    parser.add_argument('--clean', action='store_true', help='Clean build directory before compilation')
    
    args = parser.parse_args()
    
    compiler = ContractCompiler()
    
    if args.clean:
        compiler.clean_build_directory()
    
    if args.contract:
        success = compiler.compile_contract(args.contract)
    else:
        success = compiler.compile_all_contracts()
    
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())