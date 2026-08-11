from rest_framework import serializers
from .models import Artist, Album, Track, Playlist, Genre, ArtistProfile, UserProfile, ArtistFollow, TrackLike
import django_filters

class ArtistSerializer(serializers.ModelSerializer):

    class Meta:
        model = Artist
        fields = "__all__"


class ArtistProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = ArtistProfile
        fields = "__all__"


class GenreSerializer(serializers.ModelSerializer):

    class Meta:
        model = Genre
        fields = "__all__"


class AlbumSerializer(serializers.ModelSerializer):

    class Meta:
        model = Album
        fields = "__all__"


class TrackSerializer(serializers.ModelSerializer):

    class Meta:
        model = Track
        fields = "__all__"


class PlaylistSerializer(serializers.ModelSerializer):

    class Meta:
        model = Playlist
        fields = "__all__"


class UserProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserProfile
        fields = "__all__"


class ArtistFollowSerializer(serializers.ModelSerializer):

    class Meta:
        model = ArtistFollow
        fields = "__all__"


class TrackLikeSerializer(serializers.ModelSerializer):

    class Meta:
        model = TrackLike
        fields = "__all__"


# =========================================
# FILTER SETLAR (search/filtering uchun)
# =========================================

class TrackFilter(django_filters.FilterSet):
    genre = django_filters.CharFilter(
        field_name="album__genres__name", lookup_expr="iexact"
    )
    artist = django_filters.CharFilter(
        field_name="album__artist__name", lookup_expr="icontains"
    )
    release_year = django_filters.NumberFilter(
        field_name="album__release_date__year"
    )
    release_year_min = django_filters.NumberFilter(
        field_name="album__release_date__year", lookup_expr="gte"
    )
    release_year_max = django_filters.NumberFilter(
        field_name="album__release_date__year", lookup_expr="lte"
    )
    duration_min = django_filters.NumberFilter(
        field_name="duration_sec", lookup_expr="gte"
    )
    duration_max = django_filters.NumberFilter(
        field_name="duration_sec", lookup_expr="lte"
    )
    play_count_min = django_filters.NumberFilter(
        field_name="play_count", lookup_expr="gte"
    )

    class Meta:
        model = Track
        fields = [
            "genre", "artist", "release_year",
            "release_year_min", "release_year_max",
            "duration_min", "duration_max", "play_count_min",
        ]


class AlbumFilter(django_filters.FilterSet):
    artist = django_filters.CharFilter(
        field_name="artist__name", lookup_expr="icontains"
    )
    genre = django_filters.CharFilter(
        field_name="genres__name", lookup_expr="iexact"
    )
    release_year = django_filters.NumberFilter(
        field_name="release_date__year"
    )

    class Meta:
        model = Album
        fields = ["artist", "genre", "release_year"]


class ArtistFilter(django_filters.FilterSet):
    country = django_filters.CharFilter(lookup_expr="iexact")

    class Meta:
        model = Artist
        fields = ["country"]