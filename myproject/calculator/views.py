from django.shortcuts import render, redirect
from .forms import CalculatorForm
import datetime

def calculator_view(request):
    result = None
    form = CalculatorForm()
    
    if request.method == 'POST':
        form = CalculatorForm(request.POST)
        if form.is_valid():
            num1 = form.cleaned_data['num1']
            op = form.cleaned_data['operation']
            num2 = form.cleaned_data.get('num2')
            
            if op in ['+', '-', '*', '/', '**'] and num2 is None:
                result = "Ошибка: второе число требуется для этой операции"
            elif op == 'sqrt' and num2 is not None:
                result = "Ошибка: для квадратного корня второе число не нужно"
            else:
                try:
                    if op == '+':
                        result = num1 + num2
                    elif op == '-':
                        result = num1 - num2
                    elif op == '*':
                        result = num1 * num2
                    elif op == '/':
                        if num2 == 0:
                            raise ZeroDivisionError("Деление на ноль")
                        result = num1 / num2
                    elif op == '**':
                        result = num1 ** num2
                    elif op == 'sqrt':
                        if num1 < 0:
                            raise ValueError("Квадратный корень из отрицательного числа")
                        result = num1 ** 0.5
                    
                    history = request.session.get('history', [])
                    history.append({
                        'num1': num1,
                        'op': op,
                        'num2': num2,
                        'result': result,
                        'timestamp': datetime.datetime.now().isoformat()
                    })
                    if len(history) > 10:
                        history = history[-10:]
                    request.session['history'] = history
                    
                except Exception as e:
                    result = f"Ошибка: {str(e)}"
        else:
            result = "Некорректный ввод данных"
    
    return render(request, 'calculator/calculator.html', {'form': form, 'result': result})

def history_view(request):
    if request.method == 'POST' and 'clear' in request.POST:
        request.session['history'] = []
        return redirect('history')
    
    history = request.session.get('history', [])
    return render(request, 'calculator/history.html', {'history': history})