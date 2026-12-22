from django.shortcuts import render

def error_404(request, exception):
   context = {}
   response = render(request, 'blog/404.html', context)
   response.status_code = 404
   response['Cache-Control'] = 'public, max-age=600'
   return response

def error_500(request):
   context = {}
   response = render(request, 'blog/500.html', context)
   response.status_code = 500
   return response