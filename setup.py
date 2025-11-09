#!/usr/bin/env python3
"""
Setup script for Web3 Smart Contract Project
Automates the initial setup process
"""
import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def check_requirements():
    """Check if required tools are installed"""
    print("🔍 Checking requirements...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return False
    
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor}")
    
    # Check if pip is available
    if not shutil.which('pip'):
        print("❌ pip not found")
        return False
    
    print("✅ pip available")
    
    # Check if npm is available
    if not shutil.which('npm'):
        print("❌ npm not found. Please install Node.js")
        return False
    
    print("✅ npm available")
    
    return True

def install_python_dependencies():
    """Install Python dependencies"""
    return run_command("pip install -r requirements.txt", "Installing Python dependencies")

def install_solc():
    """Install Solidity compiler"""
    return run_command("npm install -g solc", "Installing Solidity compiler")

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    
    directories = [
        "build/contracts",
        "tests",
        "scripts"
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✅ Created {directory}")
    
    return True

def setup_environment():
    """Set up environment file"""
    print("⚙️ Setting up environment...")
    
    env_file = Path(".env")
    env_example = Path("env_example.txt")
    
    if env_file.exists():
        print("✅ .env file already exists")
        return True
    
    if env_example.exists():
        shutil.copy(env_example, env_file)
        print("✅ Created .env from template")
        print("⚠️  Please edit .env with your configuration")
        return True
    else:
        print("❌ env_example.txt not found")
        return False

def compile_contracts():
    """Compile smart contracts"""
    return run_command("python scripts/compile.py", "Compiling smart contracts")

def run_tests():
    """Run test suite"""
    return run_command("python -m pytest tests/test_contracts.py -v", "Running tests")

def main():
    """Main setup function"""
    print("🚀 Web3 Smart Contract Project Setup")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        print("❌ Requirements check failed")
        return 1
    
    # Create directories
    if not create_directories():
        print("❌ Directory creation failed")
        return 1
    
    # Install dependencies
    if not install_python_dependencies():
        print("❌ Python dependency installation failed")
        return 1
    
    if not install_solc():
        print("❌ Solidity compiler installation failed")
        return 1
    
    # Setup environment
    if not setup_environment():
        print("❌ Environment setup failed")
        return 1
    
    # Compile contracts
    if not compile_contracts():
        print("❌ Contract compilation failed")
        return 1
    
    # Run tests
    if not run_tests():
        print("❌ Tests failed")
        return 1
    
    print("\n" + "=" * 50)
    print("🎉 Setup completed successfully!")
    print("=" * 50)
    
    print("\n📋 Next steps:")
    print("1. Edit .env file with your configuration")
    print("2. Deploy contracts: python scripts/deploy.py --network sepolia")
    print("3. Start interacting: python scripts/interact.py")
    
    print("\n📚 Documentation:")
    print("- README.md: Full documentation")
    print("- QUICKSTART.md: Quick start guide")
    print("- API.md: API reference")
    print("- SECURITY.md: Security guide")
    
    return 0

if __name__ == "__main__":
    exit(main())




