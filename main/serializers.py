from rest_framework import serializers
from .models import Poem, Author, Theme


class PoemModelSerializer(serializers.ModelSerializer):
    """
    props
    """

    class Meta:
        model = Poem
        fields = "__all__"


class AuthorModelSerializer(serializers.ModelSerializer):

    class Meta:
        model = Author
        fields = "__all__"


class ThemeModelSerializer(serializers.ModelSerializer):

    class Meta:
        model = Theme
        fields = "__all__"


class PoemSerializer(serializers.Serializer):
    poemId = serializers.UUIDField(source='id',
                                      read_only=True,
                                      required=False)
    name = serializers.CharField(max_length=255, required=False)
    text = serializers.CharField()
    authors = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Author.objects.all()
    )
    themes = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Theme.objects.all()
    )
    full_info = serializers.SerializerMethodField()

    """
    def get_<method_field_name>(self, obj)
    """
    def get_full_info(self, instance :Poem):
        return f"{instance.id}-{instance.name}"

    def create(self, validated_data):
        authors = validated_data.pop('authors')
        themes = validated_data.pop('themes')

        poem = Poem.objects.create(**validated_data)

        poem.authors.set(authors)
        poem.themes.set(themes)

        return poem



