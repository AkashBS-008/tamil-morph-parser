#!/usr/bin/env python
import urllib.request
import json

# Get latest Foma release from GitHub
api_url = 'https://api.github.com/repos/mhulden/foma/releases/latest'
print('Fetching latest Foma release...')

try:
    req = urllib.request.Request(api_url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=10) as response:
        data = json.loads(response.read().decode())
        tag = data.get('tag_name', 'unknown')
        print(f'Latest release: {tag}\n')
        
        windows_asset = None
        for asset in data.get('assets', []):
            if 'windows' in asset['name'].lower() or 'win32' in asset['name'].lower() or 'win64' in asset['name'].lower():
                windows_asset = asset
                break
        
        if windows_asset:
            url = windows_asset['browser_download_url']
            name = windows_asset['name']
            print(f'Found Windows binary: {name}')
            print(f'Download URL: {url}')
            print(f'\nDownloading... (this may take a moment)')
            
            dest = f'D:/thamizhi-morph-master/{name}'
            urllib.request.urlretrieve(url, dest)
            size_mb = __import__('os').path.getsize(dest) / (1024*1024)
            print(f'✓ Downloaded successfully! ({size_mb:.1f} MB)')
            print(f'Saved to: {dest}')
        else:
            print('No Windows binary found in latest release')
            print('Available assets:')
            for asset in data.get('assets', []):
                print(f'  - {asset["name"]}')
except Exception as e:
    print(f'Error: {e}')
