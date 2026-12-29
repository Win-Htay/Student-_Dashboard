from django.db import models

class City(models.Model):
  
    name = models.CharField(max_length=255,blank=True,null=True)

    def __str__(self):
        return self.name

class Deparment(models.Model):
     name = models.CharField(max_length=255,blank=True,null=True)
     
     def __str__(self):
           return self.name or f"Department #{self.id}"

class Order(models.Model):

    STATUS_CHOICES = [
        ('Paid', 'Paid'),
        ('Pending', 'Pending'),
        ('Refunded', 'Refunded'),
    ]

    customer = models.CharField(max_length=100)
    order_id = models.CharField(max_length=50,unique=True)
    amount = models.DecimalField(max_digits=10,decimal_places=2)
    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    city= models.ForeignKey(City,on_delete=models.CASCADE,blank=True,null=True)


    def __str__(self):
        return self.order_id


GENTER_CHOICES = (
     ('male','Male'),
     ('female','Female'),
     ('other','Other')
)

class Student(models.Model):
    SUBJECT = [
        ('Python','Python'),
        ('Java','Java'),
        ('Tailwindcss','Tailwindcss'),
        ('PHP','PHP')   ,
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=50,choices=SUBJECT,default='PHP')
    city= models.ForeignKey(City,on_delete=models.CASCADE,blank=True,null=True)
    gender = models.CharField(max_length=100,choices=GENTER_CHOICES,blank=True,null=True,default='other')
    deparment =models.ForeignKey(Deparment,on_delete=models.CASCADE,blank=True,null=True ,related_name='students')

    def __str__(self):
            return self.name
   

 