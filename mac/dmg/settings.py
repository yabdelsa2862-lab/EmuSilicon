# The window people see when they open the download (dmgbuild).
app = defines["app"]
files = [app]
symlinks = {"Applications": "/Applications"}
background = defines["background"]
window_rect = ((200, 200), (600, 428))
default_view = "icon-view"
icon_size = 112
text_size = 13
icon_locations = {"EmuSilicon.app": (150, 195), "Applications": (450, 195)}
format = "UDZO"
filesystem = "HFS+"
