from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class NovaAI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        self.chat = Label(text="🤖 Nova AI ULTRA", size_hint_y=0.8)
        self.add_widget(self.chat)

        self.input = TextInput(size_hint_y=0.1, multiline=False)
        self.add_widget(self.input)

        self.btn = Button(text="Send 🚀", size_hint_y=0.1)
        self.btn.bind(on_press=self.reply)
        self.add_widget(self.btn)

    def reply(self, instance):
        msg = self.input.text.lower()

        if msg == "":
            return

        if "سلام" in msg:
            answer = "سلام 👋 خوش اومدی"
        elif "اسم" in msg:
            answer = "من Nova AI ULTRA هستم 🤖"
        elif "بازی" in msg:
            answer = "🎮 فعلاً نسخه ساده هستم"
        else:
            answer = "🤔 نمی‌فهمم ولی دارم یاد می‌گیرم"

        self.chat.text += f"\nYou: {msg}\nAI: {answer}"
        self.input.text = ""


class NovaApp(App):
    def build(self):
        return NovaAI()


NovaApp().run()
