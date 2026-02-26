from django import forms


class SubscriptionForm(forms.Form):
    email = forms.EmailField(
        label='',
        widget=forms.EmailInput(attrs={
            'placeholder': 'Ваш email',
            'class': 'flex-1 px-4 py-2 rounded-l-lg focus:outline-none focus:ring-2 focus:ring-primary',
            'required': True
        })
    )


class ContactForm(forms.Form):
    name = forms.CharField(
        label='Ваше имя',
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Иван Иванов',
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent outline-none',
            'required': True
        })
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'placeholder': 'example@mail.ru',
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent outline-none',
            'required': True
        })
    )
    phone = forms.CharField(
        label='Телефон',
        max_length=20,
        required=False,
        widget=forms.TextInput(attrs={
            'placeholder': '+7 (999) 123-45-67',
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent outline-none'
        })
    )
    subject = forms.ChoiceField(
        label='Тема обращения',
        choices=[
            ('', 'Выберите тему'),
            ('order', 'Вопрос по заказу'),
            ('delivery', 'Вопрос по доставке'),
            ('payment', 'Вопрос по оплате'),
            ('product', 'Вопрос о товаре'),
            ('return', 'Возврат товара'),
            ('other', 'Другое'),
        ],
        widget=forms.Select(attrs={
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent outline-none',
            'required': True
        })
    )
    message = forms.CharField(
        label='Сообщение',
        widget=forms.Textarea(attrs={
            'placeholder': 'Опишите ваш вопрос или предложение...',
            'class': 'w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary focus:border-transparent outline-none resize-none',
            'rows': 5,
            'required': True
        })
    )
    privacy = forms.BooleanField(
        label='Я согласен на обработку персональных данных',
        required=True,
        widget=forms.CheckboxInput(attrs={
            'class': 'mt-1 w-5 h-5 text-primary border-gray-300 rounded focus:ring-primary',
            'id': 'id_privacy'
        })
    )
