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
    #the confirm screen is for use in later code btw!
    call screen confirm("are you sure you want to continue?", Return(True), Return(False))
    if _return:
        "proceding"
    else:
        #"NOOOO"
        pass
    call get_scared_name
    you "I didnt type my own name... why [player_name]..?"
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
    call screen fake_name

    $ player_name = _return
    return












