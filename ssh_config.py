#!/usr/bin/env python3
"""ssh_config - Parse and manage SSH config files."""
import sys, os, pathlib, re

def parse_config(path):
    hosts = {}
    current = None
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'): continue
        m = re.match(r'Host\s+(.+)', line, re.IGNORECASE)
        if m:
            current = m.group(1).strip()
            hosts[current] = {}
        elif current:
            k, _, v = line.partition(' ')
            hosts[current][k.strip()] = v.strip()
    return hosts

def show(hosts, name=None):
    for host, opts in hosts.items():
        if name and name != host: continue
        print(f"  📡 {host}")
        for k, v in opts.items():
            print(f"    {k}: {v}")

def add(path, name, hostname, user=None, port=None, key=None):
    with open(path, 'a') as f:
        f.write(f"\nHost {name}\n  HostName {hostname}\n")
        if user: f.write(f"  User {user}\n")
        if port: f.write(f"  Port {port}\n")
        if key: f.write(f"  IdentityFile {key}\n")
    print(f"Added {name} -> {hostname}")

def main():
    args = sys.argv[1:]
    config = os.path.expanduser('~/.ssh/config')
    if not args or '-h' in args:
        print("Usage:\n  ssh_config.py list\n  ssh_config.py show NAME\n  ssh_config.py add NAME HOST [--user U] [--port P] [--key K]"); return
    if args[0] == 'list':
        if not os.path.exists(config): print("No ~/.ssh/config"); return
        hosts = parse_config(config)
        for h in hosts: print(f"  {h}")
    elif args[0] == 'show':
        show(parse_config(config), args[1] if len(args)>1 else None)
    elif args[0] == 'add' and len(args) >= 3:
        user = args[args.index('--user')+1] if '--user' in args else None
        port = args[args.index('--port')+1] if '--port' in args else None
        key = args[args.index('--key')+1] if '--key' in args else None
        add(config, args[1], args[2], user, port, key)

if __name__ == '__main__': main()
