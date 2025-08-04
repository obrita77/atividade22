from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.properties import StringProperty, ObjectProperty
from kivy.event import EventDispatcher

class GlobalState(EventDispatcher):
    current_status = StringProperty('')

class StatusDisplayWidget(BoxLayout):
    global_state = ObjectProperty()

class StatusChangerWidget(BoxLayout):
    global_state = ObjectProperty()
    new_status = StringProperty('')
    
    def change_status(self):
        if self.new_status:
            self.global_state.current_status = self.new_status

class EventCommApp(App):
    def build(self):
        global_state = GlobalState()
        
        display = StatusDisplayWidget(global_state=global_state)
        changer = StatusChangerWidget(global_state=global_state)
        
        root = BoxLayout(orientation='vertical')
        root.add_widget(display)
        root.add_widget(changer)
        return root

if __name__ == '__main__':
    EventCommApp().run()