"""Publish and dispatch game-level events."""

from collections import deque
from collections.abc import Callable
from typing import TypeVar, cast


class Event:
    """Base class for events published through an :class:`EventBus`."""


EventType = TypeVar("EventType", bound=Event)
EventHandler = Callable[[Event], None]


class EventBus:
    """Queue events and deliver them to handlers subscribed to their type.

    Events are dispatched in publish order. Handlers for an event run in
    subscription order. Events published by a handler wait until the next call
    to :meth:`dispatch_pending`.
    """

    def __init__(self) -> None:
        """Create an event bus with no subscriptions or pending events."""
        self._handlers: dict[type[Event], list[EventHandler]] = {}
        self._pending_events: deque[Event] = deque()
        self._is_dispatching = False

    def AddEventHandler(
        self,
        event_type: type[EventType],
        handler: Callable[[EventType], None],
    ) -> None:
        """Add a handler to events of one exact type.

        Re-subscribing the same handler has no effect.
        """
        registered_handler = cast(EventHandler, handler)
        handlers = self._handlers.setdefault(event_type, [])

        if registered_handler not in handlers:
            handlers.append(registered_handler)

    def RemoveEventHandler(
        self,
        event_type: type[EventType],
        handler: Callable[[EventType], None],
    ) -> None:
        """Remove a handler if it is subscribed to this event type."""
        handlers = self._handlers.get(event_type)
        if handlers is None:
            return

        registered_handler = cast(EventHandler, handler)
        if registered_handler in handlers:
            handlers.remove(registered_handler)

        if not handlers:
            del self._handlers[event_type]

    def QueueEvent(self, event: Event) -> None:
        """Queue an event to be delivered during dispatch."""
        if not isinstance(event, Event):
            raise TypeError("Published events must inherit from Event.")

        self._pending_events.append(event)

    def DispatchPendingEvents(self) -> None:
        """Deliver the events that were queued when dispatch began.

        Events published by handlers are left queued for the next dispatch.
        If a handler raises an exception, the remaining events stay queued and
        the exception is re-raised.
        """
        if self._is_dispatching:
            raise RuntimeError("EventBus.dispatch_pending() cannot be called recursively.")

        events_to_dispatch = list(self._pending_events)
        self._pending_events.clear()
        self._is_dispatching = True

        try:
            for event_index, event in enumerate(events_to_dispatch):
                handlers = tuple(self._handlers.get(type(event), ()))
                for handler in handlers:
                    handler(event)
        except Exception:
            remaining_events = events_to_dispatch[event_index + 1 :]
            self._pending_events = deque(
                [*remaining_events, *self._pending_events]
            )
            raise
        finally:
            self._is_dispatching = False
