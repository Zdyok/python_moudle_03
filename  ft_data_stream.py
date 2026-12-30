import random
import typing

def consume_event(events: list[tuple[str, str]]) -> typing.Generator:
    while events:
        event = random.choice(events)
        print(f"Got event from list {event}")
        events.remove(event)
        yield event

def gen_event() -> typing.Generator:
    players = ["Alice", "Bob", "Charlie"]
    actions = ["running", "jumping", "attacking"]
    while True:
        player = random.choice(players)
        action = random.choice(actions)

        event = (player, action)
        yield event
if __name__ == "__main__":
    gen = gen_event()
    event_generator = gen_event()
    lst_events = []
    for i in range(1000):
        event = next(gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    for _ in range(10):
        event = next(event_generator)
        lst_events.append(event)
    print(f"Built list of 10 events: {lst_events}")

    for event in consume_event(lst_events):
        print(f"Remains in list: {event}")
