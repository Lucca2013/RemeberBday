from kivymd.uix.screen import MDScreen
from kivymd.app import MDApp
from kivymd.uix.dialog import MDDialog, MDDialogHeadlineText, MDDialogContentContainer
from kivymd.uix.textfield import MDTextField, MDTextFieldHintText
from kivymd.uix.button import MDButton, MDButtonText
from kivy.metrics import dp
from kivy.clock import Clock
from threading import Thread

from src.components.birthday_card import BirthdayCard
from src.utils.date_formatter import DateFormatter


class HomeScreen(MDScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.dialog = None
        self.name_field = None
        self.date_field = None
        self.add_button = None
    
    def load_birthdays(self):
        """Carrega os aniversários da API"""
        self.ids.loadingbirthdayslabel.text = "Loading..."
        Thread(target=self._load_birthdays_thread).start()
    
    def _load_birthdays_thread(self):
        """Thread para carregar aniversários"""
        app = MDApp.get_running_app()
        result = app.api_client.get_birthdays()
        Clock.schedule_once(lambda dt: self._handle_birthdays_loaded(result))
    
    def _handle_birthdays_loaded(self, result):
        """Processa os aniversários carregados"""
        birthday_list = self.ids.birthday_list
        birthday_list.clear_widgets()
        
        if result['success']:
            birthdays = result.get('birthdays', [])
            
            if not birthdays:
                self.ids.loadingbirthdayslabel.text = 'You dont have birthdays'
                return
            
            self.ids.loadingbirthdayslabel.text = ""
            
            for birthday in birthdays:
                card = BirthdayCard(
                    birthday_data=birthday,
                    on_delete=self.delete_birthday
                )
                birthday_list.add_widget(card)
        else:
            self.ids.loadingbirthdayslabel.text = 'Error loading birthdays'
    
    def show_add_dialog(self):
        """Mostra o diálogo para adicionar aniversário"""
        WHITE = (1, 1, 1, 1)
        BLACK = (0, 0, 0, 1)
        TEXTFIELD_BG = (0.2, 0.0, 0.3, 1)
        
        self.name_field = MDTextField(
            MDTextFieldHintText(
                text_color=WHITE,
                text='Name'
            ),
            text_color=WHITE,
            mode='filled',
            size_hint_x=1,
            font_name='fonts/FjallaOne-Regular.ttf',
            md_bg_color=TEXTFIELD_BG
        )
        
        self.date_field = MDTextField(
            MDTextFieldHintText(
                text_color=WHITE,
                text='DD/MM/YYYY'
            ),
            text_color=WHITE,
            mode='filled',
            size_hint_x=1,
            font_name='fonts/FjallaOne-Regular.ttf',
            md_bg_color=TEXTFIELD_BG
        )
        
        self.add_button = MDButton(
            MDButtonText(
                text='Add',
                font_name='fonts/FjallaOne-Regular.ttf',
                theme_text_color='Custom',
                text_color=BLACK
            ),
            style='elevated',
            pos_hint={'center_x': 0.5},
            md_bg_color=(0, 0.4, 1, 1),
            on_release=self.add_birthday
        )
        
        dialog_content = MDDialogContentContainer(
            MDDialogHeadlineText(
                text="Add new birthday",
                halign="center",
                font_name='fonts/BebasNeue-Regular.ttf',
                font_size="28sp",
                theme_text_color="Custom",
                text_color=WHITE
            ),
            self.name_field,
            self.date_field,
            self.add_button,
            orientation='vertical',
            spacing=dp(20),
            padding=dp(30)
        )
        
        self.dialog = MDDialog(
            dialog_content,
            orientation='vertical',
            spacing=dp(20),
            padding=dp(30),
            theme_bg_color="Custom",
            md_bg_color=(0.3, 0.0, 0.5, 1)
        )
        
        self.dialog.open()
    
    def add_birthday(self, *args):
        """Adiciona um novo aniversário"""
        self.add_button.disabled = True
        
        name = self.name_field.text
        date = self.date_field.text
        
        # Validar campos
        if not name or not date:
            self.add_button.disabled = False
            return
        
        # Formatar e validar data
        formatted_date = DateFormatter.format_date(date)
        if not DateFormatter.validate_date(formatted_date):
            self.add_button.disabled = False
            return
        
        Thread(target=self._add_birthday_thread, args=(name, formatted_date)).start()
    
    def _add_birthday_thread(self, name, date):
        """Thread para adicionar aniversário"""
        app = MDApp.get_running_app()
        result = app.api_client.create_birthday(name, date)
        Clock.schedule_once(lambda dt: self._handle_birthday_added(result))
    
    def _handle_birthday_added(self, result):
        """Processa o resultado da adição"""
        if result['success']:
            if self.dialog:
                self.dialog.dismiss()
            self.load_birthdays()
        else:
            self.add_button.disabled = False
            # TODO: Mostrar mensagem de erro
    
    def delete_birthday(self, birthday_id):
        """Deleta um aniversário"""
        Thread(target=self._delete_birthday_thread, args=(birthday_id,)).start()
    
    def _delete_birthday_thread(self, birthday_id):
        """Thread para deletar aniversário"""
        app = MDApp.get_running_app()
        result = app.api_client.delete_birthday(birthday_id)
        Clock.schedule_once(lambda dt: self._handle_birthday_deleted(result))
    
    def _handle_birthday_deleted(self, result):
        """Processa o resultado da deleção"""
        if result['success']:
            self.load_birthdays()
    
    def logout(self):
        """Faz logout"""
        app = MDApp.get_running_app()
        app.logout()
