import PyInstaller.__main__
import shutil

def build_with_spec():
    PyInstaller.__main__.run(['OrVD.py', '--name=FPLKursant.1', '--onefile', '--console', '--clean',
                              '--distpath=dist', '--workpath=build', '--specpath=.'])
if __name__ == ('__main__'):
    build_with_spec()
