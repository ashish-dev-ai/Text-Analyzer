from django.shortcuts import render


def index(request):

    text = request.POST.get("text", "")

    characters = len(text)
    words = len(text.split())
    lines = len(text.splitlines())

    return render(request, "index.html", {
        "text": text,
        "characters": characters,
        "words": words,
        "lines": lines
    })