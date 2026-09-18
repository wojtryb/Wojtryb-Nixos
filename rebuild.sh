#!/usr/bin/env bash

# SCRIPT_DIR=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )

sudo nixos-rebuild switch --flake .#piotr
home-manager switch --flake .#ptryb@piotr
sudo nix flake update
# NOTE: run "nix-shell -p home-manager" to download HM

# Delete all old generations and update boot
# sudo nix-collect-garbage --delete-old
# sudo /run/current-system/bin/switch-to-configuration boot
