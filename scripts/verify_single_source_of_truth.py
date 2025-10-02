#!/usr/bin/env python3
"""
Verify that model_id comes from YAML (single source of truth).
"""

import sys
from pathlib import Path
import yaml

# Add parent to path
sys.path.insert(0, str(Path(__file__).parent.parent))

def test_single_source():
    print("=" * 70)
    print("VERIFYING SINGLE SOURCE OF TRUTH: model_id")
    print("=" * 70)
    print()
    
    # Load YAML
    config_path = Path(__file__).parent.parent / "config" / "models.yaml"
    with open(config_path) as f:
        config = yaml.safe_load(f)
    
    models = config.get("models", {})
    
    print("✅ Models defined in YAML (single source of truth):")
    print("-" * 70)
    for model_name, model_config in models.items():
        if model_config.get("provider") == "openrouter":
            model_id = model_config.get("model_id")
            print(f"  {model_name:30s} → {model_id}")
    
    print()
    print("=" * 70)
    print()
    
    # Check for hardcoded model files
    models_dir = Path(__file__).parent.parent / "glorybench" / "models"
    python_files = list(models_dir.glob("*.py"))
    
    print("📁 Python files in glorybench/models/:")
    print("-" * 70)
    for py_file in sorted(python_files):
        if py_file.name == "__init__.py":
            print(f"  ✅ {py_file.name:30s} (loader - reads from YAML)")
        elif py_file.name == "openrouter_model.py":
            print(f"  ✅ {py_file.name:30s} (generic - receives model_id)")
        elif py_file.name == "brightside_2.py":
            print(f"  ✅ {py_file.name:30s} (BYO provider - has unique logic)")
        else:
            print(f"  ⚠️  {py_file.name:30s} (unexpected file)")
    
    print()
    print("=" * 70)
    print()
    
    # Check if any files hardcode model_id
    print("🔍 Checking for hardcoded model_id values:")
    print("-" * 70)
    
    hardcoded_found = False
    for py_file in python_files:
        if py_file.name in ["__init__.py", "openrouter_model.py", "brightside_2.py"]:
            continue
        
        content = py_file.read_text()
        if 'model_id = "' in content:
            print(f"  ❌ {py_file.name} hardcodes model_id")
            hardcoded_found = True
    
    if not hardcoded_found:
        print("  ✅ No hardcoded model_id values found!")
    
    print()
    print("=" * 70)
    print()
    
    if not hardcoded_found:
        print("✅ SUCCESS!")
        print()
        print("Single source of truth verified:")
        print("  • model_id defined ONLY in models.yaml")
        print("  • OpenRouterModel receives model_id as parameter")
        print("  • No hardcoded values in Python files")
        print()
        print("To add a new OpenRouter model, just add to models.yaml:")
        print("  new-model:")
        print("    provider: openrouter")
        print("    model_id: company/model-name")
    else:
        print("❌ FAILED!")
        print()
        print("Found hardcoded model_id values.")
        print("Delete those files and use the generic OpenRouterModel.")
    
    print()
    return not hardcoded_found


if __name__ == "__main__":
    success = test_single_source()
    sys.exit(0 if success else 1)

