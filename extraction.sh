#!/bin/bash

URL="https://www.amfiindia.com/spages/NAVAll.txt"

curl -s "$URL" > NAVAll.txt

tail -n +2 NAVAll.txt | cut -d';' -f4,7 | sed 's/;/	/g' > data.tsv

echo "[" > data.json
tail -n +2 NAVAll.txt | cut -d';' -f4,7 | sed -E 's/([^;]+);([^;]+)/{"schemeName":"\1","assetValue":"\2"}/g' | sed '$!s/$/,/' >> data.json
echo "]" >> data.json

rm NAVAll.txt

echo "Data saved to data.tsv and data.json"