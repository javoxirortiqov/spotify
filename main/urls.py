from django.urls import path
from .views import (
    ArtistViewSet,
    ArtistProfileViewSet,
    GenreViewSet,
    AlbumViewSet,
    TrackViewSet,
    PlaylistViewSet,
)

list_view = lambda vs: vs.as_view({"get": "list", "post": "create"})
detail_view = lambda vs: vs.as_view({"get": "retrieve", "put": "update", "delete": "destroy"})

urlpatterns = [
    path("artists/", list_view(ArtistViewSet)),
    path("artists/<int:pk>/", detail_view(ArtistViewSet)),

    path("artist-profiles/", list_view(ArtistProfileViewSet)),
    path("artist-profiles/<int:pk>/", detail_view(ArtistProfileViewSet)),

    path("genres/", list_view(GenreViewSet)),
    path("genres/<int:pk>/", detail_view(GenreViewSet)),

    path("albums/", list_view(AlbumViewSet)),
    path("albums/<int:pk>/", detail_view(AlbumViewSet)),

    path("tracks/", list_view(TrackViewSet)),
    path("tracks/<int:pk>/", detail_view(TrackViewSet)),

    path("playlists/", list_view(PlaylistViewSet)),
    path("playlists/<int:pk>/", detail_view(PlaylistViewSet)),
]