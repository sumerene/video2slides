"""Rebuild a PDF by state numbers printed on review sheets, without decoding again."""
import argparse
import json
from pathlib import Path

from handout import write_handout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder',type=Path)
    parser.add_argument('--exclude',type=int,nargs='+',default=[])
    parser.add_argument('--restore',type=int,nargs='+',default=[])
    parser.add_argument('--output',type=Path)
    parser.add_argument('--no-enhance', action='store_true', help='Embed original PNGs')
    a = parser.parse_args()
    manifest = json.loads((a.folder/'manifest.json').read_text(encoding='utf-8'))
    rows = manifest['states']
    for i in a.restore + a.exclude:
        if not 1 <= i <= len(rows) or 'file' not in rows[i-1]:
            parser.error(f'State {i} has no source image')
    paths = [str(a.folder/row['file']) for i,row in enumerate(rows,1)
             if (row['decision']=='saved' or i in a.restore) and i not in a.exclude]
    if not paths:
        parser.error('No slides selected')
    target = a.output or a.folder/'final.pdf'
    # Older runs always used the original PNGs.
    enhance = manifest.get('pdf_enhanced', False) and not a.no_enhance
    write_handout(paths, target, enhance)
    print(f'{len(paths)} pages -> {target}')


if __name__ == '__main__':
    main()
