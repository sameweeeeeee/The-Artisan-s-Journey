# ============================================================================
# options.rpy
# ============================================================================

## This file contains options that can be changed to customize your game.
##
## Lines beginning with two '#' marks are comments, and you shouldn't uncomment
## them. Lines beginning with a single '#' mark are commented-out code, and you
## may want to uncomment them when appropriate.


## Basics ######################################################################

## A human-readable name of the game. This is used to set the default window
## title, and shows up in the interface and error reports.
##
## The _() surrounding the string marks it as eligible for translation.

define config.name = _("The Artisan's Journey")


## Determines if the title given above is shown on the main menu screen. Set
## this to False to hide the title.

define gui.show_name = True


## The version of the game.

define config.version = "2.2.0"


## Text that is placed on the game's about screen. To insert a blank line
## between paragraphs, write \n\n.

define gui.about = _("""A mystery adventure set at the Nusantara Heritage Theatre.""")


## A short name for the game used for executables and directories in the built
## distribution. This must be ASCII-only, and must not contain spaces, colons,
## or semicolons.

define build.name = "artisans_journey"

## Change the version used by the build system.
define build.version = "1.0"

## Sounds and music ############################################################

## These three variables control which mixers are shown to the player by
## default. Setting one of these to False will hide the appropriate mixer.

define config.has_sound = True
define config.has_music = True
define config.has_voice = False


## To allow the user to play a test sound on the sound or voice channel,
## uncomment a line below and use it to set a sample sound to play.

# define config.sample_sound = "sample-sound.ogg"
# define config.sample_voice = "sample-voice.ogg"


## Uncomment the following line to set an audio file that will be played while
## the player is at the main menu. This file will continue playing into the
## game, until it is stopped or another file is played.



## Transitions #################################################################
##
## These variables set transitions that are used when certain events occur.
## Each variable should be set to a transition, or None to indicate that no
## transition should be used.

## Entering or exiting the game menu.

define config.enter_transition = dissolve
define config.exit_transition = dissolve


## A transition that is used after a game has been loaded.

define config.after_load_transition = None


## Used when entering the main menu after the game has ended.

define config.end_game_transition = None


## A variable to set the transition used when the game starts does not exist.
## Instead, use a with statement after showing the initial scene.


## Window management ###########################################################
##
## This controls when the dialogue window is displayed. If "show", it is always
## displayed. If "hide", it is only displayed when dialogue is present. If
## "auto", the window is hidden before scene statements and shown again once
## dialogue is displayed.
##
## After the game has started, this can be changed with the "window show",
## "window hide", and "window auto" statements.

define config.window = "auto"


## Transitions used to show and hide the dialogue window

define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)


## Preference defaults #########################################################

## Controls the default text speed. The default, 0, is infinite, while any other
## number is the number of characters per second to type out.

default preferences.text_cps = 0


## The default auto-forward delay. Larger numbers lead to longer waits, with 0
## to 30 being the valid range.

default preferences.afm_time = 15


## Save directory ##############################################################
##
## Controls the platform-specific place Ren'Py will place the save files for
## this game. The save files will be placed in:
##
## Windows: %APPDATA\RenPy\<config.save_directory>
##
## Macintosh: $HOME/Library/RenPy/<config.save_directory>
##
## Linux: $HOME/.renpy/<config.save_directory>
##
## This generally should not be changed, and if it is, should always be a
## literal string, not an expression.

define config.save_directory = "ArtisansJourney-1"


## Icon ########################################################################
##
## The icon displayed on the taskbar or dock.

define config.window_icon = "gui/window_icon.png"


## Build configuration #########################################################
##
## This section controls how Ren'Py turns your project into distribution files.

init python:

    # SDK Fonts.
    config.searchpath.append(config.renpy_base + "/sdk-fonts")
    build.classify_renpy("sdk-fonts/**", "all")
    build._sdk_fonts = True

    ## The following functions take file patterns. File patterns are case-
    ## insensitive, and matched against the path relative to the base directory,
    ## with and without a leading /. If multiple patterns match, the first is
    ## used.
    ##
    ## In a pattern:
    ##
    ## / is the directory separator.
    ##
    ## * matches all characters, except the directory separator.
    ##
    ## ** matches all characters, including the directory separator.
    ##
    ## For example, "*.txt" matches txt files in the base directory, "game/
    ## **.ogg" matches ogg files in the game directory or any of its
    ## subdirectories, and "**.psd" matches psd files anywhere in the project.

    ## Classify files as None to exclude them from the built distributions.

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)

    ## To archive files, classify them as 'archive'.

    # build.classify('game/**.png', 'archive')
    # build.classify('game/**.jpg', 'archive')

    ## Files matching documentation patterns are duplicated in a mac app build,
    ## so they appear in both the app and the zip file.

    build.documentation('*.html')
    build.documentation('*.txt')

## A Google Play license key is required to download expansion files and perform
## in-app purchases. It can be found on the "Services & APIs" page of the Google
## Play developer console.

# define build.google_play_key = "..."


# Enable the console.
define config.console = True


# ============================================================================
# gui.rpy
# ============================================================================

################################################################################
## Initialization
################################################################################

## The init offset statement causes the init code in this file to run before
## init code in any other file.
init offset = -2

## Calling gui.init resets the styles to sensible default values, and sets the
## width and height of the game.
init python:
    gui.init(1280, 720)

#disable scroll wheel from advancing or rolling back the game dialouge

init python:
    # Remove mouse wheel from rollback
    if "mousedown_4" in config.keymap["rollback"]:
        config.keymap["rollback"].remove("mousedown_4")

    # Remove mouse wheel from rollforward
    if "mousedown_5" in config.keymap["rollforward"]:
        config.keymap["rollforward"].remove("mousedown_5")

## Enable checks for invalid or unstable properties in screens or transforms
define config.check_conflicting_properties = True


################################################################################
## GUI Configuration Variables
################################################################################


## Colors ######################################################################
##
## The colors of text in the interface.

## An accent color used throughout the interface to label and highlight text.
define gui.accent_color = '#cc6600'

## The color used for a text button when it is neither selected nor hovered.
define gui.idle_color = '#555555'

## The small color is used for small text, which needs to be brighter/darker to
## achieve the same effect.
define gui.idle_small_color = '#aaaaaa'

## The color that is used for buttons and bars that are hovered.
define gui.hover_color = '#e0a366'

## The color used for a text button when it is selected but not focused. A
## button is selected if it is the current screen or preference value.
define gui.selected_color = '#ffffff'

## The color used for a text button when it cannot be selected.
define gui.insensitive_color = '#5555557f'

## Colors used for the portions of bars that are not filled in. These are not
## used directly, but are used when re-generating bar image files.
define gui.muted_color = '#512800'
define gui.hover_muted_color = '#7a3d00'

## The colors used for dialogue and menu choice text.
## Dialogue sits on a light parchment textbox, so in-game text is dark.
define gui.text_color = '#3a2b18'
## Interface text (menus) sits on dark backgrounds, so it stays light.
define gui.interface_text_color = '#ffffff'


## Fonts and Font Sizes ########################################################

## The font used for in-game text.
define gui.text_font = "fonts/PixelatedElegance.ttf"

## The font used for character names.
define gui.name_text_font = "fonts/PixelatedElegance.ttf"

## The font used for out-of-game text.
define gui.interface_text_font = "fonts/PixelatedElegance.ttf"

## The size of normal dialogue text.
define gui.text_size = 22

## The size of character names.
define gui.name_text_size = 21

## The size of text in the game's user interface.
define gui.interface_text_size = 24

## The size of labels in the game's user interface.
define gui.label_text_size = 28

## The size of text on the notify screen.
define gui.notify_text_size = 16

## The size of the game's title.
define gui.title_text_size = 50


## Main and Game Menus #########################################################

## The images used for the main and game menus.
define gui.main_menu_background = "gui/main_menu.png"
define gui.game_menu_background = "gui/game_menu.png"

## The color of the main menu.
define gui.main_menu_text_color = "#ffaa22"


## Dialogue ####################################################################
##
## These variables control how dialogue is displayed on the screen one line at a
## time.

## The height of the textbox containing dialogue.
define gui.textbox_height = 320

## The placement of the textbox vertically on the screen. 0.0 is the top, 0.5 is
## center, and 1.0 is the bottom.
define gui.textbox_yalign = 1.0


## The placement of the speaking character's name, relative to the textbox.
## These can be a whole number of pixels from the left or top, or 0.5 to center.
define gui.name_xpos = 157
define gui.name_ypos = 30

## The horizontal alignment of the character's name. This can be 0.0 for left-
## aligned, 0.5 for centered, and 1.0 for right-aligned.
define gui.name_xalign = 0.5

## The width, height, and borders of the box containing the character's name, or
## None to automatically size it.
define gui.namebox_width = None
define gui.namebox_height = None

## The borders of the box containing the character's name, in left, top, right,
## bottom order.
define gui.namebox_borders = Borders(38, 8, 38, 6)

## If True, the background of the namebox will be tiled, if False, the
## background if the namebox will be scaled.
define gui.namebox_tile = False


## The placement of dialogue relative to the textbox. These can be a whole
## number of pixels relative to the left or top side of the textbox, or 0.5 to
## center.
define gui.dialogue_xpos = 63
define gui.dialogue_ypos = 70

## The maximum width of dialogue text, in pixels.
define gui.dialogue_width = 770

## The horizontal alignment of the dialogue text. This can be 0.0 for left-
## aligned, 0.5 for centered, and 1.0 for right-aligned.
define gui.dialogue_text_xalign = 0.0


## Buttons #####################################################################
##
## These variables, along with the image files in gui/button, control aspects of
## how buttons are displayed.

## The width and height of a button, in pixels. If None, Ren'Py computes a size.
define gui.button_width = None
define gui.button_height = 36

## The borders on each side of the button, in left, top, right, bottom order.
define gui.button_borders = Borders(4, 4, 4, 4)

## If True, the background image will be tiled. If False, the background image
## will be linearly scaled.
define gui.button_tile = False

## The font used by the button.
define gui.button_text_font = gui.interface_text_font

## The size of the text used by the button.
define gui.button_text_size = gui.interface_text_size

## The color of button text in various states.
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color

## The horizontal alignment of the button text. (0.0 is left, 0.5 is center, 1.0
## is right).
define gui.button_text_xalign = 0.0


## These variables override settings for different kinds of buttons. Please see
## the gui documentation for the kinds of buttons available, and what each is
## used for.
##
## These customizations are used by the default interface:

define gui.radio_button_borders = Borders(25, 4, 4, 4)

define gui.check_button_borders = Borders(25, 4, 4, 4)

define gui.confirm_button_text_xalign = 0.5

define gui.page_button_borders = Borders(10, 4, 10, 4)

define gui.quick_button_borders = Borders(10, 4, 10, 0)
define gui.quick_button_text_size = 14
define gui.quick_button_text_idle_color = gui.idle_small_color
define gui.quick_button_text_selected_color = gui.accent_color

## You can also add your own customizations, by adding properly-named variables.
## For example, you can uncomment the following line to set the width of a
## navigation button.

# define gui.navigation_button_width = 250


## Choice Buttons ##############################################################
##
## Choice buttons are used in the in-game menus.

define gui.choice_button_width = 790
define gui.choice_button_height = None
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(100, 5, 100, 5)
define gui.choice_button_text_font = gui.text_font
define gui.choice_button_text_size = gui.text_size
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_idle_color = "#cccccc"
define gui.choice_button_text_hover_color = "#ffffff"


## File Slot Buttons ###########################################################
##
## A file slot button is a special kind of button. It contains a thumbnail
## image, and text describing the contents of the save slot. A save slot uses
## image files in gui/button, like the other kinds of buttons.

## The save slot button.
define gui.slot_button_width = 276
define gui.slot_button_height = 206
define gui.slot_button_borders = Borders(10, 10, 10, 10)
define gui.slot_button_text_size = 14
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.idle_small_color

## The width and height of thumbnails used by the save slots.
define config.thumbnail_width = 256
define config.thumbnail_height = 144

## The number of columns and rows in the grid of save slots.
define gui.file_slot_cols = 3
define gui.file_slot_rows = 2


## Positioning and Spacing #####################################################
##
## These variables control the positioning and spacing of various user interface
## elements.

## The position of the left side of the navigation buttons, relative to the left
## side of the screen.
define gui.navigation_xpos = 40

## The vertical position of the skip indicator.
define gui.skip_ypos = 10

## The vertical position of the notify screen.
define gui.notify_ypos = 45

## The spacing between menu choices.
define gui.choice_spacing = 22

## Buttons in the navigation section of the main and game menus.
define gui.navigation_spacing = 4

## Controls the amount of spacing between preferences.
define gui.pref_spacing = 10

## Controls the amount of spacing between preference buttons.
define gui.pref_button_spacing = 0

## The spacing between file page buttons.
define gui.page_spacing = 0

## The spacing between file slots.
define gui.slot_spacing = 10

## The position of the main menu text.
define gui.main_menu_text_xalign = 0.0


## Frames ######################################################################
##
## These variables control the look of frames that can contain user interface
## components when an overlay or window is not present.

## Generic frames that are introduced by player code.
define gui.frame_borders = Borders(4, 4, 4, 4)

## The frame that is used as part of the confirm screen.
define gui.confirm_frame_borders = Borders(40, 40, 40, 40)

## The frame that is used as part of the skip screen.
define gui.skip_frame_borders = Borders(16, 5, 50, 5)

## The frame that is used as part of the notify screen.
define gui.notify_frame_borders = Borders(16, 5, 40, 5)

## Should frame backgrounds be tiled?
define gui.frame_tile = False


## Bars, Scrollbars, and Sliders ###############################################
##
## These control the look and size of bars, scrollbars, and sliders.
##
## The default GUI only uses sliders and vertical scrollbars. All of the other
## bars are only used in creator-written code.

## The height of horizontal bars, scrollbars, and sliders. The width of vertical
## bars, scrollbars, and sliders.
define gui.bar_size = 36
define gui.scrollbar_size = 12
define gui.slider_size = 30

## True if bar images should be tiled. False if they should be linearly scaled.
define gui.bar_tile = False
define gui.scrollbar_tile = False
define gui.slider_tile = False

## Horizontal borders.
define gui.bar_borders = Borders(4, 4, 4, 4)
define gui.scrollbar_borders = Borders(4, 4, 4, 4)
define gui.slider_borders = Borders(4, 4, 4, 4)

## Vertical borders.
define gui.vbar_borders = Borders(4, 4, 4, 4)
define gui.vscrollbar_borders = Borders(4, 4, 4, 4)
define gui.vslider_borders = Borders(4, 4, 4, 4)

## What to do with unscrollable scrollbars in the gui. "hide" hides them, while
## None shows them.
define gui.unscrollable = "hide"


## History #####################################################################
##
## The history screen displays dialogue that the player has already dismissed.

## The number of blocks of dialogue history Ren'Py will keep.
define config.history_length = 250

## The height of a history screen entry, or None to make the height variable at
## the cost of performance.
define gui.history_height = 140

## The position, width, and alignment of the label giving the name of the
## speaking character.
define gui.history_name_xpos = 150
define gui.history_name_ypos = 0
define gui.history_name_width = 150
define gui.history_name_xalign = 1.0

## The position, width, and alignment of the dialogue text.
define gui.history_text_xpos = 170
define gui.history_text_ypos = 5
define gui.history_text_width = 740
define gui.history_text_xalign = 0.0


## NVL-Mode ####################################################################
##
## The NVL-mode screen displays the dialogue spoken by NVL-mode characters.

## The borders of the background of the NVL-mode background window.
define gui.nvl_borders = Borders(0, 10, 0, 20)

## The height of an NVL-mode entry. Set this to None to have the entries
## dynamically adjust height.
define gui.nvl_height = 115

## The spacing between NVL-mode entries when gui.nvl_height is None, and between
## NVL-mode entries and an NVL-mode menu.
define gui.nvl_spacing = 10

## The position, width, and alignment of the label giving the name of the
## speaking character.
define gui.nvl_name_xpos = 430
define gui.nvl_name_ypos = 0
define gui.nvl_name_width = 150
define gui.nvl_name_xalign = 1.0

## The position, width, and alignment of the dialogue text.
define gui.nvl_text_xpos = 450
define gui.nvl_text_ypos = 8
define gui.nvl_text_width = 590
define gui.nvl_text_xalign = 0.0

## The position, width, and alignment of nvl_thought text (the text said by the
## nvl_narrator character.)
define gui.nvl_thought_xpos = 240
define gui.nvl_thought_ypos = 0
define gui.nvl_thought_width = 780
define gui.nvl_thought_xalign = 0.0

## The position of nvl menu_buttons.
define gui.nvl_button_xpos = 450
define gui.nvl_button_xalign = 0.0

## Localization ################################################################

## This controls where a line break is permitted. The default is suitable
## for most languages. A list of available values can be found at https://
## www.renpy.org/doc/html/style_properties.html#style-property-language

define gui.language = "unicode"


################################################################################
## Mobile devices
################################################################################

init python:

    ## This increases the size of the quick buttons to make them easier to touch
    ## on tablets and phones.
    @gui.variant
    def touch():

        gui.quick_button_borders = Borders(40, 14, 40, 0)

    ## This changes the size and spacing of various GUI elements to ensure they
    ## are easily visible on phones.
    @gui.variant
    def small():

        ## Font sizes.
        gui.text_size = 22
        gui.name_text_size = 25
        gui.notify_text_size = 25
        gui.interface_text_size = 36
        gui.button_text_size = 34
        gui.label_text_size = 36

        ## Adjust the location of the textbox.
        gui.textbox_height = 320
        gui.name_xpos = 157
        gui.dialogue_xpos = 63
        gui.dialogue_width = 770

        ## Change the size and spacing of items in the game menu.
        gui.choice_button_width = 1240

        gui.navigation_spacing = 20
        gui.pref_button_spacing = 10

        gui.history_height = 190
        gui.history_text_width = 690

        ## File button layout.
        gui.file_slot_cols = 2
        gui.file_slot_rows = 2

        ## NVL-mode.
        gui.nvl_height = 170

        gui.nvl_name_width = 305
        gui.nvl_name_xpos = 325

        gui.nvl_text_width = 915
        gui.nvl_text_xpos = 345
        gui.nvl_text_ypos = 5

        gui.nvl_thought_width = 1240
        gui.nvl_thought_xpos = 20

        gui.nvl_button_width = 1240
        gui.nvl_button_xpos = 20

        ## Quick buttons.
        gui.quick_button_text_size = 20


# ============================================================================
# screens.rpy
# ============================================================================

################################################################################
## Initialization
################################################################################

init offset = -1


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say

init python:
    if getattr(persistent, "text_contrast", None) is None:
        persistent.text_contrast = 70

    def dialogue_text_color():
        t = persistent.text_contrast / 100.0
        lo = (120, 95, 60)
        hi = (20, 15, 10)
        r = int(lo[0] + (hi[0] - lo[0]) * t)
        g = int(lo[1] + (hi[1] - lo[1]) * t)
        b = int(lo[2] + (hi[2] - lo[2]) * t)
        return "#%02x%02x%02x" % (r, g, b)
        t = persistent.text_contrast / 100.0
        lo = (120, 95, 60)
        hi = (20, 15, 10)
        r = int(lo[0] + (hi[0] - lo[0]) * t)
        g = int(lo[1] + (hi[1] - lo[1]) * t)
        b = int(lo[2] + (hi[2] - lo[2]) * t)
        return "#%02x%02x%02x" % (r, g, b)


screen say(who, what):

    window:
        id "window"

        if who is not None:

            window:
                style "namebox"
                text who id "who"

        text what id "what" color dialogue_text_color()


    ## If there's a side image, display it above the text. Do not display on the
    ## phone variant - there's no room.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xsize 896
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    # Nameplate tab and dialogue box are one continuous piece of art (no seam
    # between a separately-positioned namebox and the box below it). Using a
    # Frame (not a plain Image) so the plain-parchment middle can be scaled
    # to gui.textbox_height cleanly, without distorting the tab/corner art --
    # the top border matches the tab's own height so it stays unstretched.
    background Frame("gui/textbox.png", Borders(34, 60, 34, 34), tile=False)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    yanchor 0.5
    ysize gui.namebox_height

    background None

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5
    bold True

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos
    line_spacing 10
    bold True
    outlines [(1, "#e8dfc055", 0, 0)]

    adjust_spacing False


## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## http://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## http://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    vbox:
        for i in items:
            textbutton i.caption action i.action


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 270
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.text_properties("choice_button")


## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Back") action Rollback()
            textbutton _("History") action ShowMenu('history')
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Save") action ShowMenu('save')
            textbutton _("Q.Save") action QuickSave()
            textbutton _("Q.Load") action QuickLoad()
            textbutton _("Prefs") action ShowMenu('preferences')


## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
init python:
    config.overlay_screens.append("quick_menu")
    config.overlay_screens.append("portrait_lock")

default quick_menu = True

style quick_button is default
style quick_button_text is button_text

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")


################################################################################
## Main and Game Menu Screens
################################################################################

## Navigation screen ###########################################################
##
## This screen is included in the main and game menus, and provides navigation
## to other menus, and to start the game.

default mm_chapter_idx = 0

define mm_chapters = [
    ("Chapter 1 — The Disappearance", "start", "audio/main_theme.mp3"),
    ("Chapter 2 — The Silent Sala", "ch2_part1", "audio/ch2_theme.mp3"),
]

init python:

    def mm_shift_chapter(delta):
        # Music is only ever started/switched from here -- a real click,
        # not an "on show" handler. An earlier version also auto-started
        # music from "on show", but that fired on every screen refresh and
        # raced against this function's own play() call, sometimes winning
        # and reverting the track back to chapter 1's.
        store.mm_chapter_idx = max(0, min(len(mm_chapters) - 1, store.mm_chapter_idx + delta))
        renpy.music.play(mm_chapters[store.mm_chapter_idx][2], fadeout=0.3, fadein=0.3)


screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("Play") action Start(mm_chapters[mm_chapter_idx][1])

        else:

            textbutton _("History") action ShowMenu("history")

            textbutton _("Save") action ShowMenu("save")

        textbutton _("Load") action ShowMenu("load")

        textbutton _("Preferences") action ShowMenu("preferences")

        if _in_replay:

            textbutton _("End Replay") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("Main Menu") action MainMenu()

        textbutton _("About") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## Help isn't necessary or relevant to mobile devices.
            textbutton _("Help") action ShowMenu("help")

        if renpy.variant("pc"):

            ## The quit button is banned on iOS and unnecessary on Android and Web.
            textbutton _("Quit") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")


## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## http://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu

    style_prefix "main_menu"

    add gui.main_menu_background

    ## This empty frame darkens the main menu.
    frame:
        pass

    ## The use statement includes another screen inside this one. The actual
    ## contents of the main menu are in the navigation screen.
    use navigation

    # Chapter carousel -- arrows page between chapters; the "Play" button in
    # the navigation list always starts whichever chapter is shown here.
    # Every widget below is given an explicit base `style` so it doesn't
    # pick up the screen's "main_menu_*" style_prefix -- main_menu_frame is
    # yfill True and main_menu_vbox is bottom-right anchored (that's the
    # game title's style), and inheriting them was pinning this whole row
    # to the bottom, on top of the title/version text.
    hbox:
        style "hbox"
        align (0.5, 0.08)
        spacing 60

        button:
            style "button"
            ysize 64 xsize 64
            background Solid("#000000aa")
            hover_background Solid("#000000dd")
            # Always wired to mm_shift_chapter, even at the first chapter --
            # mm_shift_chapter clamps the index safely on its own, and this
            # doubles as the only reliable way to start menu music on a
            # fresh load (a real click is required; "disabled" was a dead
            # end that left silence for anyone who clicked Play without
            # first touching an arrow).
            action Function(mm_shift_chapter, -1)
            text "<" size 50 yalign 0.5 xalign 0.5 color ("#f2e2b6" if mm_chapter_idx > 0 else "#5a4d3c")

        frame:
            style "frame"
            background Solid("#000000aa")
            xsize 480
            ysize 90
            padding (20, 10)
            vbox:
                style "vbox"
                spacing 6
                xfill True
                text mm_chapters[mm_chapter_idx][0] size 30 color "#f2e2b6" xalign 0.5 text_align 0.5
                text "[mm_chapter_idx + 1] / [len(mm_chapters)]" size 16 color "#bdeaff" xalign 0.5

        button:
            style "button"
            ysize 64 xsize 64
            background Solid("#000000aa")
            hover_background Solid("#000000dd")
            action Function(mm_shift_chapter, 1)
            text ">" size 50 yalign 0.5 xalign 0.5 color ("#f2e2b6" if mm_chapter_idx < len(mm_chapters) - 1 else "#5a4d3c")

    if gui.show_name:

        vbox:
            text "[config.name!t]":
                style "main_menu_title"

            text "[config.version!t]":
                style "main_menu_version"


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 280
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 1.0
    xoffset -20
    xsize 960
    yalign 1.0
    yoffset -20

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the background, title, and navigation.
##
## The scroll parameter can be None, or one of "viewport" or "vpgrid". When
## this screen is intended to be used with one or more children, which are
## transcluded (placed) inside it.

screen game_menu(title, scroll=None):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Reserve space for the navigation section.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial 1.0

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("Return"):
        style "return_button"

        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 30
    top_padding 120

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 280
    yfill True

style game_menu_content_frame:
    left_margin 40
    right_margin 20
    top_margin 10

style game_menu_viewport:
    xsize 920

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 10

style game_menu_label:
    xpos 50
    ysize 120

style game_menu_label_text:
    size gui.title_text_size
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -30


## About screen ################################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.

screen about():

    tag menu

    ## This use statement includes the game_menu screen inside this one. The
    ## vbox child is then included inside the viewport inside the game_menu
    ## screen.
    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("[config.version!t]\n")

            hbox:
                spacing 15
                text _("Updated Character Art") style "about_small"
                text _("Aidan Lim")

            hbox:
                spacing 15
                text _("Original Character Art") style "about_small"
                text _("Aidan Lim")

            null height 15

            hbox:
                spacing 15
                text _("Updated Background Art") style "about_small"
                text _("Aidan Lim")

            hbox:
                spacing 15
                text _("Original Background Art") style "about_small"
                text _("Aidan Lim")

            null height 15

            hbox:
                spacing 15
                text _("Music By") style "about_small"
                text _("Annabelle Gong")

            null height 15

            hbox:
                spacing 15
                text _("Update Written By") style "about_small"
                text _("Aidan Lim")

            hbox:
                spacing 15
                text _("Originally Written By ") style "about_small"
                text _("Hannah Ng")

            hbox: 
                spacing 15
                text _("Main Developer") style "about_small"
                text _("Erian Ee")

            

            text _("\nMade with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only]")
            null height 15
            text _("[renpy.license!t]") size 20


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size

style about_small:
    size 20
    minwidth 260
    textalign 1.0
    yalign 0.9


## Load and Save screens #######################################################
##
## These screens are responsible for letting the player save the game and load
## it again. Since they share nearly everything in common, both are implemented
## in terms of a third screen, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Save"))


screen load():

    tag menu

    use file_slots(_("Load"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))

    use game_menu(title):

        fixed:

            ## This ensures the input will get the enter event before any of the
            ## buttons do.
            order_reverse True

            ## The page name, which can be edited by clicking on a button.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## The grid of file slots.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages.
            hbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                spacing gui.page_spacing

                textbutton _("<") action FilePagePrevious()
                key "save_page_prev" action FilePagePrevious()

                if config.has_autosave:
                    textbutton _("{#auto_page}A") action FilePage("auto")

                if config.has_quicksave:
                    textbutton _("{#quick_page}Q") action FilePage("quick")

                ## range(1, 10) gives the numbers from 1 to 9.
                for page in range(1, 10):
                    textbutton "[page]" action FilePage(page)

                textbutton _(">") action FilePageNext()
                key "save_page_next" action FilePageNext()


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 50
    ypadding 3

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.text_properties("slot_button")


## Preferences screen ##########################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    if renpy.mobile:
        $ cols = 2
    else:
        $ cols = 4

    use game_menu(_("Preferences"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Display")
                        textbutton _("Window") action Preference("display", "window")
                        textbutton _("Fullscreen") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle")
                    textbutton _("After Choices") action Preference("after choices", "toggle")
                    textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

                ## Additional vboxes of type "radio_pref" or "check_pref" can be
                ## added here, to add additional creator-defined preferences.

#begin language_picker

                vbox:
                    style_prefix "radio"
                    label _("Language")

                    textbutton "English" text_font "DejaVuSans.ttf" action Language(None)
                    textbutton "Česky" text_font "DejaVuSans.ttf" action Language("czech")
                    textbutton "Dansk" text_font "DejaVuSans.ttf" action Language("danish")
                    textbutton "Français" text_font "DejaVuSans.ttf" action Language("french")
                    textbutton "Italiano" text_font "DejaVuSans.ttf" action Language("italian")
                    textbutton "Bahasa Melayu" text_font "DejaVuSans.ttf" action Language("malay")
                    textbutton "Русский" text_font "DejaVuSans.ttf" action Language("russian")

                vbox:
                    style_prefix "radio"
                    label _(" ")

                    textbutton "Español" text_font "DejaVuSans.ttf" action Language("spanish")
                    textbutton "Українська" text_font "DejaVuSans.ttf" action Language("ukrainian")
                    textbutton "日本語" text_font "SourceHanSansLite.ttf" action Language("japanese")
                    textbutton "한국어" text_font "SourceHanSansLite.ttf" action Language("korean")
                    textbutton "简体中文" text_font "SourceHanSansLite.ttf" action Language("schinese")
                    textbutton "繁體中文" text_font "SourceHanSansLite.ttf" action Language("tchinese")

#end language_picker

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Text Speed")

                    bar value Preference("text speed")

                    label _("Auto-Forward Time")

                    bar value Preference("auto-forward time")

                    label _("Dialogue Text Contrast")

                    bar value FieldValue(persistent, "text_contrast", range=100, step=5, style="slider")

                vbox:

                    if config.has_music:
                        label _("Music Volume")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Sound Volume")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Voice Volume")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Test") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Mute All"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 2

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 225

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")

style slider_slider:
    xsize 350

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 10

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 450


## History screen ##############################################################
##
## This is a screen that displays the dialogue history to the player. While
## there isn't anything special about this screen, it does have to access the
## dialogue history stored in _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Avoid predicting this screen, as it can be very large.
    predict False

    use game_menu(_("History"), scroll=("vpgrid" if gui.history_height else "viewport")):

        style_prefix "history"

        for h in _history_list:

            window:

                ## This lays things out properly if history_height is None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## Take the color of the who text from the Character, if
                        ## set.
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("The dialogue history is empty.")

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }

style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Help screen #################################################################
##
## A screen that gives information about key and mouse bindings. It uses other
## screens (keyboard_help, mouse_help, and gamepad_help) to display the actual
## help.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Help"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 15

            hbox:

                textbutton _("Keyboard") action SetScreenVariable("device", "keyboard")
                textbutton _("Mouse") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")

    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")

    hbox:
        label _("Escape")
        text _("Accesses the game menu.")

    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")

    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")

    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Page Down")
        text _("Rolls forward to later dialogue.")

    hbox:
        label "H"
        text _("Hides the user interface.")

    hbox:
        label "S"
        text _("Takes a screenshot.")

    hbox:
        label "V"
        text _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

    hbox:
        label "Shift+A"
        text _("Opens the accessibility menu.")


screen mouse_help():

    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")

    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")

    hbox:
        label _("Mouse Wheel Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")


screen gamepad_help():

    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")

    hbox:
        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

    hbox:
        label _("Start, Guide")
        text _("Accesses the game menu.")

    hbox:
        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 8

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 250
    right_padding 20

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################
##
## The confirm screen is called when Ren'Py wants to ask the player a yes or no
## question.
##
## http://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 30

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 100

                textbutton _("Yes") action yes_action
                textbutton _("No") action no_action

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.text_properties("confirm_button")


## Skip indicator screen #######################################################
##
## The skip_indicator screen is displayed to indicate that skipping is in
## progress.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 6

            text _("Skipping")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"


## Notify screen ###############################################################
##
## The notify screen is used to show the player a message. (For example, when
## the game is quicksaved or a screenshot has been taken.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## NVL screen ##################################################################
##
## This screen is used for NVL-mode dialogue and menus.
##
## http://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Displays dialogue in either a vpgrid or the vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Displays the menu, if given. The menu may be displayed incorrectly if
        ## config.narrator_menu is set to True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## This controls the maximum number of NVL-mode entries that can be displayed at
## once.
define config.nvl_list_length = 6

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")



################################################################################
## Mobile Variants
################################################################################

style pref_vbox:
    variant "medium"
    xsize 450

## Since a mouse may not be present, we replace the quick menu with a version
## that uses fewer and bigger buttons that are easier to touch.
screen quick_menu():
    variant "touch"

    zorder 100

    hbox:
        style_prefix "quick"

        xalign 0.5
        yalign 1.0

        textbutton _("Back") action Rollback()
        textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
        textbutton _("Auto") action Preference("auto-forward", "toggle")
        textbutton _("Menu") action ShowMenu()


style window:
    variant "small"
    ysize gui.textbox_height
    background Frame("gui/textbox.png", Borders(34, 60, 34, 34), tile=False)

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 340

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 870

style pref_vbox:
    variant "small"
    xsize 400

style slider_pref_vbox:
    variant "small"
    xsize None

style slider_pref_slider:
    variant "small"
    xsize 600

# Shrink the title.
style main_menu_vbox:
    variant "small"
    xsize 900


# ============================================================================
# characters.rpy
# ============================================================================

# Characters
# ----------
# Swap the `color` values for your final palette once you have art/UI direction.

define lim = Character("Mr. Lim", color="#7a5518")
define mei = Character("Mei", color="#1f5a75")
define sarah = Character("Sarah", color="#8a2f45")

# Spoken lines from the player character.
define you = Character("You", color="#4a3a20")

# The player's internal monologue. Rendered in italics with "(thinking)"
# appended to the name so it reads differently from spoken lines.
define think = Character("You (thinking)", color="#6a5a42", what_italic=True)

# Unattributed narration / stage directions.
define narrator = Character(None)


# ============================================================================
# artifacts.rpy
# ============================================================================

# Artifact data
# =============
# One entry per collectible. `icon` is an emoji placeholder shown in the
# inventory bar until you have real icon art -- swap it for an image
# filename (and adjust puzzle_engine.rpy's inventory_bar screen to use
# `im.Scale`/`add` instead of `text`) whenever it's ready.

init python:

    ARTIFACTS = {

        "smudge": {
            "name": "Puppet Smudge Rubbing",
            "desc": "A rubbing of the smudge found on Candra Kirana's puppet, marked with a compass point east.",
            "icon": "images/icon/art_smudge.png",
        },

        "thread": {
            "name": "Torn Batik Thread",
            "desc": "A loose thread pulled from the crumpled edge of the batik panel.",
            "icon": "images/icon/art_thread.png",
        },

        "turtle_note": {
            "name": "Turtle's Note",
            "desc": "A single word, \"below,\" in Sarah's handwriting.",
            "icon": "images/icon/art_turtle_note.png",
        },

        "hairclip": {
            "name": "The Actress's Hairclip",
            "desc": "A hairclip matching Sarah's rehearsal photos, found on the ledge by the Apsara headdress case.",
            "icon": "images/icon/art_hairclip.png",
        },

        "pamphlet": {
            "name": "Torn Pamphlet Note",
            "desc": "A torn pamphlet page, showing a photo of a Filipino parol.",
            "icon": "images/icon/art_pamphlet.png",
        },

        "keycard": {
            "name": "Storage Keycard",
            "desc": "A keycard labeled STORAGE LEVEL, found stuck to the weighted point of a dipping parol.",
            "icon": "images/icon/art_keycard.png",
        },

    }


# Insight Fragments
# =================
# Optional lore collectibles, one per Exploration Node in Parts 1-6.
# Never required to finish a Part -- but the count decides which ending
# flavour Part 8 grants once the case is solved correctly.

init python:

    INSIGHTS = {

        "mei_accreditation": {
            "name": "Mei's Aside",
            "desc": "\"Weird you ask — the handlers were rearranging cases all afternoon. Something about photos for an accreditation report.\"",
            "icon": "images/icon/ins_mei.png",
        },

        "wayang_workshop": {
            "name": "The Puppet-Maker's Workshop",
            "desc": "Wayang Kulit figures are cut from buffalo hide and can take weeks to carve and paint by hand.",
            "icon": "images/icon/ins_placard.png",
        },

        "batik_wax_process": {
            "name": "The Wax-Resist Process",
            "desc": "An unfinished panel still on its frame, a canting resting beside it — the wax protects the dye underneath it from the next dye bath.",
            "icon": "images/icon/ins_canting.png",
        },

        "puppeteer_rods": {
            "name": "Beneath the Waterline",
            "desc": "Puppeteers stand submerged behind the screen, controlling the figures through rods and strings hidden entirely by the murky water.",
            "icon": "images/icon/ins_rods.png",
        },

        "handler_signin": {
            "name": "The Sign-In Ledger",
            "desc": "An entry shows two exhibit handlers signed in \"for cataloguing\" earlier that evening.",
            "icon": "images/icon/ins_ledger.png",
        },

        "quick_release_test": {
            "name": "The Quick-Release Clasp",
            "desc": "Feeling how easily the real mechanism should release makes the torn strap read as an even clearer sign of panic, not routine wear.",
            "icon": "images/icon/ins_clasp.png",
        },

    }


# ============================================================================
# images_placeholder.rpy
# ============================================================================

# Placeholder backgrounds
# =======================
# Lets the whole game run and be play-tested before real art is
# imported. To swap a scene for real art, replace the right-hand side
# with a file path, e.g.:
#
#     image bg_backstage = "images/bg_backstage.png"
#
# and drop the matching file into game/images/.

init python:

    def placeholder_bg(label, color="#241c14"):
        return Composite(
            (1920, 1080),
            (0, 0), Solid(color),
            (0, 0), Text(
                label, size=54, color="#ffffff55",
                xminimum=1920, yminimum=1080,
                xalign=0.5, yalign=0.5, text_align=0.5,
            ),
        )

image bg_backstage = "images/bg/bg_backstage.png"
image bg_lobby = "images/bg/bg_lobby.png"
image bg_east_wing = "images/bg/bg_east_wing.png"
image bg_vietnamese_room = "images/bg/bg_vietnamese_room.png"
image bg_basement_apsara = "images/bg/bg_basement_apsara.png"
image bg_service_corridor = "images/bg/bg_service_corridor.png"
image bg_lobby_parol = "images/bg/bg_lobby_parol.png"
image bg_storage_door = "images/bg/bg_storage_door.png"
image bg_storage_interior = "images/bg/bg_storage_interior.png"
image bg_backstage_epilogue = "images/bg/bg_backstage_epilogue.png"
image bg_storage_empty = "images/bg/bg_storage_empty.png"
image bg_costume_compare = "images/obj/p8_trunk.png"

# Character sprites. Each has a default pose plus one warmer/wry variant
# used for a single specific beat (see Part 1 and Part 8).
image lim_stressed = "images/char/lim_stressed.png"
image lim_warm = "images/char/lim_warm.png"
image mei_worried = "images/char/mei_worried.png"
image mei_warm = "images/char/mei_warm.png"
image sarah_impatient = "images/char/sarah_impatient.png"
image sarah_wry = "images/char/sarah_wry.png"


# ============================================================================
# puzzle_engine.rpy
# ============================================================================

# Puzzle Engine
# =============
# Reusable "click the correct object among decoys" mechanic used by
# Parts 2-7, plus the inventory bar and a shared gold/parchment
# Continue button. Individual parts (part2.rpy, part3.rpy, ...) only
# need to supply a background + a list of Hotspots; all the click
# logic, decoy handling, and looping live here.

init python:

    class Hotspot(object):
        """One clickable region in a puzzle scene.

        x, y, w, h are fractions of the screen (0.0-1.0), so hotspots
        stay correctly placed no matter what resolution the game runs
        at. Swap `idle`/`hover` for real image filenames once art is
        imported -- until then a translucent placeholder box (plus an
        optional on-screen label) marks the clickable area so you can
        tune positions before the art exists.
        """

        def __init__(self, id, x, y, w, h, correct=False, text="", idle=None, hover=None, label=None, insight=None, exploration=False, reveal=None, valign=1.0):
            self.id = id
            self.x = x
            self.y = y
            self.w = w
            self.h = h
            self.correct = correct
            self.text = text          # flavor text shown on a decoy click (or as the reveal caption on a correct click)
            self.idle = idle          # optional idle-state image
            self.hover = hover        # optional hover-state image
            self.label = label if label is not None else id
            self.insight = insight    # optional Insight Fragment key granted on click (Exploration Nodes)
            self.exploration = exploration or (insight is not None)  # gets a distinct look from puzzle objects
            self.reveal = reveal      # optional close-up image shown on a correct click, before the story continues
            self.valign = valign      # 1.0 = sits on the box's bottom edge (standing objects), 0.0 = hangs from its top edge, 0.5 = centered (niches/panels)

    # Turn this off once hotspots are precisely aligned to real art --
    # it just overlays each hotspot's id so you can see/tune them.
    show_hotspot_labels = True


screen puzzle_screen(bg, hotspots, found=None):
    tag puzzle

    add bg

    for h in hotspots:
        button:
            xpos h.x ypos h.y xsize h.w ysize h.h
            background (None if h.idle else Solid("#66ccff26" if h.exploration else "#f2e2b61f"))
            hover_background (None if h.idle else Solid("#99ddff66" if h.exploration else "#ffe9a866"))
            action Return(h.id)

            if h.idle:
                add h.idle fit "contain" yalign h.valign
            elif show_hotspot_labels:
                text ("✦ " + h.label if h.exploration else h.label) size 16 color ("#bdeaff" if h.exploration else "#ffffff") outlines [(2, "#000000", 0, 0)] xalign 0.5 yalign 0.5

    # Once the correct object has been found, the player can keep poking
    # around at decoys/Exploration Nodes -- this button is how they choose
    # to actually move on, instead of the first correct click locking them
    # out of the rest of the scene.
    if found is not None:
        button:
            xalign 0.5
            yalign 0.94
            xsize 460
            ysize 54
            padding (30, 12)
            background Frame("images/ui/continue_idle.png", Borders(58, 12, 58, 12))
            hover_background Frame("images/ui/continue_hover.png", Borders(58, 12, 58, 12))
            action Return("__continue__")

            text "Continue" size 26 color "#4a3016" xalign 0.5 yalign 0.5


# A close-up "face to face" look at whatever the player just clicked -- the
# object's art enlarged front-and-center with its explanatory text below,
# dismissed with a click anywhere. Shown for both decoys and Exploration
# Nodes; correct-answer clicks with no flavor text skip straight past it.
screen hotspot_closeup(image, desc):
    modal True
    zorder 90

    button:
        xsize 1.0 ysize 1.0
        background Solid("#00000066")
        action Return(True)

        vbox:
            align (0.5, 0.42)
            spacing 22
            xsize 720

            add image fit "contain" xysize (720, 480) xalign 0.5

            frame:
                xalign 0.5
                xsize 720
                padding (62, 78, 62, 38)
                background Frame("images/ui/context_card.png", Borders(62, 26, 62, 40))

                text desc size 20 color "#4a3016" xalign 0.5 text_align 0.5

label puzzle_loop(bg, hotspots):
    # Loops on a scene until the player is ready to move on. Finding the
    # correct object doesn't end the scene by itself -- it unlocks a
    # Continue button, but decoys and Exploration Nodes stay clickable so
    # the player can keep poking around before committing.
    $ found = None

    while True:
        call screen puzzle_screen(bg, hotspots, found) with dissolve

        if _return == "__continue__":
            return

        $ clicked = next((h for h in hotspots if h.id == _return), None)
        # `clicked` is None on a stale click from a race between input and
        # the previous screen (seen on the web port under very rapid
        # clicking) -- just redraw the current scene instead of crashing.
        if clicked is not None:
            if clicked.insight:
                $ add_insight(clicked.insight)
            if clicked.correct:
                if found is None:
                    if clicked.reveal:
                        call screen hotspot_closeup(clicked.reveal, clicked.text) with dissolve
                    show expression clicked.idle as puzzle_found_obj at Transform(xpos=clicked.x, ypos=clicked.y, xsize=clicked.w, ysize=clicked.h, yalign=clicked.valign, fit="contain")
                    $ found = clicked
            elif clicked.idle and clicked.text:
                call screen hotspot_closeup(clicked.reveal or clicked.idle, clicked.text) with dissolve


# ---------------------------------------------------------------------------
# Continue button (gold/parchment style -- currently uses the template's
# gui/frame.png as a placeholder chrome; swap for real parchment art later).

screen continue_prompt(label_text="Continue", bg=None):
    zorder 60

    if bg is not None:
        add bg

    button:
        xalign 0.5
        yalign 0.94
        xsize 620
        ysize 72
        padding (30, 12)
        background Frame("images/ui/continue_idle.png", Borders(78, 16, 78, 16))
        hover_background Frame("images/ui/continue_hover.png", Borders(78, 16, 78, 16))
        action Return(True)

        text label_text size 32 color "#4a3016" xalign 0.5 yalign 0.5


label continue_button(label_text="Continue", bg=None):
    call screen continue_prompt(label_text, bg)
    return


# ---------------------------------------------------------------------------
# Part title card -- a brief centered chapter heading shown on black before
# each Part's scene fades in. Auto-advances after a short pause rather than
# waiting on a click, since a click here would land right before the first
# hotspot screen and risks being consumed as a stray input on the web port.

screen part_title_card(title):
    zorder 80

    add Solid("#000000")

    text title:
        xalign 0.5
        yalign 0.5
        xsize 1180
        text_align 0.5
        size 40
        color "#f2e2b6"
        outlines [(2, "#000000", 0, 0)]


screen ch2_chapter_card():
    zorder 80

    add "ch2_title_card" fit "cover" xysize (1280, 720)

    text "CHAPTER 2\nThe Silent Sala":
        xalign 0.10
        yalign 0.5
        xsize 480
        text_align 0.0
        size 42
        color "#f2e2b6"
        outlines [(2, "#000000", 0, 0)]


label show_part_title(title):
    scene black
    with dissolve
    show screen part_title_card(title)
    pause 1.6
    hide screen part_title_card
    with dissolve
    return


# ---------------------------------------------------------------------------
# Inventory / journal. A small tab in the top-right corner, out of the way
# of both the dialogue box (bottom) and the hotspots (mid-screen). Clicking
# it drops down the collected artifacts; clicking again collapses it.

default artifacts_collected = []
default insight_fragments = []
default inventory_open = False

init python:

    def add_artifact(key):
        if key not in artifacts_collected:
            artifacts_collected.append(key)
            renpy.show_screen("toast_notice", img="images/ui/toast_artifact.png")

    def add_insight(key):
        if key not in insight_fragments:
            insight_fragments.append(key)
            renpy.show_screen("toast_notice", img="images/ui/toast_insight.png")


transform toast_motion:
    alpha 0.0 yoffset -16
    linear 0.25 alpha 1.0 yoffset 0
    pause 1.6
    linear 0.4 alpha 0.0


screen toast_notice(img):
    zorder 200

    add img:
        xalign 0.5
        yalign 0.05
        at toast_motion


# ---------------------------------------------------------------------------
# On phones/tablets, block play in portrait orientation -- the layout is
# designed for landscape only. Checked every frame since rotation can happen
# mid-scene without a restart.

init python:

    def _portrait_lock_active():
        # Don't gate this on renpy.variant("mobile"/"touch") -- browsers on
        # phones don't always report those reliably, and this game's layout
        # only works in landscape regardless of device type, so just go by
        # the actual window/viewport shape.
        w, h = renpy.get_physical_size()
        return h > w


screen portrait_lock():
    zorder 10000

    if _portrait_lock_active():
        modal True

        add Solid("#000000")

        vbox:
            align (0.5, 0.5)
            spacing 20
            xsize 900

            text "Please rotate your device to landscape to play." size 34 color "#f2e2b6" xalign 0.5 text_align 0.5


screen inventory_bar():
    zorder 50

    # The tab -- always visible, top-right corner. Uses the plain continue-
    # button ribbon art rather than context_card.png -- that card's top
    # flourish doesn't scale down cleanly to a compact button and looked cut
    # off at this size.
    button:
        xalign 1.0
        yalign 0.0
        xoffset -16
        yoffset 16
        xsize 320
        ysize 50
        padding (18, 8)
        background Frame("images/ui/continue_idle.png", Borders(46, 10, 46, 10))
        hover_background Frame("images/ui/continue_hover.png", Borders(46, 10, 46, 10))
        action ToggleVariable("inventory_open")

        text "Journal — [len(artifacts_collected)]/6, [len(insight_fragments)]/6 [('▾' if inventory_open else '▸')]" size 18 color "#4a3016" xalign 0.5 yalign 0.5

    # The full journal panel -- only takes screen space while open.
    if inventory_open:
        $ jp_w = 940
        $ jp_h = int(jp_w * 979 / 1486)
        $ slot_xf = [0.1131, 0.2654, 0.4177, 0.5699, 0.7222, 0.8744]

        fixed:
            xalign 1.0
            yalign 0.0
            xoffset -16
            yoffset 66
            xysize (jp_w, jp_h)

            add "images/ui/journal_panel.png" xysize (jp_w, jp_h)

            for i, key in enumerate(ARTIFACTS):
                if key in artifacts_collected:
                    $ artifact = ARTIFACTS[key]
                    button:
                        xpos slot_xf[i] ypos 0.398 anchor (0.5, 0.5)
                        xysize (100, 100)
                        background None
                        hover_background Solid("#ffffff22")
                        action Show("artifact_detail", artifact=artifact)

                        add artifact["icon"] fit "contain" xysize (78, 78) align (0.5, 0.5)

            for i, key in enumerate(INSIGHTS):
                if key in insight_fragments:
                    $ insight = INSIGHTS[key]
                    button:
                        xpos slot_xf[i] ypos 0.771 anchor (0.5, 0.5)
                        xysize (100, 100)
                        background None
                        hover_background Solid("#ffffff22")
                        action Show("artifact_detail", artifact=insight)

                        add insight["icon"] fit "contain" xysize (72, 72) align (0.5, 0.5)


screen artifact_detail(artifact):
    modal True
    zorder 90

    button:
        xsize 1.0 ysize 1.0
        background None
        action Hide("artifact_detail")

        frame:
            align (0.5, 0.5)
            xsize 900
            padding (70, 105, 70, 46)
            background Frame("images/ui/context_card.png", Borders(78, 30, 78, 45))

            vbox:
                spacing 14
                xalign 0.5

                text artifact["name"] size 28 color "#4a3016" xalign 0.5 text_align 0.5
                text artifact["desc"] size 20 color "#5a4a34" xalign 0.5 text_align 0.5


screen chapter2_locked():
    modal True
    zorder 90

    button:
        xsize 1.0 ysize 1.0
        background None
        action Hide("chapter2_locked")

        frame:
            align (0.5, 0.5)
            xsize 700
            padding (70, 60, 70, 46)
            background Frame("images/ui/context_card.png", Borders(78, 30, 78, 45))

            vbox:
                spacing 14
                xalign 0.5

                add "images/ui/lock_icon.png" fit "contain" xysize (56, 56) xalign 0.5
                text "Chapter 2" size 28 color "#4a3016" xalign 0.5 text_align 0.5
                text "Still being crafted — check back soon." size 20 color "#5a4a34" xalign 0.5 text_align 0.5


# ============================================================================
# script.rpy
# ============================================================================

# The Artisan's Journey
# ======================
# Main entry point. Story content lives in part1.rpy .. part8.rpy;
# characters.rpy, puzzle_engine.rpy, artifacts.rpy, and
# images_placeholder.rpy hold the shared systems and data they use.

label start:
    jump part1


# ============================================================================
# part1.rpy
# ============================================================================

# Part 1 — The Disappearance
# ===========================
# Narrative intro. No puzzle.

label part1:
    play music "audio/main_theme.mp3"

    call show_part_title("PART 1 — THE DISAPPEARANCE")

    scene bg_backstage
    with fade

    narrator "Backstage, Nusantara Heritage Theatre. Racks of costumes, mirrors ringed with bulbs."

    show lim_stressed at left
    with dissolve

    narrator "MR. LIM paces with a clipboard clutched so tight his knuckles are white."

    lim "She's not answering. Sarah's not answering. We go on in fifty minutes and my Candra Kirana has vanished into thin air."

    show mei_worried at right
    with dissolve

    narrator "MEI clutches a dog-eared script."

    mei "I can cover the first few scenes — she barely speaks before the wedding scene. But the grand finale needs her voice, her face. I can't fake that."

    narrator "Mr. Lim turns to you."

    lim "You're the only one not already needed on stage or in costume. Find her. Or find out what happened to her. We don't have understudies for understudies — we have you."

    narrator "The company is staging \"The Panji Tales: The Vanishing Bride.\" Prince Panji searches for his beloved Princess Candra Kirana, kidnapped by the god Betara Kala on the eve of their wedding."

    think "It's fitting, and a little too on the nose, that Sarah — the actress playing her — has now vanished for real, right before the show."

    show screen inventory_bar

    menu:
        "How long has the exhibit been like this?":
            mei "Weird you ask — the handlers were rearranging cases all afternoon. Something about photos for an accreditation report."
            $ add_insight("mei_accreditation")

        "Is Sarah okay?":
            show mei_warm at right
            mei "(worried) I hope so. She's never missed a call time in her life."

        "Skip and begin the investigation immediately.":
            pass

    call screen continue_prompt("Begin Investigation", "bg_backstage")

    jump part2


# ============================================================================
# part2.rpy
# ============================================================================

# Part 2 — The Wayang Kulit
# ==========================
# Lobby exhibit. Six puppets face right (correct/decoy), one — the
# ornate center puppet — faces left. That's the clue.

label part2:

    call show_part_title("PART 2 — THE WAYANG KULIT")

    scene bg_lobby
    with fade

    narrator "Seven Wayang Kulit puppets stand in glass cases along the lobby wall. Six face right. One, more ornate than the rest, faces left."

    think "Wayang Kulit — Javanese shadow puppetry, performed all night behind a lit screen and recognised by UNESCO as part of humanity's intangible heritage. Its figures follow a strict grammar: heroes are cut and hung facing right, villains face left."

    narrator "(Click on anything in the scene to take a closer look — the puppets, the placard, all of it.)"

    $ part2_hotspots = [
        Hotspot("p1", 0.043, 0.28, 0.08, 0.40, valign=0.5, idle="images/obj/p2_semar.png", correct=False, text="Semar, the wise clown-servant — facing right, as he should."),
        Hotspot("p2", 0.176, 0.28, 0.08, 0.40, valign=0.5, idle="images/obj/p2_petruk.png", correct=False, text="Petruk, tall and long-nosed — correctly facing right."),
        Hotspot("p3", 0.315, 0.28, 0.08, 0.40, valign=0.5, idle="images/obj/p2_gareng.png", correct=False, text="Gareng, one arm bent at the elbow — correctly facing right."),
        Hotspot("candra", 0.455, 0.28, 0.09, 0.45, valign=0.5, idle="images/obj/p2_candra.png", correct=True, label="candra",
                reveal="images/obj/p2_reveal.png", text="You lift the center puppet from its stand — Candra Kirana, facing left, out of place among the others."),
        Hotspot("p4", 0.605, 0.28, 0.08, 0.40, valign=0.5, idle="images/obj/p2_panji.png", correct=False, text="Panji Asmarabangun, the refined prince — correctly facing right."),
        Hotspot("p5", 0.744, 0.28, 0.08, 0.40, valign=0.5, idle="images/obj/p2_dayang.png", correct=False, text="A lady-in-waiting (dayang) — correctly facing right."),
        Hotspot("p6", 0.879, 0.28, 0.08, 0.40, valign=0.5, idle="images/obj/p2_guard.png", correct=False, text="A palace guard, carved mid-stride — correctly facing right."),
        Hotspot("placard", 0.02, 0.85, 0.14, 0.08, correct=False, idle="images/icon/ins_placard.png", label="placard", insight="wayang_workshop",
                text="A curator's placard, describing the puppet-maker's workshop."),
    ]

    call puzzle_loop("bg_lobby", part2_hotspots)

    narrator "There's a smudge on its surface."

    call screen continue_prompt("Hold it to the light?", "bg_lobby")

    narrator "The smudge resolves into a mark, pointing due east."

    $ add_artifact("smudge")

    call screen continue_prompt("Continue", "bg_lobby")

    jump part3


# ============================================================================
# part3.rpy
# ============================================================================

# Part 3 — The Batik Panel
# =========================
# East Wing. Five flat, centered panels; one crumpled panel with its
# butterfly motif off-center.

label part3:

    call show_part_title("PART 3 — THE BATIK PANEL")

    scene bg_east_wing
    with fade

    narrator "Six batik panels hang in the East Wing. Five lie flat, motifs centered. One is crumpled at the edge."

    think "Batik — wax-resist dyeing from Java, listed by UNESCO in 2009. A batik artisan will deliberately place one small asymmetry in an otherwise mirrored motif, since perfection is thought to belong to the divine alone, not to human hands."

    $ part3_hotspots = [
        Hotspot("b1", 0.0781, 0.3556, 0.1352, 0.1305, valign=0.5, idle="images/obj/p3_parang.png", correct=False, text="The parang pattern — 'broken blade' — a symbol of continuity. Undisturbed."),
        Hotspot("b2", 0.2320, 0.3556, 0.1352, 0.1305, valign=0.5, idle="images/obj/p3_kawung.png", correct=False, text="The kawung pattern — palm fruit in a repeating lattice — a symbol of self-restraint. Undisturbed."),
        Hotspot("b3", 0.3867, 0.3542, 0.1352, 0.1319, valign=0.5, idle="images/obj/p3_truntum.png", correct=False, text="The truntum pattern — small starry blossoms, traditionally worn at weddings. Undisturbed."),
        Hotspot("crumpled", 0.5430, 0.3556, 0.1351, 0.1305, valign=0.5, idle="images/obj/p3_crumpled.png", correct=True, label="crumpled",
                reveal="images/obj/p3_reveal.png", text="One panel is crumpled at the edge, its butterfly motif shifted to the lower-left instead of the centre — this isn't the usual deliberate asymmetry, this is damage."),
        Hotspot("b4", 0.6977, 0.3556, 0.1375, 0.1305, valign=0.5, idle="images/obj/p3_ceplok.png", correct=False, text="The ceplok pattern — a repeating rosette lattice, a symbol of order. Undisturbed."),
        Hotspot("b5", 0.8539, 0.3556, 0.1375, 0.1305, valign=0.5, idle="images/obj/p3_mega.png", correct=False, text="The mega mendung pattern — stacked cloud bands from Cirebon. Undisturbed."),
        Hotspot("alcove", 0.02, 0.85, 0.14, 0.08, correct=False, idle="images/obj/p3_alcove.png", label="alcove", insight="batik_wax_process",
                text="An alcove nook — an unfinished panel still on its frame, a canting resting beside it."),
    ]

    call puzzle_loop("bg_east_wing", part3_hotspots)

    narrator "A loose thread trails from the crumpled edge, pointing diagonally down-left toward the next room."

    $ add_artifact("thread")

    call screen continue_prompt("Continue", "bg_east_wing")

    jump part4


# ============================================================================
# part4.rpy
# ============================================================================

# Part 4 — The Water Puppets
# ===========================
# Vietnamese exhibit room. Four sacred figures — Dragon, Unicorn,
# Turtle, Phoenix. The Turtle faces the player instead of north.

label part4:

    call show_part_title("PART 4 — THE WATER PUPPETS")

    scene bg_vietnamese_room
    with fade

    narrator "Four water-puppet figures stand in the room: Dragon, Unicorn, Turtle, Phoenix."

    think "Vietnamese Water Puppetry (Mua Roi Nuoc) — water puppetry performed waist-deep behind a bamboo screen, dating back to flooded rice-paddy villages. Dragon faces east for power, Unicorn west for peace, Phoenix south for grace. The Turtle always faces north for wisdom — except when it has a message to deliver."

    $ part4_hotspots = [
        Hotspot("dragon", 0.2758, 0.326, 0.1781, 0.5, idle="images/obj/p4_dragon.png", correct=False, text="The Dragon. Faces east, for power, as it should."),
        Hotspot("unicorn", 0.0375, 0.326, 0.1711, 0.5, idle="images/obj/p4_unicorn.png", correct=False, text="The Unicorn. Faces west, for peace, as it should."),
        Hotspot("turtle", 0.5383, 0.326, 0.1765, 0.5, idle="images/obj/p4_turtle.png", correct=True, label="turtle",
                reveal="images/obj/p4_reveal.png", text="The Turtle faces you, not north. Its mouth is open."),
        Hotspot("phoenix", 0.7773, 0.326, 0.1735, 0.5, idle="images/obj/p4_phoenix.png", correct=False, text="The Phoenix. Faces south, for grace, as it should."),
        Hotspot("rods", 0.02, 0.85, 0.14, 0.08, correct=False, idle="images/icon/ins_rods.png", label="rods", insight="puppeteer_rods",
                text="Leaning over the tank edge, you can just make out the rod mechanism below the waterline."),
    ]

    call puzzle_loop("bg_vietnamese_room", part4_hotspots)

    narrator "Inside, a folded note — in Sarah's handwriting, one word: \"below.\""

    think "In the legend of Hoan Kiem Lake, the Golden Turtle surfaces facing whoever most needs to hear it."

    $ add_artifact("turtle_note")

    call screen continue_prompt("Continue", "bg_vietnamese_room")

    jump part5


# ============================================================================
# part5.rpy
# ============================================================================

# Part 5 — The Apsara Headdress
# ==============================
# Basement, Cambodian Apsara exhibit. Three subordinate headdresses
# (single row of spheres, intact); the lead dancer's headdress (two
# rows, missing its center spike) is the tell. A hairclip on the ledge
# outside the case is a second, separate clickable.

label part5:

    call show_part_title("PART 5 — THE APSARA HEADDRESS")

    scene bg_basement_apsara
    with fade

    narrator "Four Apsara headdresses stand in glass cases in the basement gallery."

    think "Apsara — celestial dancers carved into the walls of Angkor, their dance preserved today by the Cambodian Royal Ballet. Every headdress down here carries three points, but only a lead dancer's crown carries two rows of spheres and a spike at the tallest, centre point. Subordinate dancers wear a single row only."

    $ part5_hotspots = [
        Hotspot("h1", 0.1945, 0.3728, 0.0867, 0.28, idle="images/obj/p5_sub_a.png", correct=False, text="A subordinate dancer's headdress, single row — her role calls for the lotus-hand mudra. Intact."),
        Hotspot("h2", 0.3664, 0.3728, 0.0875, 0.28, idle="images/obj/p5_sub_b.png", correct=False, text="A subordinate dancer's headdress, single row — her role calls for the flower-offering mudra. Intact."),
        Hotspot("lead", 0.5422, 0.3728, 0.0875, 0.28, idle="images/obj/p5_lead.png", correct=True, label="lead"),
        Hotspot("h3", 0.7180, 0.3728, 0.0867, 0.28, idle="images/obj/p5_sub_c.png", correct=False, text="A subordinate dancer's headdress, single row — her role calls for the leaf-hand mudra. Intact."),
        Hotspot("ledger", 0.03, 0.80, 0.08, 0.14, correct=False, idle="images/icon/ins_ledger.png", reveal="images/obj/p5_ledger.png", label="ledger", insight="handler_signin",
                text="A sign-in ledger sits at the basement entrance."),
    ]

    call puzzle_loop("bg_basement_apsara", part5_hotspots)

    narrator "Two rows, as it should be for the lead role — but the centre spike is gone."

    narrator "And that mark on the glass of the case… a handprint, smaller than an adult's."

    narrator "Something glints on the ledge just outside the case — half-hidden."

    $ part5_hairclip = [
        Hotspot("hairclip", 0.58, 0.76, 0.09, 0.10, idle="images/icon/art_hairclip.png", correct=True, label="hairclip",
                reveal="images/obj/p5_reveal.png", text="A hairclip. You turn it over — it matches Sarah's rehearsal photos."),
    ]

    call puzzle_loop("bg_basement_apsara", part5_hairclip)

    $ add_artifact("hairclip")

    call screen continue_prompt("Continue", "bg_basement_apsara")

    jump part6


# ============================================================================
# part6.rpy
# ============================================================================

# Part 6 — The Kinnaree Wings
# ============================
# Thai performance room, reached via the service corridor. One wing
# hangs crooked on the wall (soft decoy — no clue). The other lies on
# the floor, harness strap torn off — that's the correct object, and
# it hides a folded note.

label part6:

    call show_part_title("PART 6 — THE KINNAREE WINGS")

    scene bg_service_corridor
    with fade

    narrator "You reach the Thai performance room via the service corridor. A pair of Kinnaree wings — one crooked on the wall, one fallen on the floor."

    think "In the Manohra dance-drama, the half-bird princess Manohra is stripped of her magic wings and trapped in the human world until she wins them back. For the stage, these wings are built to match the story — a quick-release clasp lets a dressing assistant unclip them cleanly, in seconds, for the costume change."

    $ part6_hotspots = [
        Hotspot("wall_wing", 0.066, 0.278, 0.43, 0.257, valign=0.5, idle="images/obj/p6_wall_wing.png", correct=False, text="This one's just been unhooked and rehung a little crooked — the clasp is untouched. Someone brushed past it in a hurry, nothing more."),
        Hotspot("floor_wing", 0.40, 0.50, 0.22, 0.30, idle="images/obj/p6_floor_wing_down.png", correct=True, label="floor_wing",
                reveal="images/obj/p6_floor_wing.png", text="This one didn't unclip — the strap's been torn clean off. Underneath, a folded note."),
        Hotspot("clasp_table", 0.03, 0.80, 0.08, 0.14, correct=False, idle="images/icon/ins_clasp.png", reveal="images/obj/p6_prop_table.png", label="clasp_table", insight="quick_release_test",
                text="A prop table holds a spare quick-release clasp. You test it by hand."),
    ]

    call puzzle_loop("bg_service_corridor", part6_hotspots)

    $ part6_note = [
        Hotspot("note", 0.40, 0.50, 0.22, 0.30, idle="images/icon/art_pamphlet.png", correct=True, label="note",
                reveal="images/obj/p6_reveal.png", text="You unfold it. A torn pamphlet page — a photo of a Filipino parol."),
    ]

    call puzzle_loop("bg_service_corridor", part6_note)

    $ add_artifact("pamphlet")

    call screen continue_prompt("Continue", "bg_service_corridor")

    jump part7


# ============================================================================
# part7.rpy
# ============================================================================

# Part 7 — The Filipino Parol
# ============================
# Main lobby, revisited. Three parols rotate evenly in the draft; a
# fourth dips, one tip weighed down.

label part7:

    call show_part_title("PART 7 — THE FILIPINO PAROL")

    scene bg_lobby_parol
    with fade

    narrator "Back in the lobby, several parols hang and slowly rotate in the draft."

    think "The parol — a star lantern lighting the way to dawn Mass during Simbang Gabi, and centrepiece of Pampanga's giant lantern festival. Parols rotate evenly in the draft — unless something is weighing one of them down."

    $ part7_hotspots = [
        Hotspot("par1", 0.053, 0.03, 0.16, 0.35, valign=0.0, idle="images/obj/p7_parol_a.png", correct=False, text="A bamboo-framed parol, spinning fine."),
        Hotspot("par2", 0.236, 0.03, 0.16, 0.35, valign=0.0, idle="images/obj/p7_parol_b.png", correct=False, text="A parol covered in papel de hapon — Japanese paper — spinning fine."),
        Hotspot("dipping", 0.420, 0.03, 0.16, 0.35, valign=0.0, idle="images/obj/p7_dipping.png", correct=True, label="dipping"),
        Hotspot("par3", 0.596, 0.03, 0.16, 0.35, valign=0.0, idle="images/obj/p7_parol_c.png", correct=False, text="A smaller capiz-shell parol, spinning fine."),
        Hotspot("overlook", 0.02, 0.85, 0.14, 0.08, correct=False, idle="images/obj/p7_mezzanine.png", label="overlook", exploration=True,
                text="From the mezzanine, you spot Mr. Lim below, pacing and checking his watch. The clock's still running."),
    ]

    call puzzle_loop("bg_lobby_parol", part7_hotspots)

    narrator "One parol dips lower than the rest, one tip visibly weighed down."

    narrator "A keycard is stuck to the weighted point of the star."

    $ part7_keycard = [
        Hotspot("keycard", 0.42, 0.24, 0.16, 0.14, valign=1.0, idle="images/icon/art_keycard.png", correct=True, label="keycard",
                reveal="images/obj/p7_reveal.png", text="You peel it free. It's labeled: STORAGE LEVEL."),
    ]

    call puzzle_loop("bg_lobby_parol", part7_keycard)

    $ add_artifact("keycard")

    call screen continue_prompt("Continue", "bg_lobby_parol")

    jump part8


# ============================================================================
# part8.rpy
# ============================================================================

# Part 8 — The Finale (Storage Level)
# ====================================
# Different mechanic: dialogue, evidence recap, a two-check comparison
# puzzle, and a binary GENUINE / FORGERY call.

screen evidence_recap_screen():
    modal True
    zorder 70

    frame:
        align (0.5, 0.5)
        xsize 1400
        background Solid("#000000cc")
        padding (40, 30)

        vbox:
            spacing 24
            xalign 0.5

            text "The clues you've gathered..." size 34 color "#f2e2b6" xalign 0.5

            grid 3 2:
                spacing 40
                xalign 0.5

                for key in ["smudge", "thread", "turtle_note", "hairclip", "pamphlet", "keycard"]:
                    $ artifact = ARTIFACTS[key]
                    vbox:
                        xsize 380
                        spacing 8

                        frame:
                            xysize (90, 90)
                            xalign 0.5
                            background Frame("gui/frame.png", 10, 10)
                            add artifact["icon"] fit "contain" xysize (68, 68) align (0.5, 0.5)

                        text artifact["name"] size 20 color "#f2e2b6" xalign 0.5 text_align 0.5

            if len(artifacts_collected) >= 6:
                button:
                    xalign 0.5
                    padding (30, 12)
                    background Frame("gui/frame.png", 10, 10)
                    action Return(True)
                    text "Continue" size 28 color "#f2e2b6" xalign 0.5 yalign 0.5
            else:
                text "(still missing evidence...)" size 20 color "#998" xalign 0.5


screen part8_compare_screen(checks_done):
    tag puzzle

    add "bg_costume_compare"

    button:
        xpos 0.08 ypos 0.30 xsize 0.38 ysize 0.5
        background Solid("#ffffff1a")
        hover_background Solid("#ffe9a840")
        action Return("angle")
        add "images/obj/p8_angle.png" fit "contain" xysize (512, 340) xalign 0.5 yalign 0.5

    button:
        xpos 0.54 ypos 0.30 xsize 0.38 ysize 0.5
        background Solid("#ffffff1a")
        hover_background Solid("#ffe9a840")
        action Return("crackle")
        add "images/obj/p8_crackle.png" fit "contain" xysize (512, 340) xalign 0.5 yalign 0.5

    if checks_done["angle"] and checks_done["crackle"]:
        button:
            xalign 0.32 yalign 0.94
            padding (30, 12)
            background Frame("gui/frame.png", 10, 10)
            action Return("genuine")
            text "GENUINE" size 28 color "#f2e2b6" xalign 0.5 yalign 0.5

        button:
            xalign 0.68 yalign 0.94
            padding (30, 12)
            background Frame("gui/frame.png", 10, 10)
            action Return("forgery")
            text "FORGERY" size 28 color "#f2e2b6" xalign 0.5 yalign 0.5


label part8:

    call show_part_title("PART 8 — THE FINALE (STORAGE LEVEL)")

    scene bg_storage_door
    with fade

    narrator "The storage level door. It needs the keycard."

    call screen continue_prompt("Unlock with Storage Keycard")

    scene bg_storage_interior
    with fade

    show sarah_impatient at left
    with dissolve

    narrator "The door beeps open. Inside: SARAH, unharmed, arms crossed, clearly out of patience."

    sarah "Finally. Do you know how long I've been sitting on a costume trunk? Tell Mr. Lim I'm ready the second you let me out of here."

    you "What happened?"

    sarah "I was backstage running lines when I heard two of the exhibit handlers arguing — about that."

    narrator "She points to a trunk, tagged Batik Parang Rusak."

    sarah "One said it was genuine. The other said it wasn't. When they realised I'd heard everything, they panicked and moved me down here. Said they just needed an hour for \"the transaction\" to clear. The show was their cover story."

    think "Parang Rusak — a royal Javanese pattern, once reserved for the Sultan alone, forbidden to commoners. If this one's a forgery, someone's about to sell a very expensive lie."

    $ asked_faces = False
    $ asked_soundproof = False
    $ done_asking = False

    while not done_asking:
        menu:
            "Did you see their faces?" if not asked_faces:
                $ asked_faces = True
                sarah "Enough to describe them, if it comes to that. One had a company badge, half-turned away from me the whole time."

            "Why didn't you scream for help?" if not asked_soundproof:
                $ asked_soundproof = True
                show sarah_wry at left
                sarah "(dryly) This room's soundproofed — built that way so costume fittings don't leak backstage noise. I tried."
                show sarah_impatient at left

            "Move to the evidence.":
                $ done_asking = True

    call screen evidence_recap_screen

    narrator "Two images, side by side: the batik costume in question, and a reference photo of the genuine Parang Rusak pattern."

    narrator "(Click on the costume to check different details against the reference — try the pattern's angle, then its wax crackle lines.)"

    $ checks_done = {"angle": False, "crackle": False}
    $ genuine_attempts = 0

    while True:
        call screen part8_compare_screen(checks_done)

        if _return == "angle":
            $ checks_done["angle"] = True
            narrator "Check 1 — Angle: the motif sits at a clean 45 degrees, matching the reference."

        elif _return == "crackle":
            $ checks_done["crackle"] = True
            narrator "Check 2 — Wax Crackle Pattern: a subtle deviation from the reference. The lines that should be identical aren't quite. That's the tell."

        elif _return == "genuine":
            $ genuine_attempts += 1
            if genuine_attempts >= 2:
                jump part8_bad_ending
            else:
                narrator "Wait — check the wax crackle pattern again."

        elif _return == "forgery":
            if len(insight_fragments) >= 4:
                jump part8_best_ending
            else:
                jump part8_good_ending


label part8_best_ending:

    you "It's a forgery. And I can prove it."

    narrator "Sarah is already halfway out the door."

    sarah "Tell that to security. I have a wedding scene to get to."

    narrator "Security is alerted; the exhibit handlers are caught with the forged costume before the transaction clears. Backstage, Sarah makes it into costume with minutes to spare. Onstage, Prince Panji finally finds Candra Kirana — the real one, not her understudy — and the play reaches its wedding scene."

    scene bg_backstage_epilogue
    show lim_warm
    with dissolve

    narrator "Mr. Lim finds you backstage afterwards, still catching his breath. He says the theatre is finally going to run a proper guided tour of the collection — \"so people stop walking past all this without seeing it.\""

    think "A missing bride, a forged batik — solved backstage, between the lobby lights going down and the curtain going up. You've solved two mysteries today — and you actually looked, this time, at everything the theatre had to show you."

    scene black
    with dissolve

    "{b}The End{/b}."

    return


label part8_good_ending:

    you "It's a forgery. And I can prove it."

    narrator "Sarah is already halfway out the door."

    sarah "Tell that to security. I have a wedding scene to get to."

    narrator "Security is alerted; the exhibit handlers are caught with the forged costume before the transaction clears. Backstage, Sarah makes it into costume with minutes to spare. Onstage, Prince Panji finally finds Candra Kirana, and the play reaches its wedding scene."

    narrator "Mr. Lim is simply relieved — no bonus tour, no extra warmth, just a tired \"thank you\" before he's pulled away by a stage manager."

    think "A missing bride, a forged batik — solved backstage, between the lobby lights going down and the curtain going up. You've solved two mysteries today."

    scene black
    with dissolve

    "{b}The End{/b}."

    return


label part8_bad_ending:

    you "It's genuine. It has to be."

    narrator "By the time you insist a second time, the handlers finish the transaction and slip out in the confusion of the show starting."

    narrator "Sarah is still freed — that was never in question — and still reaches the stage in time. But the forged Parang Rusak is now out in the world, sold as real."

    scene bg_storage_empty
    with dissolve

    think "You found the bride. The lie got away anyway."

    scene black
    with dissolve

    "{b}The End{/b}."

    return


# ============================================================================
# CHAPTER 2 — THE SILENT SALA
# ============================================================================
# New cast, new mechanics, new artifacts/insights, its own ending set.
# Placeholder art throughout (solid-color backgrounds, plain drawn shapes for
# the instruments) until real art and audio land -- every mechanic and story
# beat underneath is fully real and winnable/losable on its own logic.

# --- Characters -------------------------------------------------------------

define ajan_souvanh = Character("Ajan Souvanh", color="#5a4a2e")
define nalin = Character("Nalin", color="#1f5a4a")
define tui = Character("Tui", color="#5a2e3a")

image ajan_souvanh_stern = "images/ch2_char/ajan_souvanh_stern.png"
image ajan_souvanh_warm = "images/ch2_char/ajan_souvanh_warm.png"
image nalin_defensive = "images/ch2_char/nalin_defensive.png"
image nalin_warm = "images/ch2_char/nalin_warm.png"
image tui_ashamed = "images/ch2_char/tui_ashamed.png"
image tui_defensive = "images/ch2_char/tui_defensive.png"

# --- Backgrounds (placeholder) -----------------------------------------------

image bg_ch2_sala = "images/ch2_bg/bg_ch2_sala.png"
image bg_ch2_gongs = "images/ch2_bg/bg_ch2_gongs.png"
image bg_ch2_veranda = "images/ch2_bg/bg_ch2_veranda.png"
image bg_ch2_workshop = "images/ch2_bg/bg_ch2_workshop.png"
image bg_ch2_loft = "images/ch2_bg/bg_ch2_loft.png"
image bg_ch2_terrace_night = "images/ch2_bg/bg_ch2_terrace_night.png"
image bg_ch2_empty_case = "images/ch2_bg/bg_ch2_empty_case.png"
image bg_ch2_khaen_plate = "images/ch2_bg/bg_ch2_khaen_plate.png"
image ch2_title_card = "images/ch2_bg/ch2_title_card.png"

# --- Artifacts / Insight Fragments (separate from Chapter 1's) --------------

default ch2_artifacts_collected = []
default ch2_insight_fragments = []
default ch2_inventory_open = False

init python:

    CH2_ARTIFACTS = {

        "wax_scraping": {
            "name": "Wax-and-Lead Scraping",
            "desc": "A curl of fresh tuning wax lifted from under a gong -- soft, glossy, still holding a thumbprint that isn't Ajan Souvanh's.",
            "icon": "images/ch2_ui/icon_wax_scraping.png",
        },

        "naga_silk": {
            "name": "Naga Silk Strip",
            "desc": "A torn band of mudmee ikat silk, pulled from where it was wedged under a lanat bar to kill the note. Nalin's own weaving.",
            "icon": "images/ch2_ui/icon_naga_silk.png",
        },

        "tui_letter": {
            "name": "Tui's Folded Letter",
            "desc": "Found rattling inside the body of his phin -- his own account of what he did, and why, written before anyone accused him of anything.",
            "icon": "images/ch2_ui/icon_tui_letter.png",
        },

    }

    CH2_INSIGHTS = {

        "photographer": {
            "name": "The Photographer",
            "desc": "Mr. Vongsa sent a photographer Tuesday to \"catalogue the collection\" -- but he only photographed the khaen, for forty minutes.",
            "icon": None,
        },

        "tuning_mat": {
            "name": "The Tuning Mat",
            "desc": "Gongs are retuned by adding or shaving wax and lead underneath, never by cutting the bronze -- retuning is routine, reversible, and leaves no mark on the instrument itself.",
            "icon": "images/ch2_ui/tuning_mat.png",
        },

        "mural": {
            "name": "The Ensemble Mural",
            "desc": "An old temple-style mural shows the khaen player seated at the center of the ensemble, not the edge -- everyone else tunes to that one instrument by ear.",
            "icon": "images/ch2_ui/icon_mural.png",
        },

        "hiding_spot": {
            "name": "Bamboo in Bamboo",
            "desc": "Tui hid the real khaen in the drying rack, among the raw pipe stock. Nobody looks for an instrument in the parts it's made of.",
            "icon": None,
        },

    }

    def ch2_add_artifact(key):
        if key not in ch2_artifacts_collected:
            ch2_artifacts_collected.append(key)
            renpy.show_screen("toast_notice", img="images/ui/toast_artifact.png")

    def ch2_add_insight(key):
        if key not in ch2_insight_fragments:
            ch2_insight_fragments.append(key)
            renpy.show_screen("toast_notice", img="images/ui/toast_insight.png")


screen ch2_inventory_bar():
    zorder 50

    button:
        xalign 1.0
        yalign 0.0
        xoffset -16
        yoffset 16
        xsize 260
        ysize 56
        padding (18, 10)
        background Frame("images/ui/context_card.png", Borders(38, 34, 38, 30))
        hover_background Frame("images/ui/context_card.png", Borders(38, 34, 38, 30))
        action ToggleVariable("ch2_inventory_open")

        text "Journal — [len(ch2_artifacts_collected)]/[len(CH2_ARTIFACTS)], [len(ch2_insight_fragments)]/[len(CH2_INSIGHTS)] [('▾' if ch2_inventory_open else '▸')]" size 17 color "#4a3016" xalign 0.5 yalign 0.5

    if ch2_inventory_open:
        # Slot centers were measured against this specific panel art (a
        # 3-square / 4-circle layout built for exactly our 3 artifacts and
        # 4 insights) -- not the generic 6-slot Chapter 1 panel.
        $ jp_w = 940
        $ jp_h = int(jp_w * 1024 / 1536)
        $ artifact_slots = [0.127, 0.264, 0.400]
        $ insight_slots = [0.553, 0.677, 0.801, 0.925]

        fixed:
            xalign 1.0
            yalign 0.0
            xoffset -16
            yoffset 66
            xysize (jp_w, jp_h)

            add "images/ch2_ui/journal_panel_ch2.png" xysize (jp_w, jp_h)

            for i, key in enumerate(CH2_ARTIFACTS):
                if key in ch2_artifacts_collected:
                    $ artifact = CH2_ARTIFACTS[key]
                    button:
                        xpos artifact_slots[i] ypos 0.51 anchor (0.5, 0.5)
                        xysize (90, 90)
                        background None
                        hover_background Solid("#ffffff22")
                        action Show("artifact_detail", artifact=artifact)

                        if artifact["icon"]:
                            add artifact["icon"] fit "contain" xysize (78, 78) align (0.5, 0.5)
                        else:
                            frame:
                                xysize (70, 70)
                                align (0.5, 0.5)
                                background Solid("#7a5518")
                                text artifact["name"][0] size 34 color "#f2e2b6" align (0.5, 0.5)

            for i, key in enumerate(CH2_INSIGHTS):
                if key in ch2_insight_fragments:
                    $ insight = CH2_INSIGHTS[key]
                    button:
                        xpos insight_slots[i] ypos 0.51 anchor (0.5, 0.5)
                        xysize (80, 80)
                        background None
                        hover_background Solid("#ffffff22")
                        action Show("artifact_detail", artifact=insight)

                        if insight["icon"]:
                            add insight["icon"] fit "contain" xysize (68, 68) align (0.5, 0.5)
                        else:
                            frame:
                                xysize (62, 62)
                                align (0.5, 0.5)
                                background Solid("#1f5a75")
                                text insight["name"][0] size 30 color "#bdeaff" align (0.5, 0.5)


screen ch2_evidence_recap_screen():
    modal True
    zorder 70

    frame:
        align (0.5, 0.5)
        xsize 1200
        background Solid("#000000cc")
        padding (40, 30)

        vbox:
            spacing 24
            xalign 0.5

            text "The evidence you've gathered..." size 34 color "#f2e2b6" xalign 0.5

            hbox:
                spacing 50
                xalign 0.5

                for key in CH2_ARTIFACTS:
                    $ artifact = CH2_ARTIFACTS[key]
                    vbox:
                        xsize 340
                        spacing 8

                        frame:
                            xysize (90, 90)
                            xalign 0.5
                            background Solid("#7a5518")
                            text artifact["name"][0] size 40 color "#f2e2b6" align (0.5, 0.5)

                        text artifact["name"] size 20 color "#f2e2b6" xalign 0.5 text_align 0.5

            if len(ch2_artifacts_collected) >= len(CH2_ARTIFACTS):
                button:
                    xalign 0.5
                    padding (30, 12)
                    background Frame("gui/frame.png", 10, 10)
                    action Return(True)
                    text "Continue" size 28 color "#f2e2b6" xalign 0.5 yalign 0.5
            else:
                text "(still missing evidence...)" size 20 color "#998" xalign 0.5


# ---------------------------------------------------------------------------
# Mechanic A — Listen and Reorder (the khong wong, Part 2)
# Sixteen gongs, two swapped. Click one gong then another to swap them back.
# Pitch is also encoded as wax-blob size (bigger blob = more wax = lower
# note) so the puzzle is solvable without audio, per the design doc.

init python:

    def ch2_new_gongs():
        store.ch2_gongs = list(range(1, 17))
        i, j = 10, 12
        store.ch2_gongs[i], store.ch2_gongs[j] = store.ch2_gongs[j], store.ch2_gongs[i]
        store.ch2_gong_pick = None
        store.ch2_gong_solved = False

    def ch2_gong_click(idx):
        if store.ch2_gong_solved:
            return
        renpy.play("audio/sfx/gong_hit.mp3", channel="sound")
        if store.ch2_gong_pick is None:
            store.ch2_gong_pick = idx
        elif store.ch2_gong_pick == idx:
            store.ch2_gong_pick = None
        else:
            a = store.ch2_gong_pick
            store.ch2_gongs[a], store.ch2_gongs[idx] = store.ch2_gongs[idx], store.ch2_gongs[a]
            store.ch2_gong_pick = None
            if store.ch2_gongs == sorted(store.ch2_gongs):
                store.ch2_gong_solved = True
                renpy.play("audio/sfx/success_chime.mp3", channel="sound")


default ch2_gongs = []
default ch2_gong_pick = None
default ch2_gong_solved = False


screen ch2_gong_screen():
    tag puzzle

    add "bg_ch2_gongs"

    text "The Khong Wong — click one gong, then another, to swap them." xalign 0.5 yalign 0.08 size 20 color "#f2e2b6"

    fixed:
        for idx in range(16):
            $ pitch = ch2_gongs[idx]
            # More wax = lower note (per the tuning-mat insight), so the
            # biggest blob (bucket 1) belongs to the lowest pitches.
            $ blob_idx = min(4, (pitch - 1) // 4 + 1)
            $ gong_img = "images/ch2_ui/gong_selected.png" if ch2_gong_pick == idx else "images/ch2_ui/gong_idle.png"
            $ blob_img = "images/ch2_ui/wax_blob_%d.png" % blob_idx

            button:
                # Pixel xpos/ypos with explicit xanchor/yanchor here --
                # `yalign` sets ypos AND yanchor to the SAME fraction, which
                # made these buttons' real (clickable) rects land somewhere
                # other than where they're drawn. Absolute coordinates sidestep
                # that ambiguity entirely.
                xpos (60 + idx * 75) ypos 560 xanchor 0.5 yanchor 1.0
                xsize 60 ysize 280
                background None
                action Function(ch2_gong_click, idx)

                vbox:
                    yalign 1.0 xalign 0.5
                    spacing 2

                    add gong_img fit "contain" xysize (54, 72) xalign 0.5
                    add blob_img fit "contain" xysize (30, 44) xalign 0.5
                    text "[pitch]" xalign 0.5 size 14 color "#f2e2b6"

    if ch2_gong_solved:
        button:
            xalign 0.5
            yalign 0.94
            xsize 460
            ysize 54
            padding (30, 12)
            background Frame("images/ui/continue_idle.png", Borders(58, 12, 58, 12))
            hover_background Frame("images/ui/continue_hover.png", Borders(58, 12, 58, 12))
            action Return(True)

            text "Continue" size 26 color "#4a3016" xalign 0.5 yalign 0.5


# ---------------------------------------------------------------------------
# Mechanic B — Echo the Phrase (the lanat, Part 3)
# Three rounds (4, 5, 6 notes). Round 3 is deliberately unwinnable -- one bar
# in it is dead, and clicking that dead bar directly IS the solution.

init python:

    def ch2_lanat_sequence(n):
        return [renpy.random.randint(0, 7) for _ in range(n)]


default ch2_lanat_seq = []
default ch2_lanat_highlight = None
default ch2_lanat_message = ""
default ch2_lanat_dead_bar = 5
default ch2_lanat_fails = 0
default ch2_lanat_dead_found = False


screen ch2_lanat_screen():
    tag puzzle

    add "bg_ch2_veranda"
    add "images/ch2_ui/lanat_instrument.png" fit "contain" xalign 0.5 yalign 0.64 xsize 950

    text "The Lanat" xalign 0.5 yalign 0.06 size 30 color "#f2e2b6"
    text ch2_lanat_message xalign 0.5 yalign 0.14 size 20 color "#bdeaff"

    fixed:
        for bar in range(8):
            button:
                # Pixel xpos/ypos + explicit xanchor/yanchor -- see the note
                # on the gong buttons above about `yalign` silently setting
                # both position and anchor together.
                xpos (128 + bar * 134) ypos 446 xanchor 0.5 yanchor 1.0
                xsize 80 ysize 220
                background (Solid("#e8c96a99") if ch2_lanat_highlight == bar else Solid("#00000000"))
                action [Play("sound", "audio/sfx/mallet_note.mp3"), Return(bar)]
                text "[bar+1]" xalign 0.5 yalign 0.94 size 16 color "#f2e2b6" outlines [(2, "#000000", 0, 0)]


label ch2_lanat_puzzle:

    $ ch2_lanat_fails = 0
    $ ch2_lanat_dead_found = False
    $ round_num = 1

    while round_num <= 3 and not ch2_lanat_dead_found:
        $ length = {1: 4, 2: 5, 3: 6}[round_num]
        $ ch2_lanat_seq = ch2_lanat_sequence(length)
        if round_num == 3:
            $ ch2_lanat_seq[2] = ch2_lanat_dead_bar

        $ round_solved = False

        while not round_solved and not ch2_lanat_dead_found:
            $ ch2_lanat_message = "Listen..."
            $ ch2_lanat_highlight = None
            show screen ch2_lanat_screen
            python:
                renpy.pause(0.3, hard=True)
                for _b in ch2_lanat_seq:
                    ch2_lanat_highlight = _b
                    renpy.play("audio/sfx/mallet_note.mp3", channel="sound")
                    renpy.pause(0.55, hard=True)
                    ch2_lanat_highlight = None
                    renpy.pause(0.2, hard=True)
            hide screen ch2_lanat_screen

            $ ch2_lanat_message = "Echo it back."
            $ pos = 0
            $ mistake = False

            while pos < length and not mistake and not ch2_lanat_dead_found:
                call screen ch2_lanat_screen
                $ clicked_bar = _return
                if round_num == 3 and pos == 2 and clicked_bar == ch2_lanat_dead_bar:
                    $ ch2_lanat_dead_found = True
                elif clicked_bar == ch2_lanat_seq[pos]:
                    $ pos += 1
                else:
                    $ mistake = True

            if ch2_lanat_dead_found:
                $ renpy.play("audio/sfx/success_chime.mp3", channel="sound")
            elif mistake:
                $ ch2_lanat_message = "The phrase slips. Listen again."
                if round_num == 3:
                    $ ch2_lanat_fails += 1
                    if ch2_lanat_fails == 2:
                        ajan_souvanh "Stop. Play that third bar again. Just that one."
            else:
                $ round_solved = True
                $ renpy.play("audio/sfx/success_chime.mp3", channel="sound")

        if not ch2_lanat_dead_found:
            $ round_num += 1

    return


# ---------------------------------------------------------------------------
# Mechanic C — Slide to Tune (the phin, Part 4 stage one)
# Three sliders, each with a hidden target and ~5% tolerance. A match meter
# per string shows how close it is; all three must land at once.

default ch2_tune_v0 = 10.0
default ch2_tune_v1 = 80.0
default ch2_tune_v2 = 20.0
default ch2_tune_t0 = 50.0
default ch2_tune_t1 = 50.0
default ch2_tune_t2 = 50.0
default ch2_phin_chimed = False

init python:

    def ch2_new_tuning():
        store.ch2_tune_t0 = renpy.random.uniform(25, 75)
        store.ch2_tune_t1 = renpy.random.uniform(25, 75)
        store.ch2_tune_t2 = renpy.random.uniform(25, 75)
        store.ch2_tune_v0 = renpy.random.uniform(0, 100)
        store.ch2_tune_v1 = renpy.random.uniform(0, 100)
        store.ch2_tune_v2 = renpy.random.uniform(0, 100)
        store.ch2_phin_chimed = False

    def ch2_tuned(v, t):
        return abs(v - t) <= 5

    def ch2_all_tuned():
        return (ch2_tuned(store.ch2_tune_v0, store.ch2_tune_t0)
                and ch2_tuned(store.ch2_tune_v1, store.ch2_tune_t1)
                and ch2_tuned(store.ch2_tune_v2, store.ch2_tune_t2))


screen ch2_phin_screen():
    tag puzzle

    add "bg_ch2_workshop"
    add ("images/ch2_ui/phin_tuned.png" if ch2_all_tuned() else "images/ch2_ui/phin_slack.png") fit "contain" xalign 0.07 yalign 0.55 ysize 520

    text "The Phin — drag each peg until its string locks in tune." xalign 0.5 yalign 0.06 size 22 color "#f2e2b6"

    hbox:
        align (0.5, 0.55)
        spacing 140

        vbox:
            spacing 10
            xsize 100
            text "String 1" xalign 0.5 size 18 color "#f2e2b6"
            vbar value VariableValue("ch2_tune_v0", 100.0) xalign 0.5 ysize 280 changed Play("sound", "audio/sfx/phin_pluck.mp3")
            text ("In tune" if ch2_tuned(ch2_tune_v0, ch2_tune_t0) else "tuning...") xalign 0.5 size 16 color ("#7fdd7f" if ch2_tuned(ch2_tune_v0, ch2_tune_t0) else "#998877")

        vbox:
            spacing 10
            xsize 100
            text "String 2" xalign 0.5 size 18 color "#f2e2b6"
            vbar value VariableValue("ch2_tune_v1", 100.0) xalign 0.5 ysize 280 changed Play("sound", "audio/sfx/phin_pluck.mp3")
            text ("In tune" if ch2_tuned(ch2_tune_v1, ch2_tune_t1) else "tuning...") xalign 0.5 size 16 color ("#7fdd7f" if ch2_tuned(ch2_tune_v1, ch2_tune_t1) else "#998877")

        vbox:
            spacing 10
            xsize 100
            text "String 3" xalign 0.5 size 18 color "#f2e2b6"
            vbar value VariableValue("ch2_tune_v2", 100.0) xalign 0.5 ysize 280 changed Play("sound", "audio/sfx/phin_pluck.mp3")
            text ("In tune" if ch2_tuned(ch2_tune_v2, ch2_tune_t2) else "tuning...") xalign 0.5 size 16 color ("#7fdd7f" if ch2_tuned(ch2_tune_v2, ch2_tune_t2) else "#998877")

    if ch2_all_tuned() and not ch2_phin_chimed:
        $ ch2_phin_chimed = True
        $ renpy.play("audio/sfx/success_chime.mp3", channel="sound")

    if ch2_all_tuned():
        button:
            xalign 0.5
            yalign 0.94
            xsize 460
            ysize 54
            padding (30, 12)
            background Frame("images/ui/continue_idle.png", Borders(58, 12, 58, 12))
            hover_background Frame("images/ui/continue_hover.png", Borders(58, 12, 58, 12))
            action Return(True)

            text "Continue" size 26 color "#4a3016" xalign 0.5 yalign 0.5


# ---------------------------------------------------------------------------
# Mechanic D — Two-Check Comparison and Final Call (Part 4 finale)
# Same structure as Chapter 1's batik comparison, reused directly.

screen ch2_compare_screen(checks_done):
    tag puzzle

    add Solid("#241c14")
    add "bg_ch2_khaen_plate" fit "contain" xalign 0.5 yalign 0.58 xsize 1100

    text "Two Khaens, Side by Side" xalign 0.5 yalign 0.06 size 28 color "#f2e2b6"

    button:
        xpos 0.08 ypos 0.24 xsize 0.38 ysize 0.55
        background Solid("#ffffff0d")
        hover_background Solid("#ffe9a833")
        action Return("pairing")

        vbox:
            align (0.5, 0.92)
            spacing 4
            text ("✓ " if checks_done["pairing"] else "") + "Check 1 — Pipes & Pairing" xalign 0.5 size 20 color "#f2e2b6" text_align 0.5
            text "(click to compare pipe count and binding)" xalign 0.5 size 16 color "#bdeaff" text_align 0.5

    button:
        xpos 0.54 ypos 0.24 xsize 0.38 ysize 0.55
        background Solid("#ffffff0d")
        hover_background Solid("#ffe9a833")
        action Return("reeds")

        vbox:
            align (0.5, 0.92)
            spacing 4
            text ("✓ " if checks_done["reeds"] else "") + "Check 2 — Reeds & Seal" xalign 0.5 size 20 color "#f2e2b6" text_align 0.5
            text "(click to compare reed metal and resin seal)" xalign 0.5 size 16 color "#bdeaff" text_align 0.5

    if checks_done["pairing"] and checks_done["reeds"]:
        button:
            xalign 0.32 yalign 0.94
            padding (30, 12)
            background Frame("gui/frame.png", 10, 10)
            action Return("case")
            text "THE CASE KHAEN" size 24 color "#f2e2b6" xalign 0.5 yalign 0.5

        button:
            xalign 0.68 yalign 0.94
            padding (30, 12)
            background Frame("gui/frame.png", 10, 10)
            action Return("loft")
            text "THE LOFT KHAEN" size 24 color "#f2e2b6" xalign 0.5 yalign 0.5


# ---------------------------------------------------------------------------
# Part 1 — The Silent Sala

label ch2_part1:

    play music "audio/ch2_theme.mp3" fadein 1.0

    scene black
    with dissolve

    show screen ch2_chapter_card
    pause 2.2
    hide screen ch2_chapter_card
    with dissolve
    play music "audio/ch2_theme.mp3" 
    call show_part_title("PART 1: THE SILENT SALA")

    scene bg_ch2_sala
    with fade

    show ajan_souvanh_stern at left
    show nalin_defensive at right
    with dissolve

    ajan_souvanh "The case was not forced. The lock was not broken. Someone opened it with a key, took the khaen, and closed it again politely."

    narrator "Inside the case, on the silk, lies a khaen — bamboo pipes bound in two rows into a carved wooden windchest. It looks entirely correct."

    ajan_souvanh "And left this one in its place. Sixteen pipes. Eight pairs. The right length, the right binding, the right shape. I have played the real one every Ok Phansa for thirty-one years, and I cannot swear to you which of these is mine."

    nalin "Tui made that one. The copy. He's been making it for a year — Ajan set it as his apprentice piece."

    ajan_souvanh "Which is why everyone in this building has already decided he swapped them and ran."

    nalin "He didn't run. He wouldn't leave his phin behind. It's still in the workshop, on the bench, with the strings gone slack. Tui does not leave his phin."

    ajan_souvanh "We play in one hour, in front of the whole town, as the boats go down. I will not put a lie on that terrace and call it our heritage. But three of my instruments were touched last night, not one — the gong circle is out of order, the lanat has a note that will not sound, and my khaen is gone. Whoever did this was working, not stealing in a hurry."

    ajan_souvanh "You told the theatre in Java the difference between a real thing and a good copy. Walk through my halls. Tell me what was done here — and tell me whether the boy did it."

    think "Lai Sootsanaen, one of the oldest khaen modes, is built around a sustained drone — the khaen holds the note the whole ensemble tunes itself against. Without it, the gong circle and the lanat are only ever as true as whoever is guessing at the pitch."

    show screen ch2_inventory_bar

    $ ch2_asked_photographer = False
    $ ch2_asked_tui = False
    $ ch2_done_asking_p1 = False

    while not ch2_done_asking_p1:
        menu:
            "Has anyone else been in the halls this week?" if not ch2_asked_photographer:
                $ ch2_asked_photographer = True
                nalin "A photographer. Mr. Vongsa sent him Tuesday — said the donors wanted a catalogue of the collection. He photographed the khaen for about forty minutes. Just the khaen."
                $ ch2_add_insight("photographer")

            "Why are you so sure about Tui?" if not ch2_asked_tui:
                $ ch2_asked_tui = True
                nalin "Because he cried when Ajan let him hold the old khaen. You don't cry over a thing and then sell it."

            "Begin the investigation.":
                $ ch2_done_asking_p1 = True

    call screen continue_prompt("Begin Investigation")

    jump ch2_part2


# ---------------------------------------------------------------------------
# Part 2 — The Khong Wong

label ch2_part2:

    call show_part_title("PART 2 — THE KHONG WONG")

    scene bg_ch2_gongs
    with fade

    narrator "The khong wong — a circle of sixteen bossed bronze gongs slung in a rattan frame, lowest on the left to highest on the right. Each is tuned from beneath with a lump of beeswax and lead filings: more wax pulls the note lower, less lets it ring higher. A tuner does not file bronze. A tuner adds weight."

    menu:
        "Examine the tuning mat.":
            show expression "images/ch2_ui/tuning_mat.png" as ch2_reveal:
                xalign 0.5 yalign 0.45 zoom 0.55
            with dissolve

            narrator "A block of dark beeswax, a twist of paper holding lead filings, a small hammer, a rag. Gongs aren't tuned by cutting the bronze, which would ruin them, but by adding and shaving weight underneath — a gong can be retuned hundreds of times across a century and lose nothing."

            hide ch2_reveal
            with dissolve

            $ ch2_add_insight("tuning_mat")

        "Go straight to the gong circle.":
            pass

    narrator "(Click one gong, then another, to swap them — listen, or watch the wax, for where the climb breaks.)"

    $ ch2_new_gongs()
    call screen ch2_gong_screen

    narrator "With the gongs back in place, the circle rings once, cleanly, top to bottom."

    show expression "images/ch2_ui/reveal_wax.png" as ch2_reveal:
        xalign 0.5 yalign 0.45 zoom 0.6
    with dissolve

    narrator "But the wax under one of them is fresh — soft, glossy, still holding a thumbprint, where every other gong's wax is decades old, dull and hard. Someone re-tuned this gong within the last day or two, then hung it in the wrong place so nobody would strike it and notice."

    ajan_souvanh "That is my wax. That is my hammer's mark. But that is not my thumb, and it was done since Tuesday."

    hide ch2_reveal
    with dissolve

    $ ch2_add_artifact("wax_scraping")

    call screen continue_prompt()

    jump ch2_part3


# ---------------------------------------------------------------------------
# Part 3 — The Lanat

label ch2_part3:

    call show_part_title("PART 3 — THE LANAT")

    scene bg_ch2_veranda
    with fade

    show ajan_souvanh_stern at left
    with dissolve

    narrator "The lanat — a row of tuned hardwood bars over a long boat-shaped resonator, struck with two padded mallets. The bars are tuned the same way the gongs are. A bar that will not ring is almost never a broken bar. It is a blocked boat."

    menu:
        "Study the ensemble mural.":
            show expression "images/ch2_ui/icon_mural.png" as ch2_reveal:
                xalign 0.5 yalign 0.45 zoom 0.55
            with dissolve

            narrator "Gilt stencil on dark lacquer: the full ensemble laid out in order, with a khaen player seated at the center rather than the edge. The ensemble is arranged around whoever holds the drone — which is why a single substituted khaen would quietly pull the whole ensemble out of true."

            hide ch2_reveal
            with dissolve

            $ ch2_add_insight("mural")

        "Go straight to the lanat.":
            pass

    narrator "Ajan Souvanh plays a phrase. Echo it back — the same bars, in the same order."

    call ch2_lanat_puzzle

    show expression "images/ch2_ui/reveal_naga_silk.png" as ch2_reveal:
        xalign 0.5 yalign 0.45 zoom 0.6
    with dissolve

    narrator "The dead bar lifts aside, and looking into the boat: a strip of silk has been rolled tight and wedged under the bar's node, deadening it completely. Drawn out, it is mudmee ikat — indigo and cream, a naga mid-coil. One end is torn, not cut."

    show nalin_defensive at right
    with dissolve

    nalin "That's mine. That's off my loom — I'm weaving a case lining for the old khaen, it was Ajan's idea. Someone tore a piece off my loom and used it to break a note. Why would you do that?"

    hide ch2_reveal
    with dissolve

    think "Because a dead note stops a rehearsal. Because a stopped rehearsal means somebody opens the instrument. Because somebody wanted the instruments looked at closely — tonight, before the performance, by whoever would be listening."

    $ ch2_add_artifact("naga_silk")

    call screen continue_prompt()

    jump ch2_part4


# ---------------------------------------------------------------------------
# Part 4 — The Phin and the Khaen (Finale)

label ch2_part4:

    call show_part_title("PART 4 — THE PHIN AND THE KHAEN")

    scene bg_ch2_workshop
    with fade

    show nalin_defensive at right
    with dissolve

    nalin "I told you. He didn't run. That's his."

    narrator "Half-finished pipes in racks, a pot of dark resin gone cold, bamboo drying in bundles overhead. On the bench, alone, sits a phin — a long-necked three-string lute, its strings hanging visibly slack."

    narrator "A phin is tuned string by string against a reference. You do not detune an instrument you are abandoning in a hurry; you detune one you are protecting."

    narrator "(Drag each tuning peg until its match meter locks — all three strings need to be in tune at once.)"

    $ ch2_new_tuning()
    call screen ch2_phin_screen

    narrator "In tune, the player plucks it — and the body buzzes. Something inside is rattling against the soundboard."

    narrator "The player turns the phin over and shakes a folded paper out through the sound hole. Tui's letter."

    show expression "images/ch2_ui/reveal_tui_letter.png" as ch2_reveal:
        xalign 0.5 yalign 0.45 zoom 0.6
    with dissolve

    tui "Ajan. If you are reading this you have tuned my phin, which means it is you or it is Nalin, and either way I am glad it is not him."

    tui "Mr. Vongsa's photographer did not come to photograph the collection. He came to measure the khaen. He asked me the length of every pipe and wrote them down, and on Tuesday I heard Mr. Vongsa on the telephone say the buyer wanted it before Ok Phansa, while the halls were busy and nobody was counting."

    tui "So I did the only thing I could think of. I put my own khaen in the case and I took Ajan's and hid it where only a maker would look. I broke the lanat with a piece of Nalin's silk and hung two gongs wrong on purpose. I needed the ensemble to stop and look at the instruments tonight, before the boats. If you look, you find."

    tui "The one in the case is mine. Mine has brass reeds — brass is what an apprentice can afford. Ajan's has silver. Please check the reeds before you believe anybody, including me."

    hide ch2_reveal
    with dissolve

    $ ch2_add_artifact("tui_letter")

    call screen continue_prompt()

    scene bg_ch2_loft
    with fade

    show tui_ashamed at right
    show ajan_souvanh_stern at left
    with dissolve

    narrator "A ladder at the back of the workshop leads up into the drying loft. Tui is sitting among the bamboo bundles with the old khaen across his knees, having not slept."

    tui "I heard you all in the sala. I heard Ajan say he couldn't tell them apart. That's the worst part. I made it well. I made it too well."

    ajan_souvanh "Bring it down and put it beside yours. Then we will see which of us is the better judge — and you will stop deciding on your own what this collection can survive."

    $ ch2_asked_tell = False
    $ ch2_asked_hide = False
    $ ch2_done_asking_p4 = False

    while not ch2_done_asking_p4:
        menu:
            "Why not just tell Ajan Souvanh?" if not ch2_asked_tell:
                $ ch2_asked_tell = True
                tui "Because Mr. Vongsa pays for the roof, the mats, the bamboo, and my place here. If I accused him and I was wrong, I would be finished. If I accused him and I was right, I would still be finished."

            "Where did you hide it?" if not ch2_asked_hide:
                $ ch2_asked_hide = True
                tui "In the drying rack, in among the pipe stock. Bamboo hides in bamboo. Nobody looks for a khaen in the parts it's made of."
                $ ch2_add_insight("hiding_spot")

            "Move to the evidence.":
                $ ch2_done_asking_p4 = True

    call screen ch2_evidence_recap_screen

    narrator "Two khaens, side by side: the one that was in the display case, and the one Tui was holding in the loft. Both khaen paet — eight pairs, sixteen pipes."

    narrator "(Click each check, then make the call.)"

    $ ch2_checks_done = {"pairing": False, "reeds": False}
    $ ch2_khaen_attempts = 0

    while True:
        call screen ch2_compare_screen(ch2_checks_done)

        if _return == "pairing":
            $ ch2_checks_done["pairing"] = True
            narrator "Check 1 — Pipes & Pairing: both are eight pairs, sixteen pipes, matched descending lengths, correctly bound with kheua na nyang vine. Both pass."

        elif _return == "reeds":
            $ ch2_checks_done["reeds"] = True
            narrator "Check 2 — Reeds & Seal: the case khaen's reeds are brass, the resin sealing them even and recent. The loft khaen's reeds are a pale silver alloy, hand-beaten thin, the resin dull and darkened with decades of handling. Exactly what Tui's letter said to look for."

        elif _return == "case":
            $ ch2_khaen_attempts += 1
            if ch2_khaen_attempts >= 2:
                jump ch2_bad_ending
            else:
                narrator "Look at the reeds again. Brass is what an apprentice can afford."

        elif _return == "loft":
            if len(ch2_insight_fragments) >= 3:
                jump ch2_best_ending
            else:
                jump ch2_good_ending


# ---------------------------------------------------------------------------
# Endings

label ch2_best_ending:

    you "The loft khaen. That's the real one."

    narrator "Mr. Vongsa's arrangement is exposed before the buyer's deadline; the sale never happens. Ajan Souvanh tells the committee that an apprentice who built an instrument good enough to fool his own teacher has passed his apprentice piece — and that they will be discussing his methods separately, and at length."

    scene bg_ch2_terrace_night
    with dissolve

    narrator "On the river terrace, as the fire boats go down, the ensemble plays Lai Sootsanaen on the real khaen, Ajan Souvanh holding the drone and Tui on the phin beside him."

    show ajan_souvanh_warm at left
    show tui_defensive at right
    with dissolve

    ajan_souvanh "Since apparently a thing has to be played before anyone can tell whether it is real."

    think "A missing boy who was never running, a silenced note, a gong hung wrong on purpose. Three instruments broken by someone trying to be heard. You listened to all of it — and tonight the whole town is listening too."

    stop music fadeout 1.5

    scene black
    with dissolve

    "{b}The End{/b}."

    return


label ch2_good_ending:

    you "The loft khaen. That's the real one."

    narrator "The sale is stopped, the real khaen goes back in its case, and the ensemble plays it on the terrace as the boats go down. Tui keeps his place."

    scene bg_ch2_terrace_night
    with dissolve

    ajan_souvanh "Thank you—"

    narrator "He's drawn away by the ensemble before he finishes the sentence. The case is closed cleanly, but you moved through the conservatory too fast to be handed anything at the end of it."

    think "A missing boy who was never running, a silenced note, a gong hung wrong on purpose. You found the instrument and you cleared the boy."

    stop music fadeout 1.5

    scene black
    with dissolve

    "{b}The End{/b}."

    return


label ch2_bad_ending:

    you "The case khaen. That one's real."

    narrator "The ensemble carries the copy out to the terrace and plays it, and it sounds fine. It sounds, to almost everyone listening, exactly right. The boats go down the Mekong and the town applauds."

    scene bg_ch2_empty_case
    with dissolve

    narrator "Sometime in the following week the real khaen leaves the country in a crate declared as a bamboo souvenir. Tui, who cannot prove he was protecting anything, does not come back to the conservatory."

    think "You found the boy. Nobody believed him, including you."

    stop music fadeout 1.5

    scene black
    with dissolve

    "{b}The End{/b}."

    return

