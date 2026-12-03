
import os
import math
from datetime import datetime

import pytz

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Ellipse, Line
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.image import Image
from kivy.uix.label import Label

# =====================================
# KHAITMURAT WORLD CLOCK
# BLACK & GOLD EDITION
# =====================================

BG = (0.015, 0.02, 0.03, 1)
GOLD = (0.85, 0.69, 0.36, 1)
DARK_GOLD = (0.48, 0.35, 0.15, 1)
FACE = (0.94, 0.91, 0.83, 1)
BLACK = (0.04, 0.05, 0.06, 1)
RED = (0.8, 0.17, 0.15, 1)
WHITE = (0.9, 0.9, 0.9, 1)
GREY = (0.6, 0.62, 0.65, 1)

CITIES = [
    ("ДУШАНБЕ", "TAJIKISTAN", "Asia/Dushanbe"),
    ("МОСКВА", "RUSSIA", "Europe/Moscow"),
    ("ЛОНДОН", "UNITED KINGDOM", "Europe/London"),
    ("ДУБАЙ", "UAE", "Asia/Dubai"),
    ("ПЕКИН", "CHINA", "Asia/Shanghai"),
    ("НЬЮ-ЙОРК", "USA", "America/New_York")
]

WEEKDAYS = [
    "ПОНЕДЕЛЬНИК", "ВТОРНИК", "СРЕДА",
    "ЧЕТВЕРГ", "ПЯТНИЦА", "СУББОТА",
    "ВОСКРЕСЕНЬЕ"
]

CITY_MARKS = [
    "ДУШ", "МОС", "ЛОН", "ПАР",
    "ДУБ", "ДЕЛ", "БАН", "ПЕК",
    "ТОК", "СЕУ", "СИД", "НЬЮ"
]


class ClockFace(FloatLayout):

    def __init__(self, timezone_name, **kwargs):
        super().__init__(**kwargs)

        self.timezone = pytz.timezone(timezone_name)

        self.marks = []

        for name in CITY_MARKS:
            label = Label(
                text=name,
                color=BLACK,
                font_size="8sp",
                size_hint=(None, None),
                size=(dp(32), dp(15))
            )
            self.add_widget(label)
            self.marks.append(label)

        self.bind(pos=self.redraw, size=self.redraw)

        Clock.schedule_interval(self.update_clock, 1)

    def update_clock(self, dt):
        self.redraw()

    def redraw(self, *args):

        w, h = self.size
        side = min(w, h)

        if side < 20:
            return

        cx = self.x + w / 2
        cy = self.y + h / 2
        r = side * 0.45

        self.canvas.clear()

        now = datetime.now(self.timezone)

        seconds = now.second + now.microsecond / 1000000
        minutes = now.minute + seconds / 60
        hours = (now.hour % 12) + minutes / 60

        with self.canvas:

            # Outer gold frame
            Color(*DARK_GOLD)
            Line(
                circle=(cx, cy, r * 1.04),
                width=dp(4)
            )

            Color(*GOLD)
            Line(
                circle=(cx, cy, r),
                width=dp(2)
            )

            # Clock face
            Color(*FACE)
            Ellipse(
                pos=(cx-r*0.94, cy-r*0.94),
                size=(r*1.88, r*1.88)
            )

            # Minute marks
            Color(*DARK_GOLD)

            for i in range(60):

                angle = math.radians(i * 6 - 90)

                outer = r * 0.87

                inner = r * (
                    0.77 if i % 5 == 0 else 0.83
                )

                x1 = cx + outer * math.cos(angle)
                y1 = cy + outer * math.sin(angle)

                x2 = cx + inner * math.cos(angle)
                y2 = cy + inner * math.sin(angle)

                Line(
                    points=[x1, y1, x2, y2],
                    width=dp(1.4 if i % 5 == 0 else 0.6)
                )

            # City names instead of numbers
            for i, label in enumerate(self.marks):

                angle = math.radians(i * 30 - 90)

                distance = r * 0.65

                label.center = (
                    cx + distance * math.cos(angle),
                    cy + distance * math.sin(angle)
                )

            # Hand positions
            def hand(angle, length):
                a = math.radians(angle - 90)

                return [
                    cx,
                    cy,
                    cx + length * math.cos(a),
                    cy + length * math.sin(a)
                ]

            # Hour hand
            Color(*BLACK)
            Line(
                points=hand(hours * 30, r * 0.43),
                width=dp(4),
                cap="round"
            )

            # Minute hand
            Line(
                points=hand(minutes * 6, r * 0.65),
                width=dp(2.5),
                cap="round"
            )

            # Second hand
            Color(*RED)
            Line(
                points=hand(seconds * 6, r * 0.77),
                width=dp(1),
                cap="round"
            )

            # Center
            Color(*GOLD)
            Ellipse(
                pos=(cx-dp(5), cy-dp(5)),
                size=(dp(10), dp(10))
            )


class CityCard(BoxLayout):

    def __init__(self, city, country, timezone_name, **kwargs):

        super().__init__(
            orientation="vertical",
            spacing=dp(1),
            padding=dp(3),
            **kwargs
        )

        self.timezone = pytz.timezone(timezone_name)

        self.add_widget(Label(
            text=city,
            color=GOLD,
            bold=True,
            font_size="19sp",
            size_hint_y=0.15
        ))

        self.add_widget(Label(
            text=country,
            color=GREY,
            font_size="10sp",
            size_hint_y=0.08
        ))

        self.face = ClockFace(
            timezone_name,
            size_hint_y=0.62
        )

        self.add_widget(self.face)

        self.date_label = Label(
            text="",
            color=GOLD,
            bold=True,
            font_size="13sp",
            size_hint_y=0.08
        )

        self.day_label = Label(
            text="",
            color=WHITE,
            font_size="10sp",
            size_hint_y=0.07
        )

        self.add_widget(self.date_label)
        self.add_widget(self.day_label)

        Clock.schedule_interval(self.update_date, 1)
        self.update_date(0)

    def update_date(self, dt):

        now = datetime.now(self.timezone)

        self.date_label.text = now.strftime("%d.%m.%Y")

        self.day_label.text = WEEKDAYS[now.weekday()]


class KhaitmuratWorldClock(App):

    def build(self):

        Window.clearcolor = BG
        Window.fullscreen = "auto"

        root = FloatLayout()

        # Optional personal photo background
        photo = os.path.join(
            os.path.dirname(__file__),
            "assets",
            "myphoto.jpg"
        )

        if os.path.exists(photo):

            background = Image(
                source=photo,
                allow_stretch=True,
                keep_ratio=False,
                opacity=0.25,
                size_hint=(1, 1)
            )

            root.add_widget(background)

        main = BoxLayout(
            orientation="vertical",
            padding=dp(12),
            spacing=dp(4)
        )

        # Header
        header = BoxLayout(
            orientation="vertical",
            size_hint_y=0.13
        )

        header.add_widget(Label(
            text="KHAITMURAT",
            color=GOLD,
            bold=True,
            font_size="32sp"
        ))

        header.add_widget(Label(
            text="W O R L D   C L O C K",
            color=WHITE,
            font_size="13sp"
        ))

        main.add_widget(header)

        # Six clocks
        grid = GridLayout(
            cols=3,
            rows=2,
            spacing=dp(8),
            size_hint_y=0.81
        )

        for city, country, timezone_name in CITIES:

            card = CityCard(
                city,
                country,
                timezone_name
            )

            grid.add_widget(card)

        main.add_widget(grid)

        # Footer
        main.add_widget(Label(
            text="BLACK & GOLD  |  DESIGNED BY KHAITMURAT",
            color=GOLD,
            font_size="11sp",
            size_hint_y=0.06
        ))

        root.add_widget(main)

        return root


if __name__ == "__main__":
    KhaitmuratWorldClock().run()
