#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_achievement_tracker.py                            :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/02 11:15:19 by belaindr            #+#    #+#            #
#   Updated: 2026/06/05 15:34:42 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random


def gen_player_achievements(achievement: list) -> set:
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

    players_data = {
        'A': gen_player_achievements(achievements),
        'B': gen_player_achievements(achievements),
        'C': gen_player_achievements(achievements),
        'D': gen_player_achievements(achievements)
    }

    common_ach = set.intersection(*players_data.values())
    all_distinct = set.union(*players_data.values())
    print("=== Achievement Tracker System ===")
    print(f"\nPlayer Alice: {players_data['A']}")
    print(f"Player Bob: {players_data['B']}")
    print(f"Player Charlie: {players_data['C']}")
    print(f"Player Dylan: {players_data['D']}")
    print(f"\nAll distinct achievements: {all_distinct}")
    print(f"\nCommon achievements: {common_ach}")

    alice_unique = set(players_data['A']).difference(
        players_data['B'],
        players_data['C'],
        players_data['D'])

    print(f"\nOnly Alice has: {alice_unique}")

    bob_unique = set(players_data['B']).difference(
        players_data['A'],
        players_data['C'],
        players_data['D'])

    print(f"\nOnly Bob has: {bob_unique}")

    dylan_unique = set(players_data['D']).difference(
        players_data['A'],
        players_data['B'],
        players_data['C'])

    print(f"\nOnly Dylan has: {dylan_unique}")

    charlie_unique = set(players_data['C']).difference(
        players_data['A'],
        players_data['B'],
        players_data['D'])

    print(f"\nOnly Charlie has: {charlie_unique}")

    print("\nAlice is missing:"
          f"{set(achievements).difference(players_data['A'])}")
    print("\nBob is missing:"
          f"{set(achievements).difference(players_data['B'])}")
    print("\nCharlie is missing:"
          f"{set(achievements).difference(players_data['C'])}")
    print("\nDylan is missing:"
          f"{set(achievements).difference(players_data['D'])}")


if __name__ == "__main__":
    main()
