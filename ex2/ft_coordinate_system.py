#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_coordinate_system.py                              :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/29 13:26:15 by belaindr            #+#    #+#            #
#   Updated: 2026/06/27 10:35:22 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        user_input = input("Enter new coordinates as floats"
                           " in format 'x,y,z':")
        coord = user_input.split(",")
        res: list[float] = [0.0, 0.0, 0.0]
        i = 0
        if coord[3:]:
            raise ValueError("Invalid syntax")
        try:
            while (i < 3):
                res[i] = float(coord[i])
                i += 1
        except ValueError as e:
            print(f"Error on parameter '{coord[i]}': {e}")
        except IndexError:
            print("Wrong numer of arg, please Enter new coordinates as floats"
                  " in format 'x,y,z':")
            continue
        x = res[0]
        y = res[1]
        z = res[2]
        return (x, y, z)


def distance_calculator(x1: float, y1: float, z1: float,
                        x2: float, y2: float, z2: float) -> float:
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2)


def main() -> None:
    print("=== Game Coordinate System ===")
    try:
        print("\nGet a first set of coordinates")
        x1, y1, z1 = get_player_pos()
        res = distance_calculator(x1, y1, z1, 0.0, 0.0, 0.0)
        print(f"Got a first tuple: {(x1, y1, z1)}")
        print(f"It includes: X={x1}, Y={y1}, Z={z1}")
        print(f"Distance to center: {round(res, 4)}")

        print("\nGet a second set of coordinates")
        x2, y2, z2 = get_player_pos()
        dist = distance_calculator(x1, y1, z1, x2, y2, z2)
        print(f"Distance between the 2 sets of coordinates: {round(dist, 4)}")

    except (KeyboardInterrupt, EOFError):
        print("\nOperation cancelled")


if __name__ == "__main__":
    main()
