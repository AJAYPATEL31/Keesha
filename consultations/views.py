from django.shortcuts import render


def book_consultation_view(request):
    return render(request, 'consultations/book.html')
