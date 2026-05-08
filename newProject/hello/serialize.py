from django.core.serializers.json import DjangoJSONEncoder

class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class UserEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, User):
            return obj.name

        return super().default(obj)