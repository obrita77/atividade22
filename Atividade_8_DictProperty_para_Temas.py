from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import DictProperty

class ThemePropApp(App):
    app_theme = DictProperty({
        'primary': [0.2, 0.6, 0.8, 1],
        'secondary': [0.9, 0.9, 0.9, 1]
    })
    
    def build(self):
        return BoxLayout()
    
    def change_theme(self):
        if self.app_theme['primary'] == [0.2, 0.6, 0.8, 1]:
            self.app_theme = {
                'primary': [0.8, 0.2, 0.2, 1],
                'secondary': [0.2, 0.8, 0.2, 1]
            }
        else:
            self.app_theme = {
                'primary': [0.2, 0.6, 0.8, 1],
                'secondary': [0.9, 0.9, 0.9, 1]
            }

if __name__ == '__main__':
    ThemePropApp().run()