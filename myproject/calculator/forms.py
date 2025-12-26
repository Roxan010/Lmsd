from django import forms

class CalculatorForm(forms.Form):
    num1 = forms.FloatField(label='Первое число', required=True)
    operation = forms.ChoiceField(
        label='Операция',
        choices=[
            ('+', 'Сложение (+)'),
            ('-', 'Вычитание (-)'),
            ('*', 'Умножение (*)'),
            ('/', 'Деление (/)'),
            ('**', 'Возведение в степень (**)'),
            ('sqrt', 'Квадратный корень (sqrt)'),
        ],
        required=True
    )
    num2 = forms.FloatField(label='Второе число', required=False)  # Для sqrt не требуется