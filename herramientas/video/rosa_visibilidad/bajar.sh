#!/bin/bash
# bajar.sh nombre id url : descarga una creación de Magnific a crudo/ y apunta su id
curl -s -o "crudo/$1.png" "$3" && echo "$1 $2" >> ids.txt && echo "ok $1"
