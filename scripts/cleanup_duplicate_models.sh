#!/bin/bash
# Cleanup duplicate OpenRouter model files
# These are no longer needed with the new provider defaults system

echo "Cleaning up duplicate OpenRouter model files..."
echo ""
echo "These files are redundant because we now use a single"
echo "OpenRouterModel class with provider defaults."
echo ""

# List files to be removed
echo "Files to remove:"
echo "  - glorybench/models/gpt_oss_120b.py (replaced by generic OpenRouterModel)"
echo "  - glorybench/models/grok_4.py (replaced by generic OpenRouterModel)"
echo "  - glorybench/models/deepseek_chat_v3.1.py (replaced by generic OpenRouterModel)"
echo "  - glorybench/models/qwen3_235b_a22b_2507.py (replaced by generic OpenRouterModel)"
echo ""

# Ask for confirmation
read -p "Remove these files? (y/N) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]
then
    rm -f glorybench/models/gpt_oss_120b.py
    rm -f glorybench/models/grok_4.py
    rm -f glorybench/models/deepseek_chat_v3.1.py
    rm -f glorybench/models/qwen3_235b_a22b_2507.py
    
    echo "✅ Cleanup complete!"
    echo ""
    echo "Kept files:"
    echo "  ✓ glorybench/models/__init__.py (model loader with defaults)"
    echo "  ✓ glorybench/models/openrouter_model.py (generic OpenRouter class)"
    echo "  ✓ glorybench/models/brightside_2.py (BYO provider example)"
    echo ""
    echo "All OpenRouter models now use 2-line YAML config instead!"
else
    echo "Cancelled - no files removed"
fi

