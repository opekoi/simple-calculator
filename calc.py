from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
import os

class calc(App):
    click=SoundLoader.load(os.path.join(os.path.dirname(__file__), "assets", "click.mp3"))
    click.volume = 0.1
    icon = os.path.join(os.path.dirname(__file__), "assets", "icon.png")
    def build(self):
        self.operation = ""
        self.number = ""
        screen = BoxLayout(
            orientation="vertical",
            padding = 10,
            spacing = 20
        )
        
        self.toplabel = Label(
            text=self.number,
            font_size=90,
            halign="right",
            valign="middle"
         )
        self.toplabel.bind(size=self.toplabel.setter("text_size"))
        screen.add_widget(self.toplabel)
        
        toputility = BoxLayout(
            orientation="horizontal",
            spacing=20,
            padding=10
        )
        self.clearbutton = Button(
            text="C",
            font_size=100,
            background_normal="",
            background_color=(109/225, 71/225, 0, 0.8))

        self.multiplybutton = Button(
            text="*",
            font_size=100,
            background_normal="",
            background_color=(109/225, 71/225, 0, 0.8))
    
        self.dividebutton = Button(
            text="/",
            font_size=100,
            background_normal="",
            background_color=(109/225, 71/225, 0, 0.8))
            
        self.deletebutton = Button (
            text="<",
            font_size=100,
            background_normal="",
            background_color=(109/225, 71/225, 0, 0.8))
            
        toputility.add_widget(self.clearbutton)
        toputility.add_widget(self.multiplybutton)
        toputility.add_widget(self.dividebutton)
        toputility.add_widget(self.deletebutton)
        
        toplayout = BoxLayout(
            orientation="horizontal",
            spacing=20,
            padding=10
        )
        
        self.button1 = Button(
            text="1",
            font_size=100,
            background_normal="",
            background_color=(220/255, 119/255, 31/255, 0.8))
        self.button2 = Button(
            text="2",
            font_size=100,
            background_normal="",
            background_color=(220/255, 119/255, 31/255, 0.8))
            
        self.button3 = Button (
            text="3",
            font_size=100,
            background_normal="",
            background_color=(220/255, 119/255, 31/255, 0.8))
            
        self.addbutton = Button (
            text="+",
            font_size=100,
            background_normal="",
            background_color=(109/225, 71/225, 0, 0.8))
            
        toplayout.add_widget(self.button1)
        toplayout.add_widget(self.button2)
        toplayout.add_widget(self.button3)
        toplayout.add_widget(self.addbutton)
        
        middlelayout = BoxLayout(
        orientation="horizontal",
        spacing=20,
        padding=10
        )
        
        self.button4= Button(
            text="4",
            font_size=100,
            background_normal="",
            background_color=(220/255, 119/255, 31/255, 0.8))
        self.button5 = Button(
            text="5",
            font_size=100,
            background_normal="",
            background_color=(220/255, 119/255, 31/255, 0.8))
            
        self.button6 = Button (
            text="6",
            font_size=100,
            background_normal="",
            background_color=(220/255, 119/255, 31/255, 0.8))
            
        self.minusbutton = Button (
            text="-",
            font_size=100,
            background_normal="",
            background_color=(109/225, 71/225, 0, 0.8))
            
        middlelayout.add_widget(self.button4)
        middlelayout.add_widget(self.button5)
        middlelayout.add_widget(self.button6)
        middlelayout.add_widget(self.minusbutton)
        
        bottomlayout = BoxLayout(
            orientation="horizontal",
            spacing=20,
            padding=10)
        
        self.button7 = Button(
            text="7",
            font_size=100,
            background_normal="",
            background_color=(220/255, 119/255, 31/255, 0.8))
            
        self.button8 = Button(
           text="8",
           font_size=100,
           background_normal="",
           background_color=(220/255, 119/255, 31/255, 0.8))
           
        self.button9 = Button(
            text="9",
            font_size=100,
            background_normal="",
            background_color=(220/255, 119/255, 31/255, 0.8))
            
        self.equalbutton = Button(
            text="=",
            font_size=100,
            background_normal="",
            background_color=(109/225, 71/225, 0, 0.8))
            
        bottomlayout.add_widget(self.button7)
        bottomlayout.add_widget(self.button8)
        bottomlayout.add_widget(self.button9)
        bottomlayout.add_widget(self.equalbutton)
        
        bottomutility = BoxLayout(
            orientation="horizontal",
            spacing=20,
            padding=10)
            
        self.placeholderbutton1 = Button(
            text="",
            font_size=85,
            background_normal="",
            background_color=(109/225, 71/225, 0, 0.8))
            
        self.button0 = Button(
            text="0",
            font_size=100,
            background_normal="",
            background_color=(220/255, 119/255, 31/255, 0.8))
            
        self.pointbutton = Button(
            text=".",
            font_size=100,
            background_normal="",
            background_color=(109/225, 71/225, 0, 0.8))
            
        self.placeholderbutton2 = Button(
            text="",
            font_size=85,
            background_normal="",
            background_color=(109/225, 71/225, 0, 0.8))
            
        bottomutility.add_widget(self.placeholderbutton1)
        bottomutility.add_widget(self.button0)
        bottomutility.add_widget(self.pointbutton)
        bottomutility.add_widget(self.placeholderbutton2)
        
        screen.add_widget(toputility)
        screen.add_widget(toplayout)
        screen.add_widget(middlelayout)
        screen.add_widget(bottomlayout)
        screen.add_widget(bottomutility)
        
        self.button1.bind(on_press=self.button1pressed)
        self.button2.bind(on_press=self.button2pressed)
        self.button3.bind(on_press=self.button3pressed)
        self.button4.bind(on_press=self.button4pressed)
        self.button5.bind(on_press=self.button5pressed)
        self.button6.bind(on_press=self.button6pressed)
        self.button7.bind(on_press=self.button7pressed)
        self.button8.bind(on_press=self.button8pressed)
        self.button9.bind(on_press=self.button9pressed)
        self.button0.bind(on_press=self.button0pressed)
        self.addbutton.bind(on_press=self.addbuttonpressed)
        self.minusbutton.bind(on_press=self.minusbuttonpressed)
        self.deletebutton.bind(on_press=self.deletebuttonpressed)
        self.clearbutton.bind(on_press=self.clearbuttonpressed)
        self.equalbutton.bind(on_press=self.equalbuttonpressed)
        self.multiplybutton.bind(on_press=self.multiplybuttonpressed)
        self.dividebutton.bind(on_press=self.dividebuttonpressed)
        self.pointbutton.bind(on_press=self.pointbuttonpressed)
        return screen
        
    def button1pressed(self, instance):
        self.number += "1"
        self.toplabel.text = self.number
        self.click.play()
        
    def button2pressed(self, instance):
        self.number += "2"
        self.toplabel.text = self.number
        self.click.play()
        
    def button3pressed(self, instance):
        self.number += "3"
        self.toplabel.text = self.number
        self.click.play()
        
    def button4pressed(self, instance):
        self.number += "4"
        self.toplabel.text = self.number
        self.click.play()
        
    def button5pressed(self, instance):
        self.number += "5"
        self.toplabel.text = self.number
        self.click.play()
        
    def button6pressed(self, instance):
        self.number += "6"
        self.toplabel.text = self.number
        self.click.play()
        
    def button7pressed(self, instance):
        self.number += "7"
        self.toplabel.text = self.number
        self.click.play()
        
    def button8pressed(self, instance):
        self.number += "8"
        self.toplabel.text = self.number
        self.click.play()
        
    def button9pressed(self, instance):
        self.number += "9"
        self.toplabel.text = self.number
        self.click.play()
        
    def button0pressed(self, instance):
        self.number += "0"
        self.toplabel.text = self.number
        self.click.play()
        
    def addbuttonpressed(self, instance):
        self.number += "+"
        self.toplabel.text = self.number
        self.click.play()
        
    def minusbuttonpressed(self, instance):
        self.number += "-"
        self.toplabel.text = self.number
        self.click.play()
        
    def deletebuttonpressed(self,instance):
        self.number = self.number[:-1]
        self.toplabel.text = self.number
        self.click.play()
        
    def clearbuttonpressed(self,instance):
        self.number = ""
        self.operation = ""
        self.toplabel.text = self.number
        self.placeholderbutton1.text=""
        self.placeholderbutton2.text=""
        self.click.play()
        
    def equalbuttonpressed(self, instance):
        self.equal = self.calculate(self.number)
        self.number = str(self.equal)
        self.toplabel.text = str(self.number)
        print(self.equal, self.number)
        self.click.play()
        
    def multiplybuttonpressed(self, instance):
        self.number += "*"
        self.toplabel.text = self.number
        self.click.play()
        
    def dividebuttonpressed(self, instance):
        self.number += "/"
        self.toplabel.text = self.number
        self.click.play()
    
    def pointbuttonpressed(self, expression):
        self.number += "."
        self.toplabel.text = self.number
        self.click.play()
    def calculate(self, expression):
        try:
            result = eval(expression)
            if result == 67:
                sound =SoundLoader.load("assets/67.mp3")
                sound.play()
                self.placeholderbutton1.text="67"
                self.placeholderbutton2.text="67"
                return result
            else: return result
        except:
            return "yuh"
            #print("")

Window.size = (525,700)
calc().run()
        
        