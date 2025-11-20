from django.shortcuts import render

# Create your views here.        build api views
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .utils import parse_query, filter_data, generate_summary, get_chart_data, get_table_data
import pandas as pd

@api_view(['POST'])
def process_query(request):
    query = request.data.get('query', '')
    use_llm = request.data.get('use_llm', False)
    areas = parse_query(query)
    filtered_df = filter_data(areas)
    summary = generate_summary(filtered_df, use_llm)
    chart_data = get_chart_data(filtered_df)
    table_data = get_table_data(filtered_df)
    return Response({
        'summary': summary,
        'chart_data': chart_data,
        'table_data': table_data
    })

@api_view(['POST'])
def upload_file(request):
    file = request.FILES['file']
    df = pd.read_excel(file)
    return Response({'message': 'File uploaded successfully'})
     