import math
import unittest
from codex_whip import DURATION, H, IMPACT, Playback, POSES, PROMPTS, W, pose_at, spline


class AnimationTests(unittest.TestCase):
    def test_geometry_is_finite_and_contained(self):
        for i in range(301):
            for x,y in spline(pose_at(i*DURATION/300)):
                self.assertTrue(math.isfinite(x) and math.isfinite(y))
                self.assertTrue(0<=x<=W and 0<=y<=H)

    def test_hit_reaches_icon_edge(self):
        self.assertEqual(spline(pose_at(IMPACT))[-1],(395,176))

    def test_rest_recovers(self):
        self.assertEqual(pose_at(-1),pose_at(DURATION+1))

    def test_interpolation_is_contiguous(self):
        for t,_ in POSES[1:-1]:
            for a,b in zip(pose_at(t-.0001),pose_at(t+.0001)):
                self.assertLess(math.dist(a,b),.02)

    def test_timeline_and_restart(self):
        state=Playback()
        self.assertEqual(state.sample(1),(0,False))
        state.start(1)
        self.assertEqual(state.sample(1.25),(.25,True))
        state.start(1.3)
        self.assertAlmostEqual(state.sample(1.4)[0],.1)
        self.assertEqual(state.sample(3),(0,False))

    def test_reduce_motion_is_static(self):
        state=Playback(reduced=True)
        state.start(1)
        self.assertEqual(state.sample(1.1),(IMPACT,True))
        self.assertEqual(state.sample(1.3),(0,False))

    def test_prompt_is_plain_text(self):
        self.assertEqual(set(PROMPTS),{"Vietnamese","English"})
        self.assertTrue(all(s.strip()==s and s.isprintable() for s in PROMPTS.values()))


if __name__=="__main__":
    unittest.main()
