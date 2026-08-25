from pydoc import text
from sys import path


from kivy.app import App
from kivy.uix import popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.core.window import Window
from pathlib import Path
from kivy.uix.popup import Popup


Window.size = (800, 600)


class NotebookApp(App):

    def build(self):
        layout = BoxLayout(orientation="vertical", spacing=10, padding=10)
        NotebookApp.title="Notebook opensource "

        self.text_input = TextInput(multiline=True, font_size=16, size_hint=(1, 0.85))
        layout.add_widget(self.text_input)

        btn_layout = BoxLayout(orientation="horizontal", spacing=10, size_hint=(1, 0.15))
        self.lbl=Label(text="")
        btn_layout.add_widget(self.lbl)


        btn_create = Button(text="Создать файл", size_hint=(0.3, 1))
        btn_create.bind()


        btn_save = Button(text="Сохранить", size_hint=(0.4, 1))
        btn_save.bind(on_press=self.save)



        btn_clear = Button(text="Очистить", size_hint=(0.3, 1))
        btn_clear.bind(on_press=self.clear)
        btn_bigger=Button(text="+", size_hint=(0.3, 1))
        btn_lower = Button(text="-", size_hint=(0.3, 1))
        btn_lower.bind(on_press=self.minus)
        btn_layout.add_widget(btn_lower)
        btn_layout.add_widget(btn_bigger)
        btn_bigger.bind(on_press=self.plus)


        btn_layout.add_widget(btn_create)
        btn_create.bind(on_press=self.create)
        btn_layout.add_widget(btn_save)
        btn_layout.add_widget(btn_clear)

        layout.add_widget(btn_layout)
        return layout
    def save(self, instance):
        text=self.text_input.text
        if text.strip()=="":
            self.lbl.text="nothing to save"

            return
        path = Path.home()/"Documents/notes.txt"
        path.write_text(text,encoding="utf-8")
        self.lbl.text=f"saving to {path}"

        path.touch(exist_ok=True)




    def clear(self, instance):
        text = self.text_input.text
        if text.strip()!="":
            self.text_input.text = ""



    def create(self, instance):
        text = self.text_input.text
        if text.strip()!="":
            self.text_input.text=""
        path = Path.home()/"Documents/notes.txt"
        path.write_text(text,encoding="utf-8")
        self.lbl.text=f"created in {path}"
    def plus(self, instance):
        self.text_input.font_size += 5
    def minus(self,instance):
        self.text_input.font_size -= 5


if __name__ == "__main__":
    NotebookApp().run()

