from django.shortcuts import render
from django.http import JsonResponse
import json
from .models import Calculation


def index(request):
    if request.method == 'POST':
        data = json.loads(request.body)

        # Clear existing calculations
        Calculation.objects.all().delete()

        for item in data:
            Calculation.objects.create(
                description=item.get('description'),
                value_a=float(item.get('value_a', 0) or 0),
                value_b=float(item.get('value_b', 0) or 0),
                formula=item.get('formula'),
                result=float(item.get('result', 0) or 0)
            )
        return JsonResponse({'status': 'success'})

    calculations = Calculation.objects.all()
    return render(request, 'calculator/index.html', {'calculations': calculations})
