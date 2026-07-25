from django.contrib import admin
from demo.models import Student, Course, Students, Product, Category, Results

admin.site.register(Student)
admin.site.register(Results)
admin.site.register(Students)
admin.site.register(Course)
admin.site.register(Product)
admin.site.register(Category)

