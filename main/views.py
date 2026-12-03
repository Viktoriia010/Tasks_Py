import random

from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from main.models import Poem, Author, Theme
from main.serializers import PoemSerializer, AuthorModelSerializer, ThemeModelSerializer, PoemModelSerializer

# Create your views here.


predictions = [
    "Скоро на тебе чекає приємна новина!",
    "Твоя наполегливість приведе тебе до успіху.",
    "Незабаром ти зустрінеш цікаву людину.",
    "Сьогодні чудовий день для нових починань.",
    "Тебе чекає несподіваний, але приємний сюрприз.",
    "Не бійся змін — вони принесуть щось хороше.",
    "Твоя мрія ближче, ніж ти думаєш.",
    "У найближчому майбутньому на тебе чекає удача.",
    "Посмішка сьогодні відкриє перед тобою нові двері.",
    "Твої зусилля скоро принесуть бажаний результат.",
    "На тебе чекає цікава подорож.",
    "Скоро ти знайдеш відповідь на важливе питання.",
    "Довіряй своїй інтуїції — вона тебе не підведе.",
    "Незабаром у твоєму житті з'явиться нова можливість.",
    "Щастя знайде тебе у найнесподіваніший момент.",
    "Твій день буде наповнений позитивними емоціями.",
    "Скоро ти отримаєш винагороду за свою працю.",
    "Неочікувана зустріч змінить твій настрій на краще.",
    "Успіх супроводжуватиме тебе у нових починаннях.",
    "Найкращі моменти твого життя ще попереду.",
    "Скоро ти дізнаєшся щось дуже цікаве.",
    "Твоє терпіння буде винагороджене.",
    "Сьогодні саме час повірити у власні сили.",
    "На тебе чекає день, сповнений маленьких радощів.",
    "Незабаром здійсниться одна з твоїх маленьких мрій.",
]

class FortuneView(APIView):
    def get(self, request):
        random_fortune = random.choice(predictions)
        return Response({"fortune": random_fortune}, status=status.HTTP_200_OK)


class RandomView(APIView):
    def get(self, request):
        random_number = random.randint(1, 100)
        return Response({"random_number": random_number}, status=status.HTTP_200_OK)

class ListRandomView(APIView):
    def get(self, request):
        count = request.query_params.get("count", None)
        if count is None:
            return Response({
                "message": "Parameter count is required"
            }, status=status.HTTP_400_BAD_REQUEST)
        try:
            count = int(count)
        except ValueError:
            return Response({
                "message": "Count must be an integer"
            }, status=status.HTTP_400_BAD_REQUEST)

        if count <= 0:
            return Response({
                "message": "Count must be greater than zero"
            }, status=status.HTTP_400_BAD_REQUEST)

        numbers = range(1, 101)
        result = random.choices(numbers, k=count)
        return Response({
            "count": count,
            "numbers": result
        }, status=status.HTTP_200_OK)



class RangeRandomView(APIView):
    def get(self, request):
        min_value = request.query_params.get("min", None)
        max_value = request.query_params.get("max", None)
        if min_value is None or max_value is None:
            return Response({
                "message": "Parameters min and max are required"
            }, status=status.HTTP_400_BAD_REQUEST)
        try:
            min_value = int(min_value)
            max_value = int(max_value)
        except ValueError:
            return Response({
                "message": "Parameters must be integers"
            }, status=status.HTTP_400_BAD_REQUEST)

        if min_value > max_value:
            return Response({
                "message": "min cannot be greater than max"
            }, status=status.HTTP_400_BAD_REQUEST)
        range_num = random.randint(int(min_value), int(max_value))
        return Response({
            "min": min_value,
            "max": max_value,
            "random_number": range_num
        }, status=status.HTTP_200_OK)


class RandomPoemView(APIView):
    def get(self, request):
        try:
            poems = Poem.objects.all()
            rand_poem = random.choice(poems)
            return Response({"poem": PoemSerializer(rand_poem).data}, status=status.HTTP_200_OK)
        except IndexError:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "poem not found",
                "data": None
            }, status.HTTP_404_NOT_FOUND)


class AuthorPoemView(APIView):
    def get(self, request):
        author = request.query_params.get("author", None)
        author_res = Author.objects.filter(name=author)

        if author_res:
            poems = Poem.objects.filter(authors=author_res[0])
            if poems:
                rand_poem = random.choice(poems)
                return Response({"poem": PoemSerializer(rand_poem).data}, status=status.HTTP_200_OK)
            else:
                return Response({
                    "status": status.HTTP_404_NOT_FOUND,
                    "message": "Author doesn`t have a poem",
                }, status.HTTP_404_NOT_FOUND)
        else:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Author not found"
            },status.HTTP_404_NOT_FOUND)


class ThemePoemView(APIView):

    def get(self, request):

        theme = request.query_params.get("theme", None)
        theme_res = Theme.objects.filter(name=theme)
        if theme_res:
            poems = Poem.objects.filter(themes=theme_res[0])
            if poems:
                rand_poem = random.choice(poems)
                return Response({"poem": PoemSerializer(rand_poem).data}, status=status.HTTP_200_OK)
            else:
                return Response({
                    "status": status.HTTP_404_NOT_FOUND,
                    "message": "Poem with this theme not found"
                },status.HTTP_404_NOT_FOUND)
        else:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Theme not found"
            },status.HTTP_404_NOT_FOUND)

class AuthorsListView(APIView):

    def get(self, request):
        authors = Author.objects.all()
        serializer = AuthorModelSerializer(authors, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = AuthorModelSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class ThemesView(APIView):
    def get(self, request):
        themes = Theme.objects.all()
        result = ThemeModelSerializer(themes, many=True).data
        if result:
            return Response({"themes": result}, status=status.HTTP_200_OK)
        else:
            return Response({
                "status": status.HTTP_404_NOT_FOUND,
                "message": "Theme not found"
            }, status.HTTP_404_NOT_FOUND)

    def post(self, request):
        serializer = ThemeModelSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class AuthorPoemsListView(APIView):

    def get(self, request):
        author = request.query_params.get("author", None)

        author_res = Author.objects.filter(name=author).first()

        if not author_res:
            return Response({
                "message": "Author not found"
            }, status=status.HTTP_404_NOT_FOUND)

        poems = Poem.objects.filter(authors=author_res)

        if not poems.exists():
            return Response({
                "message": "This author doesn't have poems"
            }, status=status.HTTP_404_NOT_FOUND)

        poem_names = poems.values_list("name", flat=True)

        return Response({
            "author": author_res.name,
            "poems": list(poem_names)
        }, status=status.HTTP_200_OK)

class ThemePoemsListView(APIView):

    def get(self, request):
        theme = request.query_params.get("theme", None)

        theme_res = Theme.objects.filter(name=theme).first()

        if not theme_res:
            return Response({
                "message": "Theme not found"
            }, status=status.HTTP_404_NOT_FOUND)

        poems = Poem.objects.filter(themes=theme_res)

        if not poems.exists():
            return Response({
                "message": "There are no poems with this theme"
            }, status=status.HTTP_404_NOT_FOUND)

        poem_names = poems.values_list("name", flat=True)

        return Response({
            "theme": theme_res.name,
            "poems": list(poem_names)
        }, status=status.HTTP_200_OK)

class PoemsListView(APIView):

    def get(self, request):
        poems = Poem.objects.all()
        serializer = PoemModelSerializer(poems, many=True)

        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = PoemSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )