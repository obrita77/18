from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle

class VerificadorIdadeApp(App):
    def build(self):
        # Configurar cor de fundo da janela para PRETO
        Window.clearcolor = (0, 0, 0, 1)  # Preto
        
        # Layout principal
        layout = BoxLayout(orientation='vertical', padding=30, spacing=20)
        
        # Título alterado para "Identificador de Idade" e cor VERMELHA
        titulo = Label(
            text='Identificador de Idade',  # Título alterado
            font_size='24sp',
            bold=True,
            color=(1, 0.3, 0.3, 1)  # VERMELHO (alterado)
        )
        
        # Campo para nome
        self.nome_input = TextInput(
            hint_text='Digite seu nome',
            hint_text_color=(0.7, 0.7, 0.7, 1),  # Cinza claro para hint
            size_hint_y=None,
            height=50,
            font_size='18sp',
            background_color=(0.2, 0.2, 0.2, 1),  # Cinza escuro
            foreground_color=(1, 1, 1, 1),  # Texto branco
            cursor_color=(1, 1, 1, 1)  # Cursor branco
        )
        
        # Campo para idade
        self.idade_input = TextInput(
            hint_text='Digite sua idade',
            hint_text_color=(0.7, 0.7, 0.7, 1),  # Cinza claro para hint
            size_hint_y=None,
            height=50,
            font_size='18sp',
            input_filter='int',
            background_color=(0.2, 0.2, 0.2, 1),  # Cinza escuro
            foreground_color=(1, 1, 1, 1),  # Texto branco
            cursor_color=(1, 1, 1, 1)  # Cursor branco
        )
        
        # Botão de enviar - VERMELHO
        enviar_btn = Button(
            text='Enviar',
            size_hint_y=None,
            height=60,
            font_size='18sp',
            background_color=(0.9, 0.2, 0.2, 1),  # VERMELHO
            color=(1, 1, 1, 1),  # Texto branco
            bold=True
        )
        enviar_btn.bind(on_press=self.verificar_idade)
        
        # Label para resultado
        self.resultado_label = Label(
            text='',
            font_size='20sp',
            color=(0.9, 0.9, 0.9, 1),  # Cinza muito claro
            size_hint_y=None,
            height=100,
            bold=True
        )
        
        # Labels descritivos com cor clara
        label_nome = Label(
            text='Nome:', 
            font_size='16sp', 
            color=(0.8, 0.8, 0.8, 1)  # Cinza claro
        )
        
        label_idade = Label(
            text='Idade:', 
            font_size='16sp', 
            color=(0.8, 0.8, 0.8, 1)  # Cinza claro
        )
        
        # Adicionar widgets ao layout
        layout.add_widget(titulo)
        layout.add_widget(label_nome)
        layout.add_widget(self.nome_input)
        layout.add_widget(label_idade)
        layout.add_widget(self.idade_input)
        layout.add_widget(enviar_btn)
        layout.add_widget(self.resultado_label)
        
        return layout
    
    def verificar_idade(self, instance):
        # Obter valores dos campos
        nome = self.nome_input.text.strip()
        idade_texto = self.idade_input.text.strip()
        
        # Verificar se os campos estão preenchidos
        if not nome or not idade_texto:
            self.resultado_label.text = 'Por favor, preencha todos os campos!'
            self.resultado_label.color = (1, 0.5, 0.5, 1)  # Vermelho claro
            return
        
        # Tentar convertir idade para número
        try:
            idade = int(idade_texto)
            
            # Verificar se a idade é válida
            if idade < 0 or idade > 120:
                self.resultado_label.text = 'Por favor, digite uma idade válida!'
                self.resultado_label.color = (1, 0.5, 0.5, 1)  # Vermelho claro
                return
            
            # Determinar a mensagem baseada na idade
            if idade >= 60:
                mensagem = f'Olá, {nome}! Você é idoso e merece muito respeito ❤️.'
                cor = (1, 0.8, 0.8, 1)  # Rosa claro
            elif idade >= 18:
                mensagem = f'Olá, {nome}! Você é maior de idade.'
                cor = (0.8, 1, 0.8, 1)  # Verde claro
            else:
                mensagem = f'Olá, {nome}! Você é menor de idade.'
                cor = (1, 1, 0.8, 1)  # Amarelo claro
            
            self.resultado_label.text = mensagem
            self.resultado_label.color = cor
            
        except ValueError:
            self.resultado_label.text = 'Por favor, digite um número válido para a idade!'
            self.resultado_label.color = (1, 0.5, 0.5, 1)  # Vermelho claro

if __name__ == '__main__':
    VerificadorIdadeApp().run()