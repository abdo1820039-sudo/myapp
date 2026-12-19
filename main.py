from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (0.05, 0.05, 0.05, 1)

class Calculator(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=10, **kwargs)

        title = Label(
            text="آلة عبدالله المهندس المخترفة",
            font_size=28,
            bold=True,
            color=(1, 0.6, 0, 1),
            size_hint=(1, 0.12)
        )
        self.add_widget(title)

        self.screen = TextInput(
            text="",
            font_size=50,
            halign="right",
            readonly=True,
            background_color=(0.15, 0.15, 0.15, 1),
            foreground_color=(1, 1, 1, 1),
            size_hint=(1, 0.22)
        )
        self.add_widget(self.screen)

        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "C", "0", "=", "+"
        ]

        grid = GridLayout(cols=4, spacing=8)
        for b in buttons:
            if b in ["/", "*", "-", "+"]:
                color = (1, 0.6, 0, 1)
            elif b == "=":
                color = (0, 0.7, 0.3, 1)
            elif b == "C":
                color = (0.8, 0.1, 0.1, 1)
            else:
                color = (0.25, 0.25, 0.25, 1)

            btn = Button(
                text=b,
                font_size=35,
                bold=True,
                background_color=color,
                background_normal=""
            )
            btn.bind(on_press=self.press)
            grid.add_widget(btn)

        self.add_widget(grid)

    def press(self, btn):
        text = btn.text
        if text == "C":
            self.screen.text = ""
        elif text == "=":
            if self.screen.text == "2/1":
                self.screen.text = "مش رجولة"
            else:
                try:
                    self.screen.text = str(eval(self.screen.text))
                except:
                    self.screen.text = "غلط"
        else:
            self.screen.text += text

class MyApp(App):
    title = "آلة عبدالله المهندس المخترفة"
    def build(self):
        return Calculator()

MyApp().run()