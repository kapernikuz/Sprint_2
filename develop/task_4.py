class EmployeeSalary:
    hourly_payment = 400  # почасовая оплата

    def __init__(self, name, hours=None, rest_days=None, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, name, hours=None, rest_days=None, email=None):
        """Рассчитывает часы, если они не указаны"""
        if hours is None and rest_days is not None:
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours=None, rest_days=None, email=None):
        """Генерирует email, если он не указан"""
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, new_payment):
        """Меняет почасовую оплату"""
        cls.hourly_payment = new_payment

    def salary(self):
        """Рассчитывает заработную плату за неделю"""
        return self.hours * self.hourly_payment