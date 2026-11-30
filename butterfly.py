
import time

frames = [
r"""
          .==-.           .-==.
       .-'     `-._   _.-'     '-.
      (             \ /             )
       \             X             /
        '.          / \          .'
          '-.____.-'   '-.____.-'
               \         /
                \       /
                 \     /
                  \   /
                   \ /
                    |
""",
r"""
             .-.           .-.
          .-'   '-.     .-'   '-.
        .'         '. .'         '.
       /             X             \
      (             / \             )
       '.          /   \          .'
         '-.____.-'     '-.____.-'
                \         /
                 \       /
                  \     /
                   \   /
                    \ /
                     |
"""
]

for i in range(12):
    print("\033[2J\033[H", end="")
    print(frames[i % 2])
    print("          🦋 SUBBII 🦋")
    print("       ~~~ Made with Love ~~~")
    time.sleep(0.3)

print("\n          🦋 subbii 🦋")
