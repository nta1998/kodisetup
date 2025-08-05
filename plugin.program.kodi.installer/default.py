import xbmc, xbmcvfs, xbmcaddon
import os
import zipfile
import tempfile

URL = 'https://drive.google.com/uc?export=download&id=1mvxOxZVm03Tw9nzSGCRG2HWMzV7QzdLk'
HOME = xbmcvfs.translatePath('special://home/')
KODI_HOME = os.path.join(HOME, '')

def download_template(dest):
    import urllib.request
    urllib.request.urlretrieve(URL, dest)

def extract_zip(zip_path, target):
    with zipfile.ZipFile(zip_path, 'r') as z:
        z.extractall(target)

def install():
    temp = tempfile.mkdtemp()
    zip_file = os.path.join(temp, 'template.zip')
    try:
        xbmc.executebuiltin('Notification(Installation,Downloading template...,5000)')
        download_template(zip_file)
        xbmc.executebuiltin('Notification(Installation,Extracting,5000)')
        extract_zip(zip_file, temp)
        xbmc.executebuiltin('Notification(Installation,Installing template...,5000)')
        for folder in ['addons', 'userdata']:
            src = os.path.join(temp, folder)
            dst = os.path.join(KODI_HOME, folder)
            if xbmcvfs.exists(dst):
                xbmcvfs.rmdir(dst, True)
            xbmcvfs.copy(src, dst)
        xbmc.executebuiltin('Notification(Installation,Done! Kodi will restart now,5000)')
        xbmc.executebuiltin('Quit')
    except Exception as e:
        xbmc.executebuiltin(f'Notification(Installation failed,{str(e)},5000)')
    finally:
        import shutil
        shutil.rmtree(temp)

if __name__ == '__main__':
    install()
