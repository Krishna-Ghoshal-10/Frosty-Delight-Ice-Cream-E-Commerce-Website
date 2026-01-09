from django.apps import AppConfig

# first model register then app register then migration run
#migration matlab wo file generate karna jo is change ko store karti hai 

class HomeConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Home'

