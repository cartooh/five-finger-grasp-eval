# SPDX-License-Identifier: Apache-2.0
"""Offscreen rendering helpers (set MUJOCO_GL=egl on headless machines)."""
from __future__ import annotations

import os

os.environ.setdefault("MUJOCO_GL", "egl")

import mujoco  # noqa: E402
import numpy as np  # noqa: E402


def make_camera(lookat, distance=0.55, azimuth=135.0, elevation=-25.0):
    cam = mujoco.MjvCamera()
    cam.type = mujoco.mjtCamera.mjCAMERA_FREE
    cam.lookat[:] = lookat
    cam.distance, cam.azimuth, cam.elevation = distance, azimuth, elevation
    return cam


class Recorder:
    """Collects frames during a trial at a fixed frame rate, with a phase caption."""

    def __init__(self, model, lookat=(0, 0, 0.08), fps=30, width=640, height=480, distance=0.6,
                 azimuth=135.0, elevation=-25.0):
        self.renderer = mujoco.Renderer(model, height=height, width=width)
        self.cam = make_camera(lookat, distance, azimuth, elevation)
        self.fps, self.frames, self.phases, self._next_t = fps, [], [], 0.0
        self.opt = mujoco.MjvOption()
        self.opt.geomgroup[3] = 0  # hide collision hulls of the object

    def capture(self, m, d, phase, force=False):
        if not force and d.time < self._next_t:
            return
        if not force:
            self._next_t = d.time + 1.0 / self.fps
        self.renderer.update_scene(d, camera=self.cam, scene_option=self.opt)
        self.frames.append(self.renderer.render().copy())
        self.phases.append(phase)

    def reset_clock(self):
        self._next_t = 0.0

    def save(self, path, caption_fn=None):
        import imageio.v2 as imageio
        from PIL import Image, ImageDraw

        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        out = []
        for f, ph in zip(self.frames, self.phases):
            im = Image.fromarray(f)
            dr = ImageDraw.Draw(im)
            text = ph if caption_fn is None else caption_fn(ph)
            dr.rectangle([0, 0, im.width, 18], fill=(0, 0, 0))
            dr.text((4, 3), text, fill=(255, 255, 255))
            out.append(np.asarray(im))
        if path.endswith(".png"):
            imageio.imwrite(path, out[-1])
        else:
            imageio.mimwrite(path, out, fps=self.fps, quality=6, macro_block_size=8)

    def close(self):
        self.renderer.close()
