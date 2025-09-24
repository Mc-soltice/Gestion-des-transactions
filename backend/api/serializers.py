from rest_framework import serializers
from .models import Transaction

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model= Transaction
        fields = ["id","description","amount","create_at"]
        read_only_fields = ["id", "create_at"]