from django.shortcuts import render, redirect, get_object_or_404
from .forms import EvaluationForm
from .models import Evaluation

def evaluation_view(request):
    if request.method == 'POST':
        form = EvaluationForm(request.POST)
        if form.is_valid():
            evaluation = form.save()
            return redirect('evaluation_summary', pk=evaluation.pk)
    else:
        form = EvaluationForm()
    return render(request, 'core/form.html', {'form': form})

def summary_view(request, pk):
    evaluation = get_object_or_404(Evaluation, pk=pk)
    return render(request, 'core/summary.html', {'evaluation': evaluation})