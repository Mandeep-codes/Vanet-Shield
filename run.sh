#!/bin/bash

echo "  "
echo "  ██╗   ██╗ █████╗ ███╗   ██╗███████╗████████╗    ███████╗██╗  ██╗██╗███████╗██╗     ██████╗ "
echo "  ██║   ██║██╔══██╗████╗  ██║██╔════╝╚══██╔══╝    ██╔════╝██║  ██║██║██╔════╝██║     ██╔══██╗"
echo "  ██║   ██║███████║██╔██╗ ██║█████╗     ██║       ███████╗███████║██║█████╗  ██║     ██║  ██║"
echo "  ╚██╗ ██╔╝██╔══██║██║╚██╗██║██╔══╝     ██║       ╚════██║██╔══██║██║██╔══╝  ██║     ██║  ██║"
echo "   ╚████╔╝ ██║  ██║██║ ╚████║███████╗   ██║       ███████║██║  ██║██║███████╗███████╗██████╔╝"
echo "    ╚═══╝  ╚═╝  ╚═╝╚═╝  ╚═══╝╚══════╝   ╚═╝       ╚══════╝╚═╝  ╚═╝╚═╝╚══════╝╚══════╝╚═════╝ "
echo "  "
echo "  🚗 Next-Generation Highway Emergency Detection System"
echo "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  "

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "  ❌ Python 3 not found. Please install Python 3.8+"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
echo "  ✅ Python $PYTHON_VERSION detected"

# Create venv
if [ ! -d "venv" ]; then
    echo "  📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate
source venv/bin/activate

# Install dependencies
echo "  📥 Installing dependencies..."
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt

echo "  "
echo "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  🚀 LAUNCHING VANET SHIELD SYSTEM"
echo "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  "
echo "  🌐 Dashboard: http://localhost:3000"
echo "  🔬 Press Ctrl+C to stop"
echo "  "
echo "  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  "

# Run
python3 main.py
