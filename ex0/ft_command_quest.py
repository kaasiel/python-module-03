#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_command_quest.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/29 10:27:49 by belaindr            #+#    #+#            #
#   Updated: 2026/06/05 15:47:21 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import sys

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("=== Command Quest ===")
        print(f"Program name: {sys.argv[0]}")
        print(f"Program name: {sys.argv[0]}")
        print("No arguments provided!")
        print(f"Total arguments: {len(sys.argv)}")

    else:
        print("=== Command Quest ===")
        print(f"Program name: {sys.argv[0]}")
        i = 1
        print(f"Arguments received: {len(sys.argv) - 1}")
        while i < len(sys.argv):
            print(f"Argument {i}: {sys.argv[i]}")
            i += 1
        print(f"Total arguments: {len(sys.argv)}")
