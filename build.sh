#!/usr/bin/env bash
# Build script for Sphinx-based website
# Run: ./build.sh or bash build.sh

set -e

echo "🔨 Building Sphinx documentation..."
echo "================================="

# Clean previous build
echo "🧹 Cleaning previous build..."
rm -rf build/html

# Run Sphinx build
echo "📚 Building with Sphinx v9.1+..."
sphinx-build -b html -d build/doctrees src build/html

echo ""
echo "✅ Build succeeded! The HTML pages are in build/html/."