# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define e = Character("???")
define you = Character("You")
define it = Character(">")
define abcd = Character("Abcd", kind=nvl)
define narrator = nvl_narrator
# The game starts here.

label start:

    scene bg room

    show eileen happy

    #jump test_nvl

    e "hi!"
    #you "I didnt type my own name... why [player_name]..?"
    you "hello!"
    you "who are you?"
    e "Im Jean, how about you?"
    $ e = "Jean"
    menu:
        "are you sure?":
            $renpy.notify("> SystemMessage")
            $renpy.pause(1.5)
            $renpy.notify("> Go by the name they say")
        "hi Jean!":
            pass
    #$ player_name = renpy.input("What is your name?", length=20)
    call get_scared_name
    you "I didnt choose my own name... why [player_name]..?"
    you "..."
    



    return



label get_scared_name:
    $ typed_name = ""
    $ keystroke = 0

    call screen name_thing
    call screen fake_name

    $ player_name = _return
    return



##### again, i tested stuff
label test_nvl:
    nvl show dissolve
    narrator "hiiiii"
    abcd "ABCDDDDD"
    abcd "QWRRYEWTUIERLT"
    menu (nvl=True):
        "whatchu wana do"

        "idk":
            abcd "okk"
        "close":
            abcd "got it"
            nvl clear
            nvl hide

#the confirm screen is for use in later code btw!
label screen_for_confirm:
    call screen confirm("are you sure you want to continue?", Return(True), Return(False))
    if _return:
        "proceding"
    else:
        #"NOOOO"
        pass



#call get_scared_name


