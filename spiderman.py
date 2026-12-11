"""Draw the Spider-Man silhouette from the reel screenshots with Python Turtle."""

from itertools import accumulate, pairwise
from math import dist
from time import perf_counter
import tkinter as tk
import turtle

DRAW_SECONDS = 10
START_PAUSE_MS = 450
OUTLINE_PAUSE_MS = 850
FRAME_MS = 16

# Centered contour coordinates traced from the finished screenshot.
# The points start at the top and follow the left edge down first.
OUTLINE = (
    (-1, -958), (-6, -955), (-4, -949), (-12, -935), (-12, -917), (-14, -915),
    (-14, -873), (-12, -871), (-12, -807), (-18, -797), (-18, -789), (-20, -787),
    (-22, -779), (-18, -773), (-18, -763), (-12, -755), (-12, -747), (-15, -744),
    (-21, -750), (-26, -747), (-26, -719), (-22, -711), (-22, -689), (-25, -688),
    (-27, -690), (-37, -690), (-52, -677), (-49, -672), (-45, -672), (-41, -668),
    (-39, -668), (-36, -671), (-38, -681), (-33, -684), (-29, -682), (-24, -675),
    (-26, -673), (-26, -651), (-28, -649), (-28, -609), (-32, -605), (-32, -569),
    (-47, -560), (-56, -549), (-56, -525), (-52, -519), (-52, -509), (-48, -505),
    (-48, -501), (-52, -495), (-52, -473), (-56, -467), (-56, -437), (-52, -433),
    (-52, -389), (-48, -383), (-48, -347), (-46, -345), (-46, -335), (-42, -331),
    (-42, -319), (-38, -311), (-38, -293), (-40, -289),
    # Wrist tapering into the hand where it grips the web.
    (-33, -281), (-30, -273), (-28, -265), (-29, -257), (-28, -241),
    (-25, -229), (-16, -223),
    (-14, -213), (-14, -121), (-18, -115), (-18, -89), (-14, -83), (-14, -69),
    (-12, -67), (-12, -45), (-14, -43), (-14, -9), (-12, -7), (-12, 11),
    (-18, 19), (-18, 27), (-14, 29), (-14, 37), (-12, 39), (-12, 95),
    (-14, 97), (-14, 103), (-16, 105), (-16, 111), (-14, 113), (-18, 119),
    (-16, 123), (-18, 131), (-14, 137), (-18, 141), (-18, 147), (-12, 149),
    (-12, 177), (-16, 181), (-16, 183), (-12, 187), (-12, 229), (-18, 237),
    (-18, 253), (-17, 254), (-16, 251), (-13, 248), (-12, 249), (-12, 279),
    (-14, 279), (-14, 275), (-17, 270), (-19, 270), (-22, 275), (-18, 281),
    (-18, 289), (-14, 295), (-14, 309), (-18, 313), (-18, 329), (-12, 329),
    (-12, 335), (-14, 337), (-14, 351), (-12, 353), (-12, 495), (-20, 505),
    (-22, 513), (-26, 519), (-26, 563), (-20, 575), (-20, 581), (-26, 591),
    (-26, 597), (-32, 601), (-34, 607), (-40, 615), (-40, 621), (-48, 629),
    (-51, 636), (-55, 638), (-61, 638), (-67, 634), (-71, 634), (-87, 642),
    (-91, 642), (-94, 645), (-96, 651), (-101, 656), (-109, 656), (-117, 660),
    (-122, 665), (-124, 673), (-133, 680), (-137, 682), (-155, 682), (-160, 685),
    (-162, 689), (-162, 699), (-166, 703), (-166, 723), (-162, 729), (-162, 735),
    (-165, 738), (-171, 740), (-172, 743), (-176, 745), (-176, 749), (-182, 755),
    (-184, 763), (-190, 769), (-190, 793), (-186, 797), (-186, 805), (-190, 809),
    (-190, 819), (-194, 827), (-197, 828), (-204, 837), (-204, 841), (-201, 842),
    (-193, 836), (-190, 839), (-190, 843), (-196, 851), (-196, 859), (-200, 865),
    (-197, 870), (-195, 870), (-193, 866), (-190, 867), (-190, 893), (-184, 899),
    (-182, 905), (-179, 908), (-176, 905), (-176, 899), (-173, 898), (-169, 900),
    (-165, 894), (-162, 895), (-162, 903), (-157, 910), (-151, 900), (-147, 904),
    (-146, 897), (-142, 891), (-142, 885), (-140, 881), (-137, 880), (-134, 883),
    (-134, 907), (-136, 909), (-133, 912), (-126, 903), (-126, 899), (-124, 897),
    (-124, 887), (-122, 887), (-122, 909), (-124, 911), (-124, 917), (-121, 920),
    (-118, 917), (-118, 909), (-112, 899), (-112, 895), (-101, 892), (-94, 877),
    (-94, 871), (-90, 863), (-89, 838), (-86, 843), (-88, 845), (-88, 859),
    (-86, 861), (-88, 863), (-86, 867), (-86, 897), (-80, 901), (-80, 935),
    (-73, 942), (-61, 948), (-57, 946), (-56, 929), (-60, 923), (-60, 917),
    (-64, 909), (-62, 907), (-66, 901), (-66, 897), (-52, 879), (-52, 759),
    (-50, 757), (-50, 743), (-48, 741), (-46, 733), (-41, 728), (-35, 726),
    (-27, 716), (-21, 714), (-7, 700), (-3, 700), (1, 696), (9, 694),
    (20, 703), (20, 709), (22, 711), (22, 763), (24, 765), (26, 777),
    (22, 785), (22, 827), (20, 829), (20, 849), (29, 858), (41, 858),
    (52, 847), (52, 845), (78, 821), (78, 817), (86, 811), (92, 797),
    (98, 791), (104, 777), (110, 773), (116, 761), (116, 735), (131, 734),
    (140, 741), (140, 749), (136, 757), (132, 761), (132, 779), (130, 781),
    (130, 843), (132, 845), (132, 861), (136, 867), (136, 875), (140, 881),
    (140, 899), (130, 907), (130, 917), (136, 925), (136, 929), (140, 937),
    (140, 945), (144, 953), (147, 956), (153, 956), (155, 958), (160, 955),
    (160, 941), (158, 939), (158, 933), (160, 931), (160, 873), (164, 867),
    (165, 860), (170, 861), (180, 879), (180, 883), (177, 886), (171, 888),
    (166, 895), (176, 915), (180, 919), (180, 929), (184, 935), (184, 941),
    (189, 946), (195, 946), (202, 935), (202, 907), (198, 901), (198, 877),
    (194, 871), (194, 863), (190, 859), (188, 833), (184, 827), (184, 797),
    (178, 791), (178, 781), (176, 779), (176, 765), (178, 763), (176, 755),
    (180, 747), (180, 711), (173, 708), (169, 700), (155, 696), (151, 692),
    (145, 690), (141, 684), (133, 682), (132, 679), (123, 672), (105, 664),
    (97, 656), (91, 656), (83, 648), (79, 648), (73, 642), (63, 642),
    (51, 636), (39, 624), (37, 624), (34, 621), (30, 605), (20, 595),
    (20, 589), (6, 571), (6, 563), (4, 561), (4, 557), (-4, 541),
    (-4, 485), (-2, 483), (-2, 477), (2, 471), (2, 459), (6, 453),
    (3, 450), (0, 453), (-2, 459), (-4, 459), (-4, 413), (-2, 411),
    (-4, 409), (-4, 391), (-1, 390), (2, 393), (3, 408), (4, 397),
    (6, 395), (6, 385), (0, 371), (-4, 367), (-4, 355), (-2, 353),
    (-2, 333), (-4, 331), (-4, 277), (-10, 269), (-10, 263), (-8, 261),
    (-10, 259), (-10, 255), (-4, 247), (-2, 225), (2, 219), (2, 189),
    (-1, 188), (-4, 183), (-4, 151), (-8, 145), (-8, 139), (-4, 133),
    (-4, 109), (-6, 107), (-6, 95), (-10, 91), (-10, 49), (-4, 37),
    (-4, 3), (-8, -3), (-8, -49), (-10, -51), (-8, -53), (-8, -59),
    (-10, -61), (-8, -63), (-8, -189), (-2, -193), (-2, -201), (-8, -213),
    # A short notch separates the thumb from the curled fingers.
    (-7, -221), (-5, -231), (0, -237), (2, -245), (-1, -251),
    (-10, -254), (-11, -257), (-1, -256), (5, -263), (7, -273),
    (4, -281), (-3, -284), (-10, -285), (-13, -290), (-16, -299),
    (-14, -301), (-14, -309), (-16, -311), (-16, -319), (-18, -321), (-18, -361),
    (-22, -367), (-22, -375), (-18, -381), (-18, -397), (-14, -403), (-14, -419),
    (-12, -423), (-9, -426), (13, -426), (16, -423), (18, -417), (23, -412),
    (25, -412), (35, -400), (39, -398), (47, -398), (57, -386), (63, -384),
    (75, -372), (83, -370), (84, -367), (90, -363), (90, -359), (84, -351),
    (84, -345), (76, -331), (74, -321), (70, -315), (70, -307), (68, -303),
    (61, -298), (55, -298), (49, -292), (44, -291), (44, -277), (56, -255),
    (58, -241), (62, -237), (62, -233), (69, -230), (74, -235), (74, -261),
    (76, -265), (82, -271), (82, -275), (86, -277), (88, -283), (98, -293),
    (100, -299), (106, -305), (108, -311), (114, -315), (116, -319), (116, -325),
    (128, -337), (132, -345), (132, -351), (136, -355), (136, -359), (132, -363),
    (132, -367), (130, -369), (130, -379), (118, -403), (122, -411), (122, -423),
    (128, -429), (128, -433), (130, -435), (130, -451), (136, -455), (136, -465),
    (142, -471), (142, -503), (133, -512), (89, -512), (83, -508), (77, -508),
    (73, -506), (67, -498), (61, -498), (51, -492), (47, -492), (43, -496),
    (35, -500), (32, -509), (26, -513), (26, -519), (20, -527), (20, -535),
    (12, -551), (6, -555), (6, -563), (0, -571), (-2, -579), (-4, -581),
    (-4, -595), (-2, -597), (-2, -669), (14, -685), (16, -689), (16, -701),
    (-4, -741), (-4, -781), (2, -795), (2, -825), (-2, -831), (-2, -841),
    (-4, -843), (-4, -905), (-2, -907), (-2, -931), (2, -939), (2, -955),
    (-1, -958),
)


def interpolate(start, end, fraction):
    x, y = start
    end_x, end_y = end
    return x + fraction * (end_x - x), y + fraction * (end_y - y)


def smooth_outline(points):
    """Round the corners while preserving the thin web and the starting tip."""
    rounded = [points[0]]
    for previous, corner, following in zip(points, points[1:], points[2:]):
        # Coordinates are at twice the reference scale. Round each corner over
        # at most 1.5 reference pixels, and use less on short segments.
        incoming = interpolate(corner, previous, min(1 / 3, 3 / dist(corner, previous)))
        outgoing = interpolate(corner, following, min(1 / 3, 3 / dist(corner, following)))

        for fraction in (0, 1 / 3, 2 / 3, 1):
            start = interpolate(incoming, corner, fraction)
            end = interpolate(corner, outgoing, fraction)
            rounded.append(interpolate(start, end, fraction))

    rounded.append(points[-1])
    return rounded


def pen_progress(elapsed_fraction):
    """Ease in and out while keeping a steady speed through most of the trace."""
    ramp = 0.04
    ramp_distance = 2 * ramp * (1 - ramp)
    if elapsed_fraction < ramp:
        return elapsed_fraction ** 2 / ramp_distance
    if elapsed_fraction > 1 - ramp:
        return 1 - (1 - elapsed_fraction) ** 2 / ramp_distance
    return (elapsed_fraction - ramp / 2) / (1 - ramp)


def draw(screen, points):
    pen = turtle.RawTurtle(screen, visible=False)
    pen.speed(0)
    pen.pensize(1)
    pen.color("black")
    pen.penup()
    pen.goto(points[0])

    distances = tuple(accumulate(
        (dist(start, end) for start, end in pairwise(points)), initial=0.0
    ))
    next_vertex = 1

    def finish():
        pen.end_fill()
        screen.update()

    def advance():
        nonlocal next_vertex
        elapsed_fraction = min((perf_counter() - started_at) / DRAW_SECONDS, 1.0)
        target = pen_progress(elapsed_fraction) * distances[-1]

        while next_vertex < len(points) and distances[next_vertex] <= target:
            pen.goto(points[next_vertex])
            next_vertex += 1

        if next_vertex < len(points):
            previous = next_vertex - 1
            segment = distances[next_vertex] - distances[previous]
            fraction = (target - distances[previous]) / segment
            pen.goto(interpolate(points[previous], points[next_vertex], fraction))
            screen.update()
            screen.ontimer(advance, FRAME_MS)
        else:
            screen.update()
            screen.ontimer(finish, OUTLINE_PAUSE_MS)

    def start():
        nonlocal started_at
        pen.pendown()
        pen.begin_fill()
        started_at = perf_counter()
        advance()

    started_at = 0.0
    screen.ontimer(start, START_PAUSE_MS)


def main():
    window = tk.Tk()
    window.title("Spider-Man Drawing")

    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    width = min(800, int(screen_width * 0.9))
    height = min(1000, int(screen_height * 0.85))
    canvas = tk.Canvas(window, width=width, height=height, highlightthickness=0)
    canvas.pack(fill="both", expand=True)
    screen = turtle.TurtleScreen(canvas)

    def center_canvas(event):
        left, top = -(event.width // 2), -(event.height // 2)
        canvas.configure(scrollregion=(left, top, left + event.width, top + event.height))

    canvas.bind("<Configure>", center_canvas)
    if window.tk.call("tk", "windowingsystem") == "win32":
        window.state("zoomed")
    else:
        window.geometry(f"{int(screen_width * 0.9)}x{int(screen_height * 0.9)}")

    screen.bgcolor("white")
    screen.tracer(0)

    art_width = max(x for x, _ in OUTLINE) - min(x for x, _ in OUTLINE)
    art_height = max(y for _, y in OUTLINE) - min(y for _, y in OUTLINE)
    scale = min(0.9 * width / art_width, 0.94 * height / art_height)
    points = [(x * scale, -y * scale) for x, y in smooth_outline(OUTLINE)]
    draw(screen, points)
    window.mainloop()


if __name__ == "__main__":
    main()
