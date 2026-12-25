#!/bin/bash
# AI の利用者から外へ出る通信を、手元の中継だけにする（Linux 用。管理者で動かす。再起動すると消える）
# 使い方: sudo scripts/limit_network.sh on|off <AIの利用者名> <中継のポート>
set -euo pipefail
case "$1" in on) op=-A;; off) op=-D;; *) exit 2;; esac
for t in iptables ip6tables; do
  [ $t = iptables ] && $t $op OUTPUT -m owner --uid-owner "$2" -p tcp -d 127.0.0.1 --dport "$3" -j ACCEPT
  $t $op OUTPUT -m owner --uid-owner "$2" -j REJECT
done
echo "$2 の通信: $1"
