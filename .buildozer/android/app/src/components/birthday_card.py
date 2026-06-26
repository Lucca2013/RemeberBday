from kivymd.uix.card import MDCard
from kivymd.uix.label import MDLabel
from kivymd.uix.button import MDIconButton
from kivy.metrics import dp
from kivy.graphics import Color, RoundedRectangle


class BirthdayCard(MDCard):
    def __init__(self, birthday_data, on_delete=None, **kwargs):
        super().__init__(**kwargs)
        
        self.birthday_data = birthday_data
        self.on_delete_callback = on_delete
        
        self.orientation = "horizontal"
        self.size_hint_y = None
        self.height = dp(70)
        self.padding = dp(10)
        self.spacing = dp(10)
        self.radius = [10]
        self.md_bg_color = (0, 0, 0, 0)
        
        with self.canvas.before:
            Color(0.4, 0.2, 0.6, 0.7)
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[10])
        
        self.bind(pos=self._update_rect, size=self._update_rect)
        
        name = birthday_data.get('name', birthday_data.get('user', 'Unknown'))
        date = birthday_data.get('date', birthday_data.get('Date', ''))
        
        name_label = MDLabel(
            text=f"[b]{name}[/b]\n{date}",
            markup=True,
            text_color=(3, 2, 4, 1),
            halign="left",
            valign="center",
            font_name="fonts/BebasNeue-Regular.ttf",
        )
        
        delete_button = MDIconButton(
            icon="delete",
            theme_text_color="Custom",
            text_color=(1, 0, 0, 1),
            on_release=self._on_delete
        )
        
        self.add_widget(name_label)
        self.add_widget(delete_button)
    
    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def _on_delete(self, *args):
        if self.on_delete_callback:
            birthday_id = self.birthday_data.get('id', self.birthday_data.get('Id'))
            self.on_delete_callback(birthday_id)