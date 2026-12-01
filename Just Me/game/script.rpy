# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("Eileen")
define you = Character("You")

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

    e "you awake?"

    menu:
        "who are you?":
            e "you forgot everything?"
            jump setup
        "where am i?":
            e "id like to know that too"
            jump setup

label setup:

    e "what do you remember lastly?"
    menu:
        "i was just going on my normal life...":
            you "i was just going on my normal life... and i remember them too.."
        "who are you?":
            you "who are you? i dont remember getting here. i dont remember seeing you."
    e "arent you the philosphy major?"
    you "even if i told you before this supposed waking up in this area part happened, how did you even know me in the first place?"
    e "ive read your papers. i loved your computer theory in particular"
    you "do i know you?"
    e "no"
    you "where are we?"
    e "i dont know"
    menu:
        "what was i doing":
            you "what was i doing before i woke up?"
            e "you had fainted."
        "what happened before":
            e "you were just.. existing"
            you "existing?.."

    # Back to 4 spaces (same level as 'menu:')
    you "do you even know who are you?"
    e "i dont know. i dont know what happened. i only remember you lying on the floor, and our conversation till now."
    e "but professor, i remember all your papers. it was as if i already knew its content. i dont remember picking it up or seeing it somewhere."
    e "it was as if"
    e "the knowledge was already in me"


    return
