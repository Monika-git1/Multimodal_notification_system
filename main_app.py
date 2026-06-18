import numpy as np
import pyttsx3
import threading
import winsound
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivymd.app import MDApp
from kivymd.uix.button import MDIconButton, MDFillRoundFlatButton
from kivymd.uix.label import MDLabel
from kivymd.uix.card import MDCard
from kivymd.uix.toolbar import MDTopAppBar
from kivymd.uix.navigationdrawer import MDNavigationDrawer, MDNavigationLayout
from kivymd.uix.list import MDList, OneLineIconListItem, IconLeftWidget

Window.size = (380, 680)

class MonitorScreen(Screen): pass
class PriorityScreen(Screen): pass

class FinalIEEEApp(MDApp):
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "DeepPurple"
        self.last_activity = "Sitting"
        self.vote_count = 0
        
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 150)
        except: self.engine = None

        self.nav_layout = MDNavigationLayout()
        self.sm = ScreenManager()

        # --- 1. MONITOR SCREEN ---
        self.m_screen = MonitorScreen(name="monitor")
        m_layout = BoxLayout(orientation='vertical')
        m_layout.add_widget(MDTopAppBar(
            title="CONTEXT AI SYSTEM", 
            elevation=4, 
            left_action_items=[["menu", lambda x: self.nav_drawer.set_state("open")]]
        ))
        
        home_content = BoxLayout(orientation='vertical', padding=25, spacing=20)
        self.status_card = MDCard(
            orientation='vertical', padding=25, size_hint=(1, None), height="380dp",
            radius=[35,], md_bg_color=(0.12, 0.12, 0.2, 1)
        )
        
        self.status_icon = MDIconButton(
            icon="shield-off-outline", pos_hint={"center_x": .5}, 
            icon_size="100sp", text_color=(0.4, 0.4, 0.4, 1), theme_text_color="Custom"
        )
        self.status_label = MDLabel(text="CORE OFFLINE", halign="center", font_style="H4", bold=True)
        self.msg_label = MDLabel(text="Awaiting Authorization", halign="center", theme_text_color="Hint")
        
        self.status_card.add_widget(self.status_icon)
        self.status_card.add_widget(self.status_label)
        self.status_card.add_widget(self.msg_label)
        home_content.add_widget(self.status_card)
        
        self.btn = MDFillRoundFlatButton(
            text="ENGAGE AI CORE", pos_hint={"center_x": .5}, 
            size_hint_x=0.9, on_release=self.start_engine
        )
        home_content.add_widget(self.btn)
        m_layout.add_widget(home_content)
        self.m_screen.add_widget(m_layout)

        # --- 2. PRIORITY SCREEN ---
        self.p_screen = PriorityScreen(name="priority")
        p_layout = BoxLayout(orientation='vertical')
        p_layout.add_widget(MDTopAppBar(
            title="VIP PRIORITY SETTINGS", 
            elevation=4, 
            left_action_items=[["arrow-left", lambda x: self.go_back()]]
        ))
        p_list = MDList()
        for name, icon in [("Mom (VIP)", "star"), ("Manager", "briefcase"), ("Emergency Alert", "alert")]:
            item = OneLineIconListItem(text=name)
            item.add_widget(IconLeftWidget(icon=icon))
            p_list.add_widget(item)
        p_layout.add_widget(p_list)
        self.p_screen.add_widget(p_layout)

        self.sm.add_widget(self.m_screen)
        self.sm.add_widget(self.p_screen)
        
        # --- 3. SIDE NAVIGATION DRAWER ---
        self.nav_drawer = MDNavigationDrawer()
        drawer_box = BoxLayout(orientation='vertical', padding=8)
        menu_list = MDList()
        item_settings = OneLineIconListItem(text="Priority Filter Settings", on_release=self.go_to_priority)
        item_settings.add_widget(IconLeftWidget(icon="cog-transfer"))
        menu_list.add_widget(item_settings)
        drawer_box.add_widget(menu_list)
        self.nav_drawer.add_widget(drawer_box)

        self.nav_layout.add_widget(self.sm)
        self.nav_layout.add_widget(self.nav_drawer)
        
        return self.nav_layout

    # --- FUNCTIONS ---
    def speak(self, text):
        def talk():
            try:
                self.engine.say(text)
                self.engine.runAndWait()
            except: pass
        threading.Thread(target=talk).start()

    def go_to_priority(self, *args):
        self.nav_drawer.set_state("close")
        self.sm.current = "priority"

    def go_back(self, *args):
        self.sm.current = "monitor"

    def start_engine(self, *args):
        self.btn.text = "SYSTEM ONLINE"
        self.btn.disabled = True
        self.status_icon.icon = "shield-check"
        self.status_icon.text_color = (0, 0.8, 1, 1)
        self.status_label.text = "SYSTEM LIVE"
        self.speak("AI Engaged.")
        Clock.schedule_interval(self.update_logic, 1.2)

    def update_logic(self, dt):
        variation = np.random.uniform(0.01, 0.1)
        if np.random.random() < 0.2: variation = 0.6 
        if variation > 0.25: self.vote_count += 1
        else: self.vote_count = 0 

        # WALKING - (Tuk-Tuk-Tuk)
        if self.vote_count > 2 and self.last_activity != "Walking":
            self.last_activity = "Walking"
            self.status_label.text = "USER IN MOTION"
            self.status_icon.icon = "walk"
            self.status_icon.text_color = (0.2, 1, 0.6, 1)
            # 3 Low Beeps
            for _ in range(3): winsound.Beep(450, 150)
            self.speak("Walking mode.")
            
        # SITTING - (Teeeeee!)
        elif self.vote_count == 0 and self.last_activity != "Sitting":
            self.last_activity = "Sitting"
            self.status_label.text = "USER STATIONARY"
            self.status_icon.icon = "chair-school"
            self.status_icon.text_color = (0, 1, 1, 1)
            # 1 High Long Beep
            winsound.Beep(1600, 600)
            self.speak("Sitting mode.")

        # URGENT - (Pip-Pip-Pip)
        if np.random.random() < 0.1:
            self.msg_label.text = "PRIORITY ALERT DETECTED"
            # 4 Sharp Beeps
            for _ in range(4): winsound.Beep(2200, 100)
            self.speak("Priority.")
        else:
            self.msg_label.text = "Monitoring context..."

if __name__ == '__main__':
    FinalIEEEApp().run()