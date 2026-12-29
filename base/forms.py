
from django import forms
from .models import Order
from .models import Student
from .models import Deparment


class OrderForm(forms.ModelForm):

    class Meta:
        model = Order

        fields = [
            'customer',
            'order_id',
            'city',
            'amount',
            'status',
        ]

        widgets = {

            'customer': forms.TextInput(attrs={
                'class': (
                    'w-full rounded-xl border border-slate-200 '
                    'bg-slate-50 px-4 py-3.5 text-sm text-slate-800 '
                    'placeholder:text-slate-400 outline-none '
                    'transition-all duration-200 '
                    'focus:border-indigo-500 focus:bg-white '
                    'focus:ring-4 focus:ring-indigo-100 '
                    'hover:border-indigo-300'
                ),
                'placeholder': 'Enter customer name',
                'autocomplete': 'name',
            }),

            'order_id': forms.TextInput(attrs={
                'class': (
                    'w-full rounded-xl border border-slate-200 '
                    'bg-slate-50 px-4 py-3.5 text-sm text-slate-800 '
                    'placeholder:text-slate-400 outline-none '
                    'transition-all duration-200 '
                    'focus:border-indigo-500 focus:bg-white '
                    'focus:ring-4 focus:ring-indigo-100 '
                    'hover:border-indigo-300'
                ),
                'placeholder': 'ORD-7821',
            }),

            'amount': forms.NumberInput(attrs={
                'class': (
                    'w-full rounded-xl border border-slate-200 '
                    'bg-slate-50 px-4 py-3.5 text-sm text-slate-800 '
                    'placeholder:text-slate-400 outline-none '
                    'transition-all duration-200 '
                    'focus:border-indigo-500 focus:bg-white '
                    'focus:ring-4 focus:ring-indigo-100 '
                    'hover:border-indigo-300'
                ),
                'placeholder': 'Enter amount',
                'step': '0.01',
                'min': '0',
            }),

            'status': forms.Select(attrs={
                'class': (
                    'w-full rounded-xl border border-slate-200 '
                    'bg-slate-50 px-4 py-3.5 text-sm text-slate-800 '
                    'outline-none cursor-pointer '
                    'transition-all duration-200 '
                    'focus:border-indigo-500 focus:bg-white '
                    'focus:ring-4 focus:ring-indigo-100 '
                    'hover:border-indigo-300'
                ),
            }),

        }

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')

        if amount is not None and amount < 0:
            raise forms.ValidationError(
                'Amount cannot be negative.'
            )

        return amount








class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'name',
            'email',
            'subject',
            'gender',
            'city',
            'deparment',
            
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full rounded-xl border border-slate-200 px-4 py-3',
                'placeholder': 'Enter student name'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'w-full rounded-xl border border-slate-200 px-4 py-3',
                'placeholder': 'Enter email'
            }),

            'subject': forms.Select(attrs={
                'class': 'w-full rounded-xl border border-slate-200 px-4 py-3'
            }),

            'city': forms.Select(attrs={
                'class': 'w-full rounded-xl border border-slate-200 px-4 py-3'
            }),

            'deparment': forms.Select(attrs={
                'class': 'w-full rounded-xl border border-slate-200 px-4 py-3'
            }),
        }

        labels = {
            'name': 'Student Name',
            'email': 'Email Address',
            'subject': 'Choose Subject',
            'city': 'Choose City',
            'deparment': 'Choose Department',
            'gender': 'Choose Gender',
        }


class DeparmentForm(forms.ModelForm):
    class Meta:
        model = Deparment
        fields = '__all__'
        widgets = {
                    'name':forms.TextInput(attrs={'placeholder':'Enter name'}),
        }
