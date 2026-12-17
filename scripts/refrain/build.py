"""Build the Refrain example from local assets. Run in a separate working copy."""
import argparse
from pathlib import Path
import subprocess
import sys
import os
import numpy as np

p = argparse.ArgumentParser()
p.add_argument('--song', type=Path, help='Use the first 30 seconds and local GT_SFX library')
p.add_argument('--movie', action='store_true', help='Render and decode both MP4s')
args = p.parse_args()
song = args.song.resolve() if args.song else None
os.chdir(Path(__file__).resolve().parent)
assets = Path(os.environ.get('GT_PNG', 'D:/edit/asset/Growtopia_Extracted_PNG'))
if not (assets/'items_index.json').is_file() or not (assets/'01_all_rttex_png/game').is_dir():
    p.error('Set GT_PNG to the absolute path to your PNG library.')
if song and not song.is_file():
    p.error('Audio file not found.')
if not song and args.movie:
    p.error('Supply --song to render with music and effects.')
def run(script, *args):
    subprocess.run([sys.executable, '-B', script+'.py', *args], check=True)
for script in ('cast', 'decor', 'printshop'):
    run(script)
if song:
    run('mix', str(song))
elif not Path('syllables.npy').exists():
    np.save('syllables.npy', np.zeros(720))
run('blocking')
if args.movie:
    run('refrain', 'movie')
    run('verify')
else:
    run('refrain', '12', '86', '184', '345', '688')
    print('See Cast.png and look*.jpg. Silent test frames only.')
