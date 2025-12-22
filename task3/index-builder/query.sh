#!/bin/bash
if [ -z "$1" ]; then
    echo "Usage: ./query.sh your query here"
    exit 1
fi

docker compose run --build --rm --interactive --tty main --query "$*"

