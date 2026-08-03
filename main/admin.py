from django.contrib import admin
from .models import Artist, ArtistProfile, Genre, Album, Track, Playlist


admin.site.register(Artist)
admin.site.register(ArtistProfile)
admin.site.register(Genre)
admin.site.register(Album)
admin.site.register(Track)
admin.site.register(Playlist)