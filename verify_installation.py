"""
Installation Verification Script
Checks that all required files are present and dependencies can be installed.

Run this before running the main application to ensure everything is set up correctly.
"""

import os
import sys

def check_file_exists(filepath, description):
    """Check if a file exists."""
    if os.path.exists(filepath):
        print(f"[OK] {description}: {filepath}")
        return True
    else:
        print(f"[FAIL] {description} MISSING: {filepath}")
        return False

def check_python_version():
    """Check Python version."""
    version = sys.version_info
    if version.major == 3 and version.minor >= 9:
        print(f"[OK] Python version: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"[FAIL] Python version {version.major}.{version.minor}.{version.micro} is too old.")
        print("   Required: Python 3.9 or higher")
        return False

def check_dependencies():
    """Check if dependencies can be imported."""
    print("\nChecking dependencies...")
    
    dependencies = [
        'openai',
        'langchain',
        'langchain_community',
        'langchain_core',
        'langchain_openai',
        'streamlit',
        'plotly',
        'numpy',
        'scipy'
    ]
    
    all_ok = True
    
    for dep in dependencies:
        try:
            __import__(dep)
            print(f"[OK] {dep}")
        except ImportError:
            print(f"[FAIL] {dep} - NOT INSTALLED")
            all_ok = False
    
    if not all_ok:
        print("\n[WARNING] Some dependencies are missing.")
        print("   Run: pip install -r requirements.txt")
    
    return all_ok

def main():
    """Main verification function."""
    print("="*60)
    print("MULTI-AGENT ETHICAL SIMULATION - INSTALLATION VERIFICATION")
    print("="*60)
    print()
    
    all_checks_passed = True
    
    # Check Python version
    print("Checking Python version...")
    if not check_python_version():
        all_checks_passed = False
    print()
    
    # Check required files
    print("Checking required files...")
    files_to_check = [
        ("app.py", "Main Streamlit application"),
        ("agent.py", "Agent class module"),
        ("simulation.py", "Simulation engine"),
        ("requirements.txt", "Dependencies list"),
        ("README.md", "Documentation"),
        ("QUICKSTART.md", "Quick start guide"),
        (".gitignore", "Git ignore file"),
        (".env.example", "Environment template")
    ]
    
    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_checks_passed = False
    print()
    
    # Check dependencies (only if basic checks passed)
    if all_checks_passed:
        if not check_dependencies():
            all_checks_passed = False
    
    # Final summary
    print()
    print("="*60)
    if all_checks_passed:
        print("CONGRATULATIONS! ALL CHECKS PASSED!")
        print()
        print("You're ready to run the simulation!")
        print()
        print("Next steps:")
        print("1. Get your OpenAI API key from: https://platform.openai.com/api-keys")
        print("2. Run the application: streamlit run app.py")
        print("3. Enter your API key in the web interface")
        print("4. Click 'Run Simulation'")
        print()
        print("For detailed instructions, see QUICKSTART.md")
    else:
        print("[WARNING] SOME CHECKS FAILED")
        print()
        print("Please fix the issues above before running the application.")
        print()
        print("Common fixes:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Ensure all files are in the same directory")
        print("3. Use Python 3.9 or higher")
    print("="*60)
    
    return 0 if all_checks_passed else 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
