from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty

class ValidatedInputWidget(BoxLayout):
    validated_text = StringProperty('')
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.validated_text = ''
    
    def _set_validated_text(self, value):
        if len(value) >= 5 and not any(char.isdigit() for char in value):
            return value
        return self.validated_text
    
    validated_text = property(
        lambda self: self._validated_text,
        lambda self, x: setattr(self, '_validated_text', self._set_validated_text(x)),
        bind=['_validated_text']
    )

class ValidationPropApp(App):
    def build(self):
        return ValidatedInputWidget()

if __name__ == '__main__':
    ValidationPropApp().run()