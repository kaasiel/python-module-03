#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_score_analytics.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/29 11:08:55 by belaindr            #+#    #+#            #
#   Updated: 2026/05/29 13:02:09 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys


def myError(value: str) -> int | None:
    try:
        return int(value)
    except ValueError:
        print(f"Invalid parameter: '{value}'")
        return None


def main() -> None:
    print("=== Player Score Analytics ===")
    tab_len: int = len(sys.argv)
    if tab_len < 2:
        print("No scores provided. Usage: "
              "python3 ft_score_analytics.py <score1> <score2> ...")
        return

    new_list: list[int] = []
    i = 1
    if tab_len > 1:
        while i < tab_len:
            res = myError(sys.argv[i])
            if (res):
                new_list.append(res)
            i += 1
    if len(new_list) != 0:
        print(f"Total players: {len(new_list)}")
        print(f"Total score: {sum(new_list)}")
        print(f"Average score: {(sum(new_list) / len(new_list)):.1f}")
        print(f"High score: {max(new_list)}")
        print(f"Low score: {min(new_list)}")
        print(f"Score range: {max(new_list) - min(new_list)}")

    else:
        print("No scores provided. Usage: "
              "python3 ft_score_analytics.py <score1> <score2> ...")


if __name__ == "__main__":
    main()
