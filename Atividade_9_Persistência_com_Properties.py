import json
import os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import NumericProperty

class PersistentCounter(BoxLayout):
    count = NumericProperty(0)
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.load_count()
    
    def increment(self):
        self.count += 1
    
    def load_count(self):
        if os.path.exists('counter.json'):
            try:
                with open('counter.json', 'r') as f:
                    self.count = json.load(f).get('count', 0)
            except:
                pass
    
    def save_count(self):
        with open('counter.json', 'w') as f:
            json.dump({'count': self.count}, f)

class StoragePropApp(App):
    def build(self):
        return PersistentCounter()
    
    def on_stop(self):
        self.root.save_count()

if __name__ == '__main__':
    StoragePropApp().run()