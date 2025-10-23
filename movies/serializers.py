from django.db.models import Avg
from rest_framework import serializers
from actors.serializers import ActorsSerializers
from movies.models import Movie
from genres.serializers import GenreSerializer


class MovieModelSerializers(serializers.ModelSerializer):

    class Meta:
        model = Movie
        fields = '__all__'
    

    def validate_resume(self, value):
        if len(value) > 500:
            raise serializers.ValidationError('O resumo não pode ser maior do que 500 caracteres')
        return value


class MovieListDetailSerializer(serializers.ModelSerializer):
    actors = ActorsSerializers(many=True)
    genre = GenreSerializer()
    rate = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Movie
        fields = ['id', 'title', 'genre', 'actors', 'release_date', 'rate', 'resume']


    def get_rate(self, obj):
        # reviews proveniente de reviews.models related name.
        rate = obj.reviews.aggregate(Avg('stars'))['stars__avg']
        return round(rate, 1) if rate is not None else None
    