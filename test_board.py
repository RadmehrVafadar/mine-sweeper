import os
import runpy
import unittest
from unittest.mock import patch

import pygame


class BoardTests(unittest.TestCase):
    @patch.dict(os.environ, SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
    def test_board_shares_images_and_font_but_keeps_cell_state_separate(self):
        self.addCleanup(pygame.quit)
        with (
            patch.object(pygame.image, "load", wraps=pygame.image.load) as load,
            patch.object(pygame.event, "get", return_value=[pygame.event.Event(pygame.QUIT)]),
        ):
            game = runpy.run_path("main.py")

        self.assertEqual(load.call_count, 5)
        first, second = game["mine_matrix"][0][:2]
        self.assertIs(first.font, second.font)
        self.assertIs(first.image_flag, game["toolButton"].image_flag)

        click = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=first.rect.center)
        first.handle_event(click, is_tool_bomb=False)
        self.assertIs(first.current_image, first.image_flag)
        self.assertIs(second.current_image, second.image_normal)
