"""Local, single-pass slide extraction. All decisions use small previews."""
import argparse
import json
import time
from pathlib import Path

import av
import cv2 as cv
import numpy as np
from handout import should_enhance, write_handout
from layout import preview


def samples(video, box, start, end, interval, context):
    x, y, r, b = box
    reference,mask = context
    check_context = mask.mean() > .05
    converter = av.video.reformatter.VideoReformatter()
    with av.open(str(video)) as container:
        stream = container.streams.video[0]
        stream.thread_type = 'AUTO'
        if interval >= .4 and float(stream.average_rate or 0) >= 20:
            stream.codec_context.skip_frame = 'NONREF'
        origin = stream.start_time or 0
        if start:
            container.seek(origin + int(start / stream.time_base), stream=stream)
        due = start
        for frame in container.decode(stream):
            if frame.pts is None:
                continue
            t = float((frame.pts-origin)*stream.time_base)
            if t >= end:
                break
            if t < due - .0001:
                continue
            due += interval * max(1, int((t-due)/interval)+1)
            im = converter.reformat(frame,format='bgr24').to_ndarray()
            if check_context:
                outer = cv.resize(im,(160,90),interpolation=cv.INTER_AREA)
                diff = cv.absdiff(outer,reference).max(2)
                if (diff[mask]>24).mean() > .38:
                    continue
            yield round(t,3), im[y:b,x:r]


def small(im):
    return cv.resize(im,(640,360),interpolation=cv.INTER_AREA)


def changed(a,b):
    diff = cv.absdiff(a,b)
    mask = cv.inRange(diff,(0,0,0),(36,36,36))
    return mask.size - cv.countNonZero(mask)


def relation(a,b):
    if changed(a,b) < 115:
        return 'repeat'
    # Additions retain the old text. Replaced text removes visible strokes.
    # Use a signed brightness test with a small tolerance for codec noise.
    old, new = [cv.cvtColor(im,cv.COLOR_BGR2GRAY) for im in (a,b)]
    loss = cv.countNonZero(cv.threshold(cv.subtract(new,old),38,255,cv.THRESH_BINARY)[1])
    gain = cv.countNonZero(cv.threshold(cv.subtract(old,new),38,255,cv.THRESH_BINARY)[1])
    if (np.mean(old>212) > .50 and gain >= 100 and
            loss <= min(110, 20+.035*gain) and changed(a[:60],b[:60]) < 100):
        return 'build'
    return 'page'


def stable(frames, threshold, interval):
    anchor = None
    for t, im in frames:
        thumb = small(im)
        if anchor is None or t-last > max(1.,interval*1.7) or changed(anchor,thumb) >= 115:
            if anchor is not None and last-first >= threshold:
                yield first, last, pick, best, anchor
            first = pick = t
            anchor, best = thumb, im
        elif t-first <= 2:
            # Let the frame settle after the transition.
            pick, best, anchor = t, im, thumb
        last = t
    if anchor is not None and last-first >= threshold:
        yield first, last, pick, best, anchor


def quick_review(items, out):
    """One overview when possible. Never silently omit pages in long talks."""
    layout = cv.imdecode(np.fromfile(str(out/'layout.jpg'),np.uint8),cv.IMREAD_COLOR)
    panels = np.vsplit(layout,3)
    header = np.hstack([cv.resize(p,(420,236),interpolation=cv.INTER_AREA) for p in panels])
    for offset in range(0,len(items),40):
        group = items[offset:offset+40]
        sheet = np.full((236+166*((len(group)+4)//5),1260,3),235,np.uint8)
        sheet[:236] = header
        for j,(pic,tag) in enumerate(group):
            x,y = j%5*252,236+j//5*166
            sheet[y:y+141,x:x+252] = cv.resize(pic,(252,141),interpolation=cv.INTER_AREA)
            color = (160,64,10) if tag=='saved' else (16,61,176)
            cv.putText(sheet,f'#{offset+j+1} {tag}',(x+6,y+160),
                       cv.FONT_HERSHEY_SIMPLEX,.59,color,1,cv.LINE_AA)
        name = out/f'quick-{offset//40+1:03}.jpg'
        cv.imencode('.jpg',sheet,[cv.IMWRITE_JPEG_QUALITY,91])[1].tofile(str(name))


def overview(items, out):
    for i in range(0,len(items),24):
        batch = items[i:i+24]
        sheet = np.full((206*((len(batch)+3)//4),1280,3),242,np.uint8)
        for j,(pic,label) in enumerate(batch):
            x,y = (j%4)*320,(j//4)*206
            sheet[y:y+180,x:x+320] = cv.resize(pic,(320,180),interpolation=cv.INTER_AREA)
            cv.putText(sheet,label,(x+5,y+199),cv.FONT_HERSHEY_SIMPLEX,.48,(50,50,50),1,cv.LINE_AA)
        cv.imencode('.jpg',sheet,[cv.IMWRITE_JPEG_QUALITY,92])[1].tofile(str(out/f'review-{i//24+1}.jpg'))


def export(states,out,merge,enhance=False):
    history, log, pictures, files = [], [], [], []
    pending = None

    def save(state,merged=False):
        _,_,t,im,thumb = state
        if merged:
            (out/'merged').mkdir(exist_ok=True)
            path = out/'merged'/f'state_{len(log):04d}_{t:.2f}s.png'
        else:
            path = out/f'slide_{len(files)+1:04d}_{t:.2f}s.png'
        cv.imencode('.png',im,[cv.IMWRITE_PNG_COMPRESSION,3])[1].tofile(str(path))
        log[-1]['file'] = path.relative_to(out).as_posix()
        if not merged:
            files.append(str(path))
            history.append(thumb)

    for state in states:
        first,last,t,im,thumb = state
        if cv.cvtColor(thumb,cv.COLOR_BGR2GRAY).std()<4:
            continue
        action = 'page'
        if pending:
            action = relation(pending[-1],thumb)
            if action == 'repeat':
                pending = (pending[0],last,*pending[2:])
                log[-1]['end'] = last
                continue
            if action == 'build' and merge and first-pending[1] < 4:
                save(pending,merged=True)
                log[-1]['decision']='merged'
            else:
                save(pending)
            pending = None
        duplicate = any(changed(old,thumb)<115 for old in history)
        log.append(dict(start=first,end=last,screenshot=t,decision='repeat' if duplicate else 'saved'))
        pictures.append((thumb,f'#{len(log)}  {int(t//60):02}:{int(t%60):02}'))
        if not duplicate:
            pending = state
    if pending:
        save(pending)
    overview([(p,s+'  '+row['decision']) for (p,s),row in zip(pictures,log)],out)
    if (out/'layout.jpg').exists():
        quick_review([(p,row['decision']) for (p,_),row in zip(pictures,log)],out)
    if not files:
        raise ValueError('No stable pages found. Check layout.jpg and --roi.')
    write_handout(files, out/'slides.pdf', enhance)
    return log,len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video',type=Path)
    parser.add_argument('--output',type=Path,default=Path('slides'))
    parser.add_argument('--roi',type=float,nargs=4,metavar=('LEFT','TOP','RIGHT','BOTTOM'))
    parser.add_argument('--start',type=float,default=0.)
    parser.add_argument('--end',type=float,default=float('inf'))
    parser.add_argument('--interval',type=float,default=.5)
    parser.add_argument('--stable',type=float,default=.9)
    parser.add_argument('--keep-builds',action='store_true')
    parser.add_argument('--no-enhance', action='store_true',
                        help='Embed original PNGs even for crops narrower than 1920 px')
    parser.add_argument('--preview',action='store_true')
    a = parser.parse_args()
    if not a.interval>0 or not a.stable>=0:
        parser.error('Use positive interval and nonnegative stable duration')
    out = a.output
    out.mkdir(parents=True,exist_ok=True)
    if any(out.iterdir()):
        parser.error('Choose an empty output folder to protect previous results.')
    cv.setNumThreads(2)
    tick = time.perf_counter()
    box,size,fps,end,context = preview(a.video,a.start,a.end,a.roi,out/'layout.jpg')
    print('Video',size,'ROI',box,flush=True)
    if a.preview:
        return
    frames = samples(a.video,box,a.start,end,a.interval,context)
    enhance = not a.no_enhance and should_enhance(box)
    log,n = export(stable(frames,a.stable,a.interval),out,not a.keep_builds,enhance)
    elapsed = round(time.perf_counter()-tick,2)
    report = dict(size=size,roi=box,fps=fps,start=a.start,end=end,interval=a.interval,
                  stable=a.stable,seconds=elapsed,pages=n,pdf_enhanced=enhance,states=log)
    (out/'manifest.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print(f'{len(log)} states -> {n} pages in {elapsed}s: {out / "slides.pdf"}')
    print('PDF: 2x enhanced JPEG' if enhance else 'PDF: original PNG')
    print(f'Quick review: {(len(log)+39)//40} sheet(s), starting at {out / "quick-001.jpg"}')


if __name__ == '__main__':
    main()
