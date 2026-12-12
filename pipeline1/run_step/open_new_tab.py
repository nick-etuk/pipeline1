import os
import subprocess
from pipeline1.lib.config import config
from pipeline1.lib.logging import log


def open_new_tab():
    my_env = os.environ.copy()

    if config['my_os'] == 'win':
        if 'VIRTUAL_ENV' in my_env:
            subprocess.run(['wt.exe', '-w', '0', 'new-tab', '-d', '.', 'pwsh', '-NoExit', '-Command', ". '$env:VIRTUAL_ENV\\Scripts\\Activate.ps1'"], env=my_env, check=False)
        else:
            log.warn("$env:VIRTUAL_ENV not set. Not activating virtual environment.")
            # subprocess.run(['wt.exe', '-w', '0','new-tab', 'pwsh', '-NoExit'], env=my_env,check=False)
            subprocess.run(['wt.exe', '-w', '0', 'new-tab', '-d', '.', 'pwsh', '-NoExit'], env=my_env, check=False)
        return
    
    if config['vm'] == 'wsl':
        log.debug("WSL detected, opening new Windows Terminal tab. Terminal_login.sh will then run the next sheduled step.")
        subprocess.run(['wt.exe', '-w', '0', 'new-tab', '--colorScheme', 'Campbell Powershell', '--title', 'Pipeline1', '-p', 'Ubuntu'], env=my_env, check=False)
        return
    
    if config['my_os'] in ['ubuntu', 'macos']:
        subprocess.run(['ttab'], shell=True, env=my_env, check=False)