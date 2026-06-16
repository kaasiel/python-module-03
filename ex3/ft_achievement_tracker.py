#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_achievement_tracker.py                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/02 11:15:19 by belaindr            #+#    #+#            #
#   Updated: 2026/06/12 14:59:58 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random


def gen_player_achievements(achievement: list[str]) -> set[str]:
    num = random.randint(5, len(achievement))
    chosen_ach = random.sample(achievement, num)
    return set(chosen_ach)


def main() -> None:
    achievements = ['Crafting Genius', 'Strategist', 'World Savior',
                    'Speed Runner', 'Survivor',
                    'Master Explorer', 'Treasure Hunter',
                    'Unstoppable', 'First Steps',
                    'Collector Supreme', 'Untouchable',
                    'Sharp Mind', 'Boss Slayer']

    players_data = [gen_player_achievements(achievements),
                    gen_player_achievements(achievements),
                    gen_player_achievements(achievements),
                    gen_player_achievements(achievements)
                    ]

    common_ach = set.intersection(*players_data)
    all_distinct = set.union(*players_data)
    print("=== Achievement Tracker System ===")
    print(f"\nPlayer Alice: {players_data[0]}")
    print(f"Player Bob: {players_data[1]}")
    print(f"Player Charlie: {players_data[2]}")
    print(f"Player Dylan: {players_data[3]}")
    print(f"\nAll distinct achievements: {all_distinct}")
    print(f"\nCommon achievements: {common_ach}")

    alice_unique = set(players_data[0]).difference(
        players_data[1],
        players_data[2],
        players_data[3])

    print(f"\nOnly Alice has: {alice_unique}")

    bob_unique = set(players_data[1]).difference(
        players_data[0],
        players_data[2],
        players_data[3])

    print(f"\nOnly Bob has: {bob_unique}")

    dylan_unique = set(players_data[2]).difference(
        players_data[0],
        players_data[1],
        players_data[2])

    print(f"\nOnly Dylan has: {dylan_unique}")

    charlie_unique = set(players_data[3]).difference(
        players_data[0],
        players_data[1],
        players_data[2])

    print(f"\nOnly Charlie has: {charlie_unique}")

    print("\nAlice is missing:"
          f"{set(achievements).difference(players_data[0])}")
    print("\nBob is missing:"
          f"{set(achievements).difference(players_data[1])}")
    print("\nCharlie is missing:"
          f"{set(achievements).difference(players_data[2])}")
    print("\nDylan is missing:"
          f"{set(achievements).difference(players_data[3])}")


if __name__ == "__main__":
    main()
