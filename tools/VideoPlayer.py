import pygame
import numpy as np
import ffpyplayer.player
import ffpyplayer.pic
from Widgets import Widgets, GUI_ids
from Mouse import Mouse

class VideoPlayer(Widgets):
    def __init__(self, mouse: Mouse, video_path, size=None, loop=False, pos=(0, 0),
                 clicked_program=None, onDestroy=None):
        self.video_path = video_path
        self.loop = loop
        self.player = ffpyplayer.player.MediaPlayer(video_path)
        self.playing = True
        self.finished = False
        self.last_frame = None
        self.pending_frame = None
        self.scaler = None
        self.start_time = None
        self.pos = tuple(pos)
        self.pending_seek = False

        meta = self.player.get_metadata()
        self.video_size = tuple(int(x) for x in meta.get('src_vid_size', (640, 360)))
        self.size = tuple(int(x) for x in size) if size is not None else self.video_size

        rect = pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])
        super().__init__(mouse, rect, onDestroy)

        global GUI_ids
        self.id = str(len(GUI_ids))
        GUI_ids[self.id] = (self, clicked_program)
        self.program = clicked_program

        fps_raw = meta.get('frame_rate', 30.0)
        if isinstance(fps_raw, (tuple, list)):
            if len(fps_raw) == 2 and all(isinstance(x, (int, float)) for x in fps_raw) and fps_raw[1] != 0:
                self.fps = float(fps_raw[0]) / float(fps_raw[1])
            else:
                self.fps = 30.0
        elif isinstance(fps_raw, (int, float)):
            self.fps = float(fps_raw)
        else:
            self.fps = 30.0
        if self.fps <= 0:
            self.fps = 30.0

    def set_size(self, size):
        self.size = tuple(int(x) for x in size)
        self.scaler = None
        self.pending_frame = None
        self.start_time = None
        self.rect = pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])

    def set_pos(self, pos):
        self.pos = tuple(pos)
        self.rect = pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])

    def _frame_to_surface(self, img):
        if isinstance(img, ffpyplayer.pic.Image):
            w, h = img.get_size()
            pix_fmt = img.get_pixel_format()
            if self.scaler is None:
                self.scaler = ffpyplayer.pic.SWScale(
                    w, h, pix_fmt,
                    ow=self.size[0], oh=self.size[1],
                    ofmt='rgb24'
                )
            out_img = self.scaler.scale(img)
            try:
                data = out_img.to_memoryview()
                arr = np.frombuffer(data, dtype=np.uint8)
            except (AttributeError, TypeError):
                data = out_img.to_bytearray()
                if isinstance(data, (list, tuple)):
                    data = data[0]
                arr = np.frombuffer(data, dtype=np.uint8)
            arr = arr.reshape(self.size[1], self.size[0], 3)
            surf = pygame.surfarray.make_surface(arr.swapaxes(0, 1))
        else:
            arr = np.ascontiguousarray(img.swapaxes(0, 1))
            surf = pygame.surfarray.make_surface(arr)
            if surf.get_size() != self.size:
                surf = pygame.transform.scale(surf, self.size)
        return surf

    def _cache_key(self):
        return super()._cache_key() + (id(self.last_frame), self.playing, self.pending_frame, self.start_time, self.size)

    def _blit_frame(self, surface, frame, pos):
        if frame is None:
            return True
        surface.blit(frame, pos)
        self._cache_store(self._cache_key(), frame)
        return True

    def update(self, surface, pos=None):
        if pos is None:
            pos = self.pos

        if self.finished:
            return False

        if not self.playing:
            return self._blit_frame(surface, self.last_frame, pos)

        if self.pending_seek:
            frame, val = self.player.get_frame()
            if val == 'eof':
                if self.loop:
                    self.player.seek(0, relative=False)
                    self.player.set_pause(False)
                    self.pending_seek = False
                    self.start_time = None
                    self.last_frame = None
                    self.pending_frame = None
                    return True
                else:
                    self.finished = True
                    self.pending_seek = False
                    return False

            if frame is not None:
                img, pts = frame
                self.pending_seek = False
                now = pygame.time.get_ticks() / 1000.0
                self.start_time = now - pts
                self.pending_frame = (img, pts)
            else:
                return self._blit_frame(surface, self.last_frame, pos)

        if self.pending_frame is not None:
            img, pts = self.pending_frame
            target_time = self.start_time + pts
            now = pygame.time.get_ticks() / 1000.0
            if now < target_time:
                return self._blit_frame(surface, self.last_frame, pos)
            else:
                self.last_frame = self._frame_to_surface(img)
                surface.blit(self.last_frame, pos)
                self._cache_store(self._cache_key(), self.last_frame)
                self.pending_frame = None
                return True

        frame, val = self.player.get_frame()
        if val == 'eof':
            if self.loop:
                self.player.seek(0, relative=False)
                self.player.set_pause(False)
                self.last_frame = None
                self.start_time = None
                self.pending_frame = None
                return True
            else:
                self.finished = True
                return False

        if frame is not None:
            img, pts = frame
            now = pygame.time.get_ticks() / 1000.0
            if self.start_time is None:
                self.start_time = now - pts
            target_time = self.start_time + pts
            if now < target_time:
                self.pending_frame = (img, pts)
                self._blit_frame(surface, self.last_frame, pos)
            else:
                self.last_frame = self._frame_to_surface(img)
                surface.blit(self.last_frame, pos)
                self._cache_store(self._cache_key(), self.last_frame)
        else:
            self._blit_frame(surface, self.last_frame, pos)

        return True

    def pause(self):
        if self.playing:
            self.playing = False
            self.player.set_pause(True)

    def resume(self):
        if not self.playing:
            self.playing = True
            self.player.set_pause(False)

    def toggle_pause(self):
        if self.playing:
            self.pause()
        else:
            self.resume()

    def seek(self, seconds):
        self.player.seek(seconds, relative=False)
        self.last_frame = None
        self.start_time = None
        self.pending_frame = None
        self.pending_seek = True
        if self.playing:
            self.player.set_pause(False)

    def get_position(self):
        pts = self.player.get_pts()
        return pts if pts is not None else 0.0

    def set_volume(self, volume):
        volume = max(0.0, min(1.0, volume))
        self.player.set_volume(volume)

    def stop(self):
        self.player.close_player()
        self.finished = True
        self.playing = False
        self.last_frame = None
        self.pending_frame = None

    def close(self):
        self.stop()

    def display(self, screen: pygame.Surface):
        self.update(screen, self.pos)

    def _mouse_clicked(self, *args):
        if self.program is not None:
            self.program(args[0])

    def _mouse_wheeled(self, *args):
        pass

    def _destroy(self):
        global GUI_ids
        self.stop()
        GUI_ids.__delitem__(self.id)
        if self.onDestroy is not None:
            self.onDestroy()
