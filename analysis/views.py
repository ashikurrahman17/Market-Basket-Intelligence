from django.shortcuts import render, redirect, get_object_or_404
from .models import DatasetUpload
from .forms import DatasetForm
from .ml_model import process_market_basket, get_product_recommendations, generate_business_insights

def upload_view(request):
    if request.method == 'POST':
        form = DatasetForm(request.POST, request.FILES)
        if form.is_valid():
            dataset = form.save()
            return redirect('dashboard', pk=dataset.pk)
    else:
        form = DatasetForm()
    return render(request, 'analysis/upload.html', {'form': form})

def dashboard_view(request, pk):
    dataset = get_object_or_404(DatasetUpload, pk=pk)
    file_path = dataset.file.path
    
    min_sup = float(request.GET.get('min_sup', 0.01))
    min_conf = float(request.GET.get('min_conf', 0.2))
    search_query = request.GET.get('search_product', '')
    
    rules, graph, error = process_market_basket(file_path, min_sup, min_conf)
    
    recommendations = []
    insights = []
    if rules is not None:
        if search_query:
            recommendations = get_product_recommendations(rules, search_query)
        insights = generate_business_insights(rules)
    
    rules_dict = rules.head(15).to_dict('records') if rules is not None else []
    
    context = {
        'dataset': dataset,
        'rules': rules_dict,
        'graph': graph,
        'error': error,
        'min_sup': min_sup,
        'min_conf': min_conf,
        'recommendations': recommendations,
        'search_query': search_query,
        'insights': insights,
    }
    return render(request, 'analysis/dashboard.html', context)