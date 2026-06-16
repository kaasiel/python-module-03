#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_inventory_system.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/05 15:55:45 by belaindr            #+#    #+#            #
#   Updated: 2026/06/12 15:00:19 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys

inventory: dict[str, int] = {}


def main() -> None:
    argument = sys.argv[1:]

    for arg in argument:
        if ":" not in arg:
            print(f"Error - invalid parameter '{arg}'")
            continue
        parts = arg.split(":")
        if len(parts) != 2:
            print(f"Error - invalid parameter '{arg}'")
            continue
        item_name = parts[0]
        quantity_str = parts[1]

        if item_name in inventory.keys():
            print(f"Redundant item '{item_name}' - discarding")
            continue
        try:
            quantity = int(quantity_str)
            if quantity < 0:
                raise ValueError("Quantity must be greater than 0")
        except ValueError:
            print(f"Quantity error for '{item_name}':"
                  "invalid literal for int() with base 10: '{quantity_str}'")
            continue

        inventory.update({item_name: quantity})
    print(f"Got inventory: {inventory}")

    item_list = list(inventory.keys())
    print(f"Item list: {item_list}")

    total_qty = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total_qty}")
    for item in item_list:
        if total_qty > 0:
            percentage = (inventory[item] / total_qty) * 100
        else:
            percentage = 0.0
        print(f"Item {item} represents {round(percentage, 1)}%")

    if len(item_list) > 0:
        most_abundant = item_list[0]
        least_abundant = item_list[0]

        for item in item_list:
            if inventory[item] > inventory[most_abundant]:
                most_abundant = item

            if inventory[item] < inventory[least_abundant]:
                least_abundant = item

        print(f"Item most abundant: {most_abundant} with quantity "
              f"{inventory[most_abundant]}")
        print(f"Item least abundant: {least_abundant}"
              f" with quantity {inventory[least_abundant]}")
        inventory.update({'magic_item': 1})
        print(f"Updated inventory: {inventory}")
    else:
        print("Item most abundant: 0 with quantity 0")
        print("Item least abundant: 0 with quantity 0")
        inventory.update({'magic_item': 1})
        print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    main()
