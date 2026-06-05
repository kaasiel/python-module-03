#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_data_alchemist.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/05 23:48:33 by belaindr            #+#    #+#            #
#   Updated: 2026/06/06 00:51:00 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import random

if __name__ == "__main__":
    print("=== Game Data Alchemist ===")

    players = ['Alice', 'bob', 'Charlie', 'dylan', 'Emma',
               'Gregory', 'john', 'kevin', 'Liam']

    print(f"Initial list of players: {players}")
    new_list = [name.capitalize() for name in players]
    print(f"New list with all names capitalized: {new_list}")

    capital_list = [name for name in new_list if name.capitalize() == name]
    print(f"New list of capitalized names only: {capital_list}")

    players_dict = {name: random.randint(0, 1000) for name in capital_list}
    print(f"Score dict: {players_dict}")

    average = round(sum(players_dict.values()) / len(players_dict), 2)
    print(f"Score average is {average}")

    high_scores = {name: i for name,
                   i in players_dict.items() if i > average}
    print(f"High scores: {high_scores}")
