"""Build the PDF from a fixed slide crop. Never rewrite the source PNGs."""
from concurrent.futures import ThreadPoolExecutor

import cv2 as cv
import img2pdf
import numpy as np


_CONTRAST = np.round(255 * (np.arange(256) / 255) ** 1.2).astype(np.uint8)


def should_enhance(box):
    return box[2] - box[0] < 1920


def _enhanced_page(path):
    image = cv.imdecode(np.fromfile(path, np.uint8), cv.IMREAD_COLOR)
    if image is None:
        raise ValueError(f'Cannot decode slide: {path}')
    up = cv.resize(image, None, fx=2, fy=2, interpolation=cv.INTER_LINEAR)
    sharp = cv.addWeighted(up, 2.55, cv.GaussianBlur(up, (15, 15), 2.32), -1.55, 0)
    smooth = cv.GaussianBlur(cv.LUT(sharp, _CONTRAST), (5, 5), 0.74)
    # Keep full color resolution for fine chart lines and colored text.
    ok, data = cv.imencode('.jpg', smooth, [
        cv.IMWRITE_JPEG_QUALITY, 95,
        cv.IMWRITE_JPEG_SAMPLING_FACTOR, cv.IMWRITE_JPEG_SAMPLING_FACTOR_444,
    ])
    if not ok:
        raise ValueError(f'Cannot encode slide: {path}')
    return data.tobytes()


def write_handout(paths, target, enhance):
    options = {}
    if enhance:
        with ThreadPoolExecutor(max_workers=5) as pool:
            paths = list(pool.map(_enhanced_page, paths))
        # Double the pixel density, keeping the original printed page size.
        options['layout_fun'] = img2pdf.get_fixed_dpi_layout_fun((192, 192))
    with target.open('xb') as pdf:
        img2pdf.convert(*paths, outputstream=pdf, **options)
