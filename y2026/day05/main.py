import itertools

from utils import readFileName, test
import sys

sys.setrecursionlimit(9999)


def processInput(data):
    out = []

    for btn in data[0].split(" "):
        out.append(btn[1:-1])

    return out


def apply_button(display, button):
    if button == "bksp":
        if display <= 10:
            return 0
        return display // 10
    elif button == "oct":
        return int(f"{display:o}")
    elif button[0] == "*":
        return display * int(button[1:])
    elif button[0] == "/":
        return display // int(button[1:])
    elif "->" in button:
        A, B = button.split("->")
        return int(str(display).replace(A, B))
    else:
        if display == 0:
            return int(button)
        return int(str(display) + button)


def safe_apply_button(display, button):
    res = apply_button(display, button)
    if res > 9999:
        return display
    return res


def recurse_find_all(display, buttons, seen):
    if display in seen:
        return
    print('Brand new', display)
    seen.add(display)
    for button in buttons:
        follow = safe_apply_button(display, button)
        if follow in seen or follow == 0:
            continue
        else:
            recurse_find_all(follow, buttons, seen)


def main(raw, part, real):
    buttons = processInput(raw)
    seen = set()

    print(buttons)

    if part == 1:
        for i in range(4):
            for perm in itertools.product(buttons, repeat=i):
                display = 0
                for x in perm:
                    display = apply_button(display, x)

                seen.add(display)

        return sum(seen)
    elif part == 2:
        recurse_find_all(0, buttons, seen)
        # for i in range(5):
        #     for perm in itertools.product(buttons, repeat=i):
        #         display = 0
        #         for x in perm:
        #             display = safe_apply_button(display, x)

        #         seen.add(display)

        return sum(seen)


if __name__ == "__main__":
    test("p1 s1", 4268, main(readFileName("s.txt"), 1, False))
    test("p1 real", 22644, main(readFileName("r.txt"), 1, True))
    test("given case", 8192, safe_apply_button(4096, '*2'))
    test("given case", 8192, safe_apply_button(8192, '*2'))
    test("p2 s1", 35332647, main(readFileName("s.txt"), 2, False))
    test("p2 real", 10, main(readFileName("r.txt"), 2, True))
