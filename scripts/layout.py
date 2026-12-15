"""Estimate a fixed slide panel from long edges across the talk."""
import cv2 as cv
import numpy as np


def boundaries(image):
    # Score long boundaries more highly than high-contrast letters.
    diff = cv.absdiff(image[2:], image[:-2]).max(2)
    scores = np.minimum(diff, 50).mean(1)
    n = len(image)
    found = {0: 0., n: 0.}
    for i in scores.argsort()[::-1]:
        if scores[i] < 6 or len(found) >= 12:
            break
        x = int(i + 1)
        if min(abs(x - j) for j in found) >= max(5, n * .005):
            found[x] = float(scores[i])
    return [(a, b, found[a]+found[b]) for a in found for b in found if b-a >= n*.36]


def locate(frames):
    median = np.median(frames, axis=0).astype(np.uint8)
    h, w = median.shape[:2]
    # Consistently neutral white background, with room for diagrams.
    white = cv.integral((median.min(2) > 228).astype('uint8'))
    best, box = 0., (0, 0, w, h)
    rows = boundaries(median)
    for x, r, sx in boundaries(median.transpose(1, 0, 2)):
        for y, b, sy in rows:
            ratio = (r-x)/(b-y)
            error = min(abs(ratio/ar-1) for ar in (16/9, 4/3, 1.6))
            area = (r-x)*(b-y)
            if error > .035 or area < .22*w*h:
                continue
            coverage = (white[b,r]-white[y,r]-white[b,x]+white[y,x])/area
            if coverage < .60:
                continue
            score = coverage + .18*area/(w*h) + .004*(sx+sy) - error*2
            if score > best:
                best, box = score, (x,y,r,b)
    return box


def preview(video, start, end, roi, path):
    cap = cv.VideoCapture(str(video))
    if not cap.isOpened():
        raise ValueError('Cannot open video')
    w, h = (int(cap.get(k)) for k in (3,4))
    fps, total = cap.get(5), cap.get(7)
    if not fps or total <= 0:
        raise ValueError('Missing video duration or fps')
    end = min(end, total/fps)
    if not 0 <= start < end:
        raise ValueError('Invalid time range')
    scale = min(1,960/w)
    size = round(w*scale), round(h*scale)
    frames = []
    for t in np.linspace(.06,.94,11):
        cap.set(cv.CAP_PROP_POS_FRAMES, int((start+t*(end-start))*fps))
        ok, frame = cap.read()
        if ok:
            frames.append(cv.resize(frame,size,interpolation=cv.INTER_AREA))
    cap.release()
    if not frames:
        raise ValueError('Cannot read preview')
    if roi is None:
        roi = [v/n for v,n in zip(locate(frames),size*2)]
    box = tuple(round(v*n) for v,n in zip(roi,(w,h)*2))
    x,y,r,b = box
    if not (0 <= x < r <= w and 0 <= y < b <= h):
        raise ValueError('Invalid ROI')
    a,c,d,e = [round(v*n) for v,n in zip(roi,size*2)]
    # A persistent conference frame outside the slide can identify cutaways.
    refs = np.stack([cv.resize(f,(160,90),interpolation=cv.INTER_AREA) for f in frames])
    reference = np.median(refs,axis=0).astype(np.uint8)
    mask = (np.abs(refs.astype(np.int16)-reference).max(3)<14).mean(0) >= .72
    mask[max(0,int(90*roi[1])-1):int(90*roi[3])+2,
         max(0,int(160*roi[0])-1):int(160*roi[2])+2] = False
    views = []
    for f in (frames[0],frames[len(frames)//2],frames[-1]):
        cv.rectangle(f,(a,c),(d-1,e-1),(0,0,255),3)
        views.append(cv.resize(f,(640,round(640*h/w))))
    cv.imencode('.jpg',np.vstack(views))[1].tofile(str(path))
    return box, (w,h), fps, end, (reference,mask)
