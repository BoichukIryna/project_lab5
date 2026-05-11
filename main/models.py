from django.db import models


class Client(models.Model):
    ROLES = [
        ('client', 'Клієнт'),
        ('admin', 'Адміністратор'),
    ]

    name = models.CharField(max_length=100, verbose_name="ПІБ клієнта")
    birth_date = models.DateField(verbose_name="Дата народження")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    email = models.EmailField(verbose_name="Email", blank=True)
    role = models.CharField(max_length=10, choices=ROLES, default='client', verbose_name="Роль")

    def __str__(self):
        return f"{self.name} ({self.get_role_display()})"

    class Meta:
        verbose_name = "Клієнт"
        verbose_name_plural = "Клієнти"


class InsuranceContract(models.Model):
    """Модель договору страхування"""
    CONTRACT_TYPES = [
        ('life', 'Страхування життя'),
        ('health', 'Страхування здоров\'я'),
        ('accident', 'Страхування від нещасних випадків'),
    ]

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='contracts', verbose_name="Клієнт")
    contract_type = models.CharField(max_length=20, choices=CONTRACT_TYPES, verbose_name="Тип страхування")
    sum_insured = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Сума страхування (грн)")
    monthly_premium = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Щомісячний платіж (грн)")
    start_date = models.DateField(verbose_name="Дата початку")
    end_date = models.DateField(verbose_name="Дата закінчення")
    is_active = models.BooleanField(default=True, verbose_name="Активний")

    def __str__(self):
        return f"{self.client.name} - {self.get_contract_type_display()}"

    class Meta:
        verbose_name = "Договір страхування"
        verbose_name_plural = "Договори страхування"