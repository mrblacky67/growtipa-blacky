"""Run the selected Sinner's Voice production passes with isolated module imports."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
S1, S2, S3 = 'scene1/Concert12', 'scene2/Cut06', 'scene3/Cut05'
S4, END, S5, FILM = 'scene4/Cut05', 'scene4/Cut06', 'scene5/Cut06', 'Film/Cut07'
PASSES = {
    'sets': [(S1+'/bg', 'build_kit build_reverse build_reverse_layers'),
             (S2, 'build_room suffocate porch')],
    'concert': [(S1, 'concert_mix check_hands blocking render_scene check_scene')],
    'room': [(S2, 'concert check_steps mix check_edit render_scene check_scene')],
    'solo': [(S3, 'sound render_scene review')],
    'run': [(S4, 'blink mix cut deliver continuity check_garden check_dawn'), (END, 'end')],
    'ward': [(S5, 'picture sound overlay deliver motion_check check')],
    'film': [(FILM, 'render_vo assemble')],
    'verify': [(FILM, 'check_type verify')],
}

def check():
    """Offline checkout test. No assets, audio, third-party imports or GPU needed."""
    files = sorted(p for p in ROOT.rglob('*.py')
                   if not any(part.startswith('.') for part in p.relative_to(ROOT).parts))
    for path in files:
        compile(path.read_text(encoding='utf-8-sig'), str(path), 'exec')
    for steps in PASSES.values():
        for folder, scripts in steps:
            for name in scripts.split():
                script = ROOT / folder / (name+'.py')
                if not script.is_file():
                    raise FileNotFoundError(script)
    for folder, count in [(S1+'/bg', 23), (S2+'/room', 17)]:
        present = list((ROOT / folder).rglob('*.png'))
        if len(present) < count:
            raise ValueError(f'{folder} needs {count} texture cards, found {len(present)}')
    for path in ['scene2/Cut06/Study/objects.txt', 'scene2/Cut06/Study/stride.json',
                 'scene1/Concert12/bg/kit/geometry.json', FILM+'/VO - English.srt']:
        if not (ROOT / path).is_file():
            raise FileNotFoundError(path)
    print(f'Checkout OK. {len(files)} Python files, production steps, sets and cues.')

def inputs():
    """Report all missing external files together before a full production run."""
    gt = Path(os.getenv('GT_PNG') or ROOT.parents[1] / 'assets' / 'Growtopia_Extracted_PNG').expanduser()
    sfx = Path(os.environ.get('GT_SFX', 'D:/edit/asset/sfx/sfx'))
    fonts = Path(os.environ.get('GT_FONTS', 'C:/Windows/Fonts'))
    crowd = Path(os.environ.get('GT_CROWD', ROOT/S1/'Audio'))
    required = [gt/'items_index.json', gt/'01_all_rttex_png/game',
                fonts/'Montserrat-Regular.ttf', fonts/'Montserrat-Italic.ttf',
                crowd/'mv_amb_crowd.wav',
                ROOT/S2/'Audio/black_kumizhi-dreamy-cinematic-riser-523158.mp3',
                ROOT/S3/'Audio/Belle B.mp3', ROOT/S3/'Audio/Color-Hakubi.m4a',
                ROOT/S4/'Audio/Dareka.m4a']
    missing = [str(p) for p in required if not p.exists()]
    patterns = ['clothing ruffle*.mp3','ambience-gentle-wind*.mp3','ambience-crickets-light*.mp3',
                'birds-in*.mp3','Clean Wall*.mp3','footsteps_hallway*.mp3',
                'ambience-brief-but-intense-rain*.mp3','Dark Wind Ambience*.mp3',
                'woosh-low-end*.mp3','Epic_Riser.wav','*Dark Cinematic Rise - 02*']
    names = [p.name for p in sfx.rglob('*') if p.is_file()]
    from fnmatch import fnmatch
    missing += [str(sfx / pat) for pat in patterns if not any(fnmatch(n, pat) for n in names)]
    if missing:
        raise SystemExit('Missing local inputs\n  '+'\n  '.join(missing))
    print('Local input paths OK. GPU and codecs are tested by the renderers.')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('step', choices=['check', 'inputs', 'all', *PASSES], default='check', nargs='?')
    args = parser.parse_args()
    check()
    if args.step in ('all', 'inputs'):
        inputs()
    if args.step in ('check', 'inputs'):
        return
    for folder in [S1,S2,S3,S4,END,S5,FILM]:
        for output in ['Final', 'Study']:
            (ROOT / folder / output).mkdir(exist_ok=True)
    # The final texture cards are already checked in. Rebuild only on explicit request.
    sequence = [n for n in PASSES if n != 'sets'] if args.step == 'all' else [args.step]
    for name in sequence:
        for folder, scripts in PASSES[name]:
            for script in scripts.split():
                print(f'\n{folder} / {script}.py', flush=True)
                subprocess.run([sys.executable, '-B', script+'.py'], cwd=ROOT/folder, check=True)

if __name__ == '__main__':
    main()
