#!/bin/bash
# Runs the verifier. pytest and pytest-json-ctrf are baked into the environment
# image (environment/Dockerfile), so nothing is installed here.

mkdir -p /logs/verifier

# Do not use `set -e`: a failing verifier must still record reward 0.
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

if [ "$status" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
