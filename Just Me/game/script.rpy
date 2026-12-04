# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")
define you = Character("You")
define it = Character(">")
# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show eileen happy

    # These display lines of dialogue.

    e "hi!"
    call get_scared_name
    "[player_name]" "I didnt type my own name..."
    you "hello!"
    you "who are you?"
    e "nice question! I'm Jean!"
    menu:
        "your name is written as eileen. please confirm your name again!":
            $renpy.notify("> SystemMessage")
            $renpy.pause(1.5)
            $renpy.notify("> Go by the name they say")
        "hi Jean!":
            pass
    #$ player_name = renpy.input("What is your name?", length=20)
    return

label get_scared_name:
    $ typed_name = ""
    $ keystroke = 0
    call screen name_thing
    show screen fake_name(typed_name)
    $ renpy.pause(0.4, hard=True)
    python:
        while len(typed_name) > 0:
            typed_name = typed_name[:-1]
            renpy.show_screen("fake_name", current_text=typed_name)
            renpy.pause(0.1, hard=True)
    $ renpy.pause(0.3, hard=True)
    python:
        for char in "Ren":
            typed_name += char
            renpy.show_screen("fake_name", current_text=typed_name)
            renpy.pause(0.15, hard=True)
    $ renpy.pause(0.8, hard=True)
    hide screen fake_name
    $player_name = typed_name
    return












