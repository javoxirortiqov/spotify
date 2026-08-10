from rest_framework import serializers
from django.contrib.auth.models import User

from .models import Artist,Album,Track,Playlist,Genre,ArtistProfile,UserProfile,ArtistFollow,TrackLike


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