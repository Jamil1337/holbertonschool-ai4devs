#!/bin/bash
# Script to greet a list of users and count them

users=("Alice" "Bob" "Charlie")
count=0

for user in "${users[@]}"; do
    if [ "$user" = "Bob" ]; then
        echo "Hello, $user!"
    else
        echo "Hello, $user!"
    fi
    count=$((count + 1))
done

echo "Total users greeted: $count"
