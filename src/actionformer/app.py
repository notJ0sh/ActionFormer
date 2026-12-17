"""Core application loop for ActionFormer."""

import asyncio
import pygame


class ActionFormerApp:
    """Create and run a basic ActionFormer game window."""

    def __init__(self, game_name: str = "ActionFormer Game", width: int = 800, height: int = 450) -> None:
        """Set up the game window dimensions."""
        self.width = width
        self.height = height
        self.game_name = game_name

    async def run(self) -> None:
        """Open the window and run until the player closes it."""
        pygame.init()
        screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption(self.game_name)

        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            screen.fill((25, 25, 35))
            pygame.display.flip()

            # let browser process next frame
            await asyncio.sleep(0)

        pygame.quit()