# Redis Sandbox on AWS Lightsail
 
## What this is
Hands-on sandbox to practice ServerOS + caching fundamentals
 
## Stack
- Ubuntu 22.04 (Lightsail) - Redis (secured: bind 127.0.0.1, protected-mode yes, 
`requirepass`) - UFW firewall (default deny inbound, allow OpenSSH) - Python 
`redis` client
 
## What I did
1. Hardened VM (UFW firewall installed and enabled), installed Redis
2. Secured Redis (`bind 127.0.0.1 ::1`, `potected-mode` `supervised systemd`, `requirepass`, AOF append only file logging enabled)
3. Benchmarked: `GET/SET, 10k ops` → **~56.8k req/s** on 1 vCPU / 1GB plan
4. Wrote a tiny Python client to verify set/get
 
## Commands
- sudo apt update && sudo apt upgrade -y 
- sudo apt install ufw -y
- sudo ufw allow OpenSSH 
- sudo ufw enable 
- sudo apt install redis-server -y
- sudo nano /etc/redis/redis.conf
- sudo systemctl restart redis
- redis-benchmark -a password -t get, set -n 10000 -q

