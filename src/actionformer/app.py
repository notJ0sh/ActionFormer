"""Core application loop for ActionFormer."""

# Module inits
import asyncio
import pygame

# app inits
from .events import EventBus

class ActionFormerApp:
    """Create and run a basic ActionFormer game window."""

    def __init__(self, game_name: str = "ActionFormer Game", width: int = 800, height: int = 450) -> None:
        """Init the app"""
        # Set up the game window dimensions
        self.width = width
        self.height = height
        self.game_name = game_name

        # Set up the game loop stuff
        self.event_bus = EventBus()

    async def run(self) -> None:
        """Open the window and run until the player closes it."""
        pygame.init()
        screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption(self.game_name)

        running = True

        while running:
            # Check game end event
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            # SYSTEM UPDATES
            self.event_bus.DispatchPendingEvents()

            # SCREEN UPDATES
            screen.fill((25, 25, 35)) # clear previous frame with background colour
            pygame.display.flip()     # show frame that was drawn

            # let browser process next frame
            await asyncio.sleep(0)

        pygame.quit()