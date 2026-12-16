import tempfile
import unittest
from pathlib import Path

import cv2 as cv
import numpy as np
from run import export, relation, stable
from layout import locate
from handout import should_enhance, write_handout


def page(lines, title='Lecture'):
    im = np.full((360,640,3),255,np.uint8)
    for i,text in enumerate([title,*lines]):
        cv.putText(im,text,(38,40+i*65),0,.85,(22,45,33),2)
    return im


class Checks(unittest.TestCase):
    def test_pdf_enhancement(self):
        self.assertTrue(should_enhance((400, 0, 2319, 1080)))
        self.assertFalse(should_enhance((400, 0, 2320, 1080)))
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            png = folder / '课件.png'
            original = cv.imencode('.png', page(['Small numbers: 2.19%']))[1].tobytes()
            png.write_bytes(original)
            for enhance, codec in [(True, b'DCTDecode'), (False, b'FlateDecode')]:
                target = folder / f'{enhance}.pdf'
                write_handout([str(png)], target, enhance)
                self.assertIn(codec, target.read_bytes())
                self.assertEqual(png.read_bytes(), original)
                with self.assertRaises(FileExistsError):
                    write_handout([str(png)], target, enhance)

    def test_titles_and_replacements(self):
        a = page(['first','second'])
        self.assertEqual(relation(a,page(['first','second'],'Results')),'page')
        self.assertEqual(relation(a,page(['first','revised'])),'page')
        self.assertEqual(relation(a,a),'repeat')

    def test_build_cursor_and_return(self):
        lines = ['One','Two','Three','Four']
        pages = [page(lines[:i]) for i in range(1,5)]
        other = page(['Next'],'Results')
        frames = [(t+j*.5,im) for t,im in zip([0,6,8,10,12,14,16],
                  [pages[0],pages[0],*pages[1:],other,pages[-1]]) for j in range(4)]
        with tempfile.TemporaryDirectory() as d:
            log,n = export(stable(frames,.9,.5),Path(d),True)
            self.assertEqual(n,2)
            self.assertEqual([s['decision'] for s in log],['merged']*3+['saved','saved','repeat'])
            self.assertTrue(all((Path(d)/s['file']).exists() for s in log if 'file' in s))

    def test_short_flash(self):
        a,b = page(['first']),page(['other'])
        self.assertEqual(len(list(stable([(0,a),(.5,a),(1,a),(1.5,b)],.9,.5))),1)

    def test_layout(self):
        frame = np.full((540,960,3),50,np.uint8)
        frame[100:460,300:940] = page(['a','b'])
        np.testing.assert_allclose(locate([frame]*5),(300,100,940,460),atol=2)


if __name__ == '__main__':
    unittest.main()
