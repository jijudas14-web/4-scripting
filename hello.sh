#!/bin/bash

if [ -z "$1" ]; then
    echo "Usage: $0 <name>"
    exit 1
fi

echo "Hello $1, right now the time is $(date '+%Y-%m-%d %H:%M:%S %Z')"
