from django.db import models
from django.contrib.auth.models import User

class Artist(models.Model):
    name = models.CharField(max_length=150)
    country = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class ArtistProfile(models.Model):
    artist = models.OneToOneField(
        Artist,
        on_delete=models.CASCADE,
        related_name="profile"
    )
    bio = models.TextField(blank=True)
    monthly_listeners = models.PositiveIntegerField(default=0)
    instagram = models.URLField(blank=True)
    is_verified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.artist.name} - profile"




class Genre(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Album(models.Model):
    title = models.CharField(max_length=200)
    artist = models.ForeignKey(
        Artist,
        on_delete=models.CASCADE,
        related_name="albums"
    )
    genres = models.ManyToManyField(Genre, related_name="albums", blank=True)
    release_date = models.DateField()
    cover_image = models.URLField(blank=True)

    def __str__(self):
        return self.title


class Track(models.Model):
    title = models.CharField(max_length=200)
    album = models.ForeignKey(
        Album,
        on_delete=models.CASCADE,
        related_name="tracks"
    )
    featuring_artists = models.ManyToManyField(
        Artist,
        related_name="featured_tracks",
        blank=True
    )
    duration_sec = models.PositiveIntegerField(help_text="Qo'shiq davomiyligi (soniyada)")

    def __str__(self):
        return self.title

class Playlist(models.Model):
    name = models.CharField(max_length=150)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="playlists")
    tracks = models.ManyToManyField(Track, related_name="playlists", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
