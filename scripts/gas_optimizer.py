"""
Gas Optimization Script
Analyzes and optimizes gas usage for smart contracts
"""
import json
import os
from pathlib import Path
from web3 import Web3
from config import Config

class GasOptimizer:
    """Handles gas optimization analysis"""
    
    def __init__(self, network='sepolia'):
        self.network = network
        self.w3 = Config.get_web3_instance(network)
        self.build_dir = Path("build/contracts")
    
    def analyze_contract_gas(self, contract_name):
        """Analyze gas usage for a contract"""
        artifact_file = self.build_dir / f"{contract_name}.json"
        
        if not artifact_file.exists():
            print(f"❌ Contract artifact {contract_name}.json not found")
            return None
        
        with open(artifact_file, 'r') as f:
            artifact = json.load(f)
        
        bytecode = artifact['bytecode']
        abi = artifact['abi']
        
        # Calculate deployment gas
        deployment_gas = len(bytecode) // 2  # Rough estimate
        
        print(f"📊 Gas Analysis for {contract_name}")
        print("=" * 40)
        print(f"Bytecode size: {len(bytecode) // 2} bytes")
        print(f"Estimated deployment gas: {deployment_gas:,}")
        
        # Analyze functions
        functions = [item for item in abi if item.get('type') == 'function']
        
        print(f"\n🔧 Function Analysis:")
        for func in functions:
            func_name = func['name']
            inputs = func.get('inputs', [])
            outputs = func.get('outputs', [])
            
            # Estimate gas based on function complexity
            base_gas = 21000  # Base transaction cost
            input_gas = len(inputs) * 1000
            output_gas = len(outputs) * 500
            
            estimated_gas = base_gas + input_gas + output_gas
            
            print(f"   {func_name}: ~{estimated_gas:,} gas")
        
        return {
            'contract_name': contract_name,
            'bytecode_size': len(bytecode) // 2,
            'deployment_gas': deployment_gas,
            'function_count': len(functions)
        }
    
    def optimize_contract_storage(self, contract_name):
        """Provide storage optimization recommendations"""
        print(f"\n💡 Storage Optimization Tips for {contract_name}:")
        print("-" * 50)
        
        tips = [
            "Use uint256 for single variables (most efficient)",
            "Pack multiple small variables into single storage slots",
            "Use mappings instead of arrays when possible",
            "Avoid dynamic arrays in storage",
            "Use events instead of storage for historical data",
            "Consider using libraries for reusable code",
            "Minimize external calls",
            "Use view/pure functions when possible"
        ]
        
        for i, tip in enumerate(tips, 1):
            print(f"   {i}. {tip}")
    
    def estimate_transaction_costs(self, contract_name, function_name, *args):
        """Estimate transaction costs for specific function calls"""
        artifact_file = self.build_dir / f"{contract_name}.json"
        
        if not artifact_file.exists():
            print(f"❌ Contract artifact {contract_name}.json not found")
            return None
        
        with open(artifact_file, 'r') as f:
            artifact = json.load(f)
        
        abi = artifact['abi']
        
        # Find function in ABI
        function_abi = None
        for item in abi:
            if item.get('type') == 'function' and item.get('name') == function_name:
                function_abi = item
                break
        
        if not function_abi:
            print(f"❌ Function {function_name} not found in contract")
            return None
        
        # Create contract instance for gas estimation
        try:
            contract = self.w3.eth.contract(abi=abi)
            function = contract.get_function_by_name(function_name)
            
            # Estimate gas
            gas_estimate = function(*args).estimate_gas()
            
            # Get current gas price
            gas_price = self.w3.eth.gas_price
            
            # Calculate cost in ETH and USD (rough estimate)
            cost_wei = gas_estimate * gas_price
            cost_eth = self.w3.from_wei(cost_wei, 'ether')
            
            print(f"💰 Transaction Cost Estimation")
            print("=" * 30)
            print(f"Function: {function_name}")
            print(f"Gas estimate: {gas_estimate:,}")
            print(f"Gas price: {gas_price:,} wei ({gas_price / 10**9:.2f} gwei)")
            print(f"Cost: {cost_eth:.6f} ETH")
            
            return {
                'gas_estimate': gas_estimate,
                'gas_price': gas_price,
                'cost_eth': cost_eth
            }
            
        except Exception as e:
            print(f"❌ Error estimating gas: {str(e)}")
            return None
    
    def generate_gas_report(self):
        """Generate comprehensive gas usage report"""
        print("📈 Gas Usage Report")
        print("=" * 50)
        
        if not self.build_dir.exists():
            print("❌ Build directory not found. Please compile contracts first.")
            return
        
        contract_files = list(self.build_dir.glob("*.json"))
        
        if not contract_files:
            print("❌ No compiled contracts found")
            return
        
        total_deployment_gas = 0
        total_functions = 0
        
        for contract_file in contract_files:
            contract_name = contract_file.stem
            analysis = self.analyze_contract_gas(contract_name)
            
            if analysis:
                total_deployment_gas += analysis['deployment_gas']
                total_functions += analysis['function_count']
                
                self.optimize_contract_storage(contract_name)
                print()
        
        print("📊 Summary:")
        print(f"   Total contracts: {len(contract_files)}")
        print(f"   Total deployment gas: {total_deployment_gas:,}")
        print(f"   Total functions: {total_functions}")
        
        # Gas price recommendations
        current_gas_price = self.w3.eth.gas_price
        print(f"\n⛽ Current Gas Price: {current_gas_price / 10**9:.2f} gwei")
        
        if current_gas_price > 50 * 10**9:  # 50 gwei
            print("   ⚠️  High gas prices detected. Consider:")
            print("      - Waiting for lower gas prices")
            print("      - Using Layer 2 solutions")
            print("      - Optimizing contract code")
        else:
            print("   ✅ Gas prices are reasonable for deployment")

def main():
    """Main gas optimization function"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Analyze and optimize gas usage')
    parser.add_argument('--contract', help='Analyze specific contract')
    parser.add_argument('--function', help='Estimate gas for specific function')
    parser.add_argument('--report', action='store_true', help='Generate full gas report')
    
    args = parser.parse_args()
    
    optimizer = GasOptimizer()
    
    if args.report:
        optimizer.generate_gas_report()
    elif args.contract:
        optimizer.analyze_contract_gas(args.contract)
        optimizer.optimize_contract_storage(args.contract)
    else:
        optimizer.generate_gas_report()

if __name__ == "__main__":
    main()

