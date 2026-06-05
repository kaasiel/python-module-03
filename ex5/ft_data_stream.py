#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_stream.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/05 22:42:39 by belaindr            #+#    #+#            #
#   Updated: 2026/06/05 23:45:35 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random
import typing

names = ['alice', 'bob', 'charlie', 'dylan']
actions = ["run", "eat", "sleep", "grab", "move", "climb", "swim", "release"]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        yield (random.choice(names), random.choice(actions))


def consume_event(
        events: list[tuple[str, str]]
        ) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        index = random.randint(0, len(events) - 1)
        event = events.pop(index)
        yield (event)


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    event_gen = gen_event()
    for i in range(1000):
        event = next(event_gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    for _ in range(10):
        events: list[tuple[str, str]] = [next(event_gen) for _ in range(10)]

    print(f"Built list of 10 events: {events}")

    for events_comsumed in consume_event(events):
        print(f"Got event from list: {events}")
        print(f"Remains in list: {events}")
