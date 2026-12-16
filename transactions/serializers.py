from rest_framework import serializers
from categories.serializers import CategorySerializer
from .models import Transaction


class TransactionSerializer(serializers.ModelSerializer):
    category_detail = CategorySerializer(source='category', read_only=True)

    class Meta:
        model = Transaction
        fields = [
            'id', 'category', 'category_detail',
            'type', 'amount', 'description', 'date',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_category(self, category):
        if category and category.user != self.context['request'].user:
            raise serializers.ValidationError('Bu kategoriya sizga tegishli emas')
        return category

    def validate(self, attrs):
        if attrs.get('category') and attrs.get('type'):
            if attrs['category'].type != attrs['type']:
                raise serializers.ValidationError(
                    'Kategoriya turi tranzaksiya turi bilan mos kelmaydi'
                )
        return attrs

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class TransactionSummarySerializer(serializers.Serializer):
    total_income = serializers.DecimalField(max_digits=15, decimal_places=2)
    total_expense = serializers.DecimalField(max_digits=15, decimal_places=2)
    balance = serializers.DecimalField(max_digits=15, decimal_places=2)
    period = serializers.CharField()
