[app]

title = KHAITMURAT WORLD CLOCK

package.name = khaitmuratworldclock
package.domain = org.khaitmurat

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas

version = 1.0

requirements = python3,kivy

orientation = landscape
fullscreen = 1

android.api = 33
android.minapi = 24
android.archs = arm64-v8a

android.accept_sdk_license = True

p4a.bootstrap = sdl2

[buildozer]

log_level = 2
warn_on_root = 1
